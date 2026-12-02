# 导入streamlit 的库
import streamlit as st
from python_ollama import chat_message_response

# 构建页面标题
st.title('智能聊天机器人')

# 分割线
st.divider()

# 多轮对话代码实现
if 'message' not in st.session_state:
    # 第一次进来的时候，消息对象中是没有数据的
    st.session_state['message'] = []  # 初始化对象

    # 构建机器人说的第一句话
    # 存入消息对象中，以保证再次刷新的时候，有这行数据{'role': '角色', 'content': '内容'}
    st.session_state['message'].append({'role': 'assistant', 'content': '我是你的智能聊天助手，有什么可以帮到你嘛？'})


# 1. 先显示已有的聊天记录
for message in st.session_state['message']:
    st.chat_message(message['role']).write(message['content'])

# 2. 收到新问题后，马上显示
prompt = st.chat_input('请输入您的问题')
if prompt:
    # 存入用户说的话
    st.session_state['message'].append({'role': 'user', 'content':prompt})
    st.chat_message('user').write(prompt)

    with st.chat_message('assistant'):
        with st.spinner('正在思考中，请稍后……'):
            assistant_content = st.write_stream(    # 边接收、边显示内容
                chat_message_response(st.session_state['message'])
            )

    st.session_state['message'].append({
        'role': 'assistant',
        'content': assistant_content,
    })

