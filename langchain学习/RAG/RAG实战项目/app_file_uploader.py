"""
基于Streamlit完成web网页上传服务

pip install streamlit
"""
import time

import streamlit as st

from knowledge_base import KnowledgeBaseService

# 添加网页标题
st.title("知识库更新")

# 文件上传
upload_file = st.file_uploader(
    "请上传TXT文件",
    type=["txt"],
    accept_multiple_files=False, # false表示仅接受一个文件的上传
    max_upload_size= 10 # MB
)

# 统计文件上传个数， 避免页面刷新导致计数器重置
if "counter" not in st.session_state:
    st.session_state["counter"] = 0

# 保存知识库写入服务到session中，避免页面刷新导致服务重新创建，浪费资源
if "service" not in st.session_state:
    st.session_state["service"] = KnowledgeBaseService()

if upload_file is not None:
    file_type = upload_file.type
    file_name = upload_file.name
    file_size = upload_file.size / 1024  # B 转为 KB

    st.subheader(f"文件名:{file_name}")
    st.write(f"文件类型:{file_type} | 文件大小:{file_size:.2f} KB")

    file_content = upload_file.getvalue().decode("utf-8")

    # 计数
    st.session_state["counter"] += 1

    # 加载动画
    with st.spinner("载入知识库中..."):

        time.sleep(2) # 2秒

        # 写入知识库
        result = st.session_state["service"].upload_by_str(file_content, file_name)

        st.write(f'上传结果:{result}，当前上传了{st.session_state["counter"]}个文件')
