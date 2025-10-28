"""Papers with Code client for searching papers with implementations."""

import requests
from datetime import datetime, timedelta, timezone
from typing import List, Dict, Optional


class PapersWithCodeClient:
    """Client for Papers with Code API."""

    BASE_URL = "https://paperswithcode.com/api/v1"

    # Popular task areas
    TASK_AREAS = {
        "nlp": ["language-modelling", "machine-translation", "question-answering", 
                "text-generation", "named-entity-recognition", "sentiment-analysis"],
        "cv": ["image-classification", "object-detection", "semantic-segmentation",
               "image-generation", "super-resolution", "video-understanding"],
        "audio": ["speech-recognition", "speech-synthesis", "audio-classification"],
        "multimodal": ["image-captioning", "visual-question-answering", 
                       "text-to-image-generation", "cross-modal-retrieval"],
        "rl": ["atari-games", "robotic-manipulation", "game-playing"],
        "graph": ["node-classification", "link-prediction", "graph-generation"],
        "bioinfo": ["protein-structure-prediction", "molecular-property-prediction",
                    "drug-discovery", "genomics"],
        "timeseries": ["time-series-forecasting", "anomaly-detection", "time-series-classification"],
    }

    def __init__(self):
        """Initialize Papers with Code client."""
        pass

    def search_papers(
        self,
        query: Optional[str] = None,
        items_per_page: int = 50,
    ) -> List[Dict]:
        """Search for papers.
        
        Args:
            query: Search query
            items_per_page: Number of results per page
            
        Returns:
            List of paper dictionaries
        """
        try:
            url = f"{self.BASE_URL}/papers/"
            params = {}
            if query:
                params["q"] = query
            params["items_per_page"] = items_per_page
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            papers = data.get("results", [])
            
            results = []
            for paper in papers:
                # Ensure published date has timezone info
                published_str = paper.get("published", "")
                if published_str and "T" not in published_str:
                    # If it's just a date, add time and timezone
                    published_str = f"{published_str}T00:00:00+00:00"
                
                results.append({
                    "title": paper.get("title", ""),
                    "authors": [a.get("name", "") for a in paper.get("authors", [])],
                    "abstract": paper.get("abstract", ""),
                    "published": published_str,
                    "url": paper.get("url_abs", ""),
                    "pdf_url": paper.get("url_pdf", ""),
                    "arxiv_id": paper.get("arxiv_id", ""),
                    "github_url": paper.get("official_code_url", ""),
                    "stars": paper.get("stars", 0) if paper.get("official_code_url") else 0,
                    "conference": paper.get("conference", ""),
                    "source": "papers_with_code",
                })
            
            return results
        except requests.RequestException as e:
            print(f"Error searching papers: {e}")
            return []

    def get_latest_papers(self, days: int = 7, items_per_page: int = 50) -> List[Dict]:
        """Get latest papers with code.
        
        Args:
            days: Number of days to look back
            items_per_page: Number of results
            
        Returns:
            List of paper dictionaries
        """
        try:
            url = f"{self.BASE_URL}/papers/"
            params = {
                "items_per_page": items_per_page,
                "ordering": "-published",
            }
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            papers = data.get("results", [])
            
            # Filter by date
            cutoff_date = datetime.now(timezone.utc) - timedelta(days=days)
            results = []
            
            for paper in papers:
                published_str = paper.get("published")
                if published_str:
                    try:
                        published_date = datetime.fromisoformat(published_str.replace("Z", "+00:00"))
                        # Ensure timezone-aware comparison
                        if published_date.tzinfo is None:
                            published_date = published_date.replace(tzinfo=timezone.utc)
                        if published_date < cutoff_date:
                            continue
                    except (ValueError, AttributeError):
                        pass
                
                # Ensure published date has timezone info
                published_final = published_str
                if published_str and "T" not in published_str:
                    # If it's just a date, add time and timezone
                    published_final = f"{published_str}T00:00:00+00:00"
                
                results.append({
                    "title": paper.get("title", ""),
                    "authors": [a.get("name", "") for a in paper.get("authors", [])],
                    "abstract": paper.get("abstract", ""),
                    "published": published_final,
                    "url": paper.get("url_abs", ""),
                    "pdf_url": paper.get("url_pdf", ""),
                    "arxiv_id": paper.get("arxiv_id", ""),
                    "github_url": paper.get("official_code_url", ""),
                    "stars": 0,  # Would need to fetch from GitHub separately
                    "conference": paper.get("conference", ""),
                    "source": "papers_with_code",
                })
            
            return results
        except requests.RequestException as e:
            print(f"Error fetching latest papers: {e}")
            return []

    def get_papers_by_task(self, task: str, items_per_page: int = 30) -> List[Dict]:
        """Get papers for a specific task.
        
        Args:
            task: Task name (e.g., 'image-classification')
            items_per_page: Number of results
            
        Returns:
            List of paper dictionaries
        """
        try:
            url = f"{self.BASE_URL}/tasks/{task}/papers/"
            params = {"items_per_page": items_per_page}
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            papers = data.get("results", [])
            
            results = []
            for paper_entry in papers:
                paper = paper_entry.get("paper", {})
                # Ensure published date has timezone info
                published_str = paper.get("published", "")
                if published_str and "T" not in published_str:
                    # If it's just a date, add time and timezone
                    published_str = f"{published_str}T00:00:00+00:00"
                
                results.append({
                    "title": paper.get("title", ""),
                    "authors": [a.get("name", "") for a in paper.get("authors", [])],
                    "abstract": paper.get("abstract", ""),
                    "published": published_str,
                    "url": paper.get("url_abs", ""),
                    "pdf_url": paper.get("url_pdf", ""),
                    "arxiv_id": paper.get("arxiv_id", ""),
                    "github_url": paper_entry.get("repository_url", ""),
                    "stars": paper_entry.get("stars", 0),
                    "is_official": paper_entry.get("is_official", False),
                    "framework": paper_entry.get("framework", ""),
                    "source": "papers_with_code",
                })
            
            return results
        except requests.RequestException as e:
            print(f"Error fetching papers for task '{task}': {e}")
            return []

    def get_papers_by_area(self, area: str, items_per_page: int = 30) -> List[Dict]:
        """Get papers for a research area.
        
        Args:
            area: Research area (e.g., 'nlp', 'cv', 'rl')
            items_per_page: Number of results per task
            
        Returns:
            List of paper dictionaries
        """
        tasks = self.TASK_AREAS.get(area.lower())
        if not tasks:
            raise ValueError(f"Unknown area: {area}. Valid areas: {list(self.TASK_AREAS.keys())}")
        
        all_papers = []
        for task in tasks[:3]:  # Limit to first 3 tasks to avoid too many requests
            papers = self.get_papers_by_task(task, items_per_page=items_per_page // 3)
            all_papers.extend(papers)
        
        # Sort by stars and deduplicate
        seen_titles = set()
        unique_papers = []
        for paper in sorted(all_papers, key=lambda x: x.get("stars", 0), reverse=True):
            title = paper.get("title", "").lower()
            if title and title not in seen_titles:
                seen_titles.add(title)
                unique_papers.append(paper)
        
        return unique_papers[:items_per_page]

    def get_trending_papers(self, days: int = 7, min_stars: int = 50) -> List[Dict]:
        """Get trending papers (recent papers with high GitHub stars).
        
        Args:
            days: Number of days to look back
            min_stars: Minimum GitHub stars
            
        Returns:
            List of paper dictionaries
        """
        papers = self.get_latest_papers(days=days, items_per_page=100)
        
        # Filter by stars (Note: API might not return star counts for all papers)
        trending = [p for p in papers if p.get("stars", 0) >= min_stars and p.get("github_url")]
        trending.sort(key=lambda x: x.get("stars", 0), reverse=True)
        
        return trending[:30]

