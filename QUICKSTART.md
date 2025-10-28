# 快速开始指南

## 5 分钟上手 AI Research MCP Server

### 步骤 1: 安装

```bash
cd ai-research-mcp
pip install -e .
```

### 步骤 2: 配置 GitHub Token (可选但推荐)

1. 访问 https://github.com/settings/tokens
2. 生成一个新的 token，选择 `public_repo` 权限
3. 复制 token

### 步骤 3: 配置 Claude Desktop

找到配置文件：

- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`

添加配置：

```json
{
  "mcpServers": {
    "ai-research": {
      "command": "python",
      "args": ["-m", "ai_research_mcp.server"],
      "env": {
        "GITHUB_TOKEN": "your_github_token_here"
      }
    }
  }
}
```

**Windows 用户注意**：如果上面的配置不工作，使用完整路径：

```json
{
  "mcpServers": {
    "ai-research": {
      "command": "C:\\Users\\YourUsername\\AppData\\Local\\Programs\\Python\\Python311\\python.exe",
      "args": ["-m", "ai_research_mcp.server"],
      "env": {
        "GITHUB_TOKEN": "your_github_token_here"
      }
    }
  }
}
```

找到你的 Python 路径：
```bash
where python
```

### 步骤 4: 重启 Claude Desktop

完全退出 Claude Desktop，然后重新打开。

### 步骤 5: 开始使用！

在 Claude Desktop 中尝试这些命令：

#### 🔍 搜索最新论文
```
帮我找最近一周关于大语言模型的论文
```

#### 📊 获取每日汇总
```
生成今天的 AI 研究汇总
```

#### 🔥 查看热门仓库
```
有哪些新的高 star LLM 相关 GitHub 仓库？
```

#### 🎯 按领域搜索
```
搜索机器人学习的最新研究和项目
```

#### 🤖 查找热门模型
```
Hugging Face 上有哪些流行的文本生成模型？
```

## 验证安装

如果在 Claude Desktop 中看到 MCP 服务器图标（通常在对话框底部），说明安装成功！

## 常见问题

### 无法连接到 MCP 服务器

1. 检查 Python 是否安装：`python --version`
2. 检查包是否安装：`pip show mcp`
3. 检查配置文件路径是否正确
4. 查看 Claude Desktop 日志（在设置中）

### GitHub API 速率限制

配置 `GITHUB_TOKEN` 可以将速率限制从 60/小时提升到 5000/小时。

### 搜索结果为空

- 尝试更通用的关键词
- 增加时间范围（days 参数）
- 检查网络连接

## 支持的研究领域

使用 `search_by_area` 工具时，可以使用这些领域关键词：

- `llm` - 大语言模型
- `vision` - 计算机视觉/多模态
- `robotics` - 机器人学
- `bioinfo` - 生物信息学
- `rl` - 强化学习
- `graph` - 图神经网络
- `science` - AI for Science
- `efficient` - 高效 AI
- `safety` - AI 安全

## 下一步

查看完整文档：[README.md](README.md)

享受探索 AI 研究的最新进展！ 🚀

