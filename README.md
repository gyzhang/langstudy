# LangStudy

一个用于学习和测试 LangChain 和 LangGraph 与 Ollama 集成的项目。

## 项目结构

```
.
├── test_langchain.py          # LangChain 与 Ollama 集成测试
├── test_langgraph.py          # LangGraph 与 Ollama 集成测试
├── test_mcp_tools.py          # MCP 工具调用测试（独立功能）
├── pyproject.toml             # 项目依赖配置
└── README.md                  # 项目说明文档
```

## 功能说明

### 核心测试文件

1. **test_langchain.py** - 测试 LangChain 与 Ollama 的基本集成
2. **test_langgraph.py** - 测试 LangGraph 与 Ollama 的集成
3. **test_mcp_tools.py** - 独立的 MCP 工具调用测试（非核心功能）

### 辅助文件

- **pyproject.toml** - 项目依赖管理文件
- **README.md** - 项目说明文档

## 安装和配置

### 环境要求

- Python 3.10 或更高版本
- uv 包管理工具
- Ollama 服务（需要运行在本地）
- qwen3:8b 模型（需要通过 Ollama 下载）

### 安装步骤

1. 克隆项目到本地：
   ```bash
   git clone <repository-url>
   cd langstudy
   ```

2. 使用 uv 创建虚拟环境并安装依赖：
   ```bash
   uv venv
   uv pip install -r pyproject.toml
   ```

3. 确保 Ollama 服务正在运行：
   ```bash
   ollama serve
   ```

4. 下载所需的 qwen3:8b 模型：
   ```bash
   ollama pull qwen3:8b
   ```

## 使用方法

### 运行 LangChain 测试

```bash
.venv\Scripts\python.exe test_langchain.py
```

### 运行 LangGraph 测试

```bash
.venv\Scripts\python.exe test_langgraph.py
```

### 运行 MCP 工具测试（可选）

```bash
.venv\Scripts\python.exe test_mcp_tools.py
```

## 注意事项

1. 确保 Ollama 服务在运行测试前已经启动
2. 确保 qwen3:8b 模型已经下载到本地
3. 如果遇到网络连接问题，请检查防火墙设置和网络连接
4. MCP 功能是可选的，如果不需要可以忽略相关测试

## 依赖包

项目使用以下主要依赖包：

- langchain>=1.0.0
- langchain-community>=0.4.0
- langchain-core>=1.0.0
- langgraph>=1.0.0
- langchain-ollama>=1.0.0
- mcp>=1.20.0（可选，用于 MCP 工具测试）

## 许可证

本项目仅供学习和研究使用。