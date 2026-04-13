import time

import  streamlit as st

from rag import RagService
import config_data as config

st.title("智能客服")
st.divider()

# 在页面最下方提供用户输入栏
prompt = st.chat_input()

# 缓存会话历史，如果不保存，每次发送消息都会从上到下执行一次，相当于每次聊天都是最新的
if "message" not in st.session_state:
    st.session_state["message"] = [
        {
        "role":"assistant",
        "content": "你好，有什么可以帮助您？"
         }
    ]

# 缓存rag服务实例，不然的话每次都会重新创建
if "rag_service" not in st.session_state:
    st.session_state["rag_service"] = RagService()

# 进入页面展示所有历史记录
for message in st.session_state["message"]:
    st.chat_message(message["role"]).write(message["content"])



if prompt :

    # 在页面输出用户的提问
    st.chat_message("user").write(prompt)

    # 保存用户提问
    st.session_state["message"].append(
        {
            "role": "user",
            "content": prompt
        }
    )

    answer = []
    with st.spinner("智能客服思考中..."):

        # 调用大模型
        rag_service = st.session_state["rag_service"]
        # 这里需要注意的是，流式输出返回的不是一个字符串，是一个而是一个可以逐块产生数据的迭代器
        # 根据你是同步还是异步调用，它会返回一个 Iterator（迭代器） 或 AsyncIterator（异步迭代器）。你可以用 for 或 async for 循环来遍历它，从而逐块获取模型生成的内容
        # 虽然可以在网页上展示出来，但是没法直接保存到st的session_state中，我需要给他转换为一个list[str]
        stream_result = rag_service.chain.stream({"input": prompt},config=config.session_config)

        # 这里的妙用就在于，在下面write的时候返回前端的还是一个chunk，可以展示流式的效果，还能够在每次展示chunk的时候，还能给answer拼接结果
        def capture(generator, cache_list):
            for chunk in generator:
                cache_list.append(chunk)
                yield chunk

        # 输出智能客服的回答
        st.chat_message("assistant").write(capture(stream_result,answer))

        # 保存只能客服的回答
        st.session_state["message"].append({
            "role": "assistant",
            "content": "".join(answer)
        })
