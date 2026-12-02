import ollama


# 定义一个函数，请求 客户端发送给服务器 响应 服务器响应给客户端
def chat_message_response(messages, host='http://127.0.0.1:11434', model='qwen3.5:4b-mlx'):
    response_content = ''
    try:
        # 1.创建客户端
        ollama_client = ollama.Client(host)

        # 2.发送请求 访问ollama
        result = ollama_client.chat(model=model, messages=messages, stream=True)

        # 保证流式输出
        for chunk in result:
            content = chunk.message.content
            if content:
                response_content += content
                yield content

        # 如果返回结果为空，输出这些
        if not response_content or not response_content.strip():
            yield '模型没有返回文字，请再试一次。'

    except Exception as e:
        print(e)
        yield '\n\n请求模型时出现异常，请再试一次。'