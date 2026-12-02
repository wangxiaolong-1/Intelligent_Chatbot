# Intelligent Chatbot

一个使用 Python、Streamlit 和 Ollama 搭建的本地聊天机器人。你可以在浏览器里和 Qwen 模型进行多轮对话，模型生成的回复会逐段显示。

## 功能

- **多轮对话**：每次提问都会把当前会话的聊天记录一起发送给模型，方便接着上文追问。
- **流式回复**：文字随模型生成逐步显示。
- **本地推理**：默认连接本机的 Ollama 服务，使用时无需配置云端 API Key。

## 快速开始

以下命令以 macOS 为例。请先安装 Python 3、Git 和 Ollama。

### 1. 下载项目并安装依赖

```bash
git clone https://github.com/wangxiaolong-1/Intelligent_Chatbot.git
cd Intelligent_Chatbot

python3 -m venv .venv
source .venv/bin/activate
python -m pip install streamlit ollama
```

### 2. 启动 Ollama 并下载模型

打开 Ollama 应用。如果你通过命令行启动 Ollama，可以在单独的终端窗口执行 `ollama serve`，并保持该窗口运行。

```bash
ollama pull qwen3.5:4b-mlx
```

项目默认使用适用于 Apple 芯片 Mac 的 MLX 版本。如果你的设备不支持 MLX，可以执行 `ollama pull qwen3.5:4b`，再把 `python_ollama.py` 中 `chat_message_response` 的默认 `model` 改为 `qwen3.5:4b`。

### 3. 启动聊天界面

```bash
python -m streamlit run main.py
```

打开终端显示的本地地址，通常是 `http://localhost:8501`。可以先问「用三句话解释什么是大语言模型」，再追问「能举个例子吗？」来体验多轮对话。

## 文件说明

| 文件 | 用途 |
| --- | --- |
| `main.py` | 构建 Streamlit 聊天界面，保存当前会话的消息并显示流式回复。 |
| `python_ollama.py` | 连接 Ollama 服务，发送聊天消息并逐段返回模型回复。 |
| `.gitignore` | 忽略 Python 生成的 `__pycache__/` 缓存目录。 |

## 常见问题

**网页能打开，但机器人提示请求模型时出现异常。**

先确认 Ollama 正在运行，默认服务地址是 `http://127.0.0.1:11434`。再执行 `ollama ls`，确认已下载的模型名称与 `python_ollama.py` 中的默认 `model` 一致。详细错误可以在启动 Streamlit 的终端里查看。
