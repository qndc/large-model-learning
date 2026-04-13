"""
翻译服务客户端
"""

from langserve import RemoteRunnable

if __name__ == '__main__':
    client = RemoteRunnable("http://localhost:8000/translate")
    print(client.invoke({'language':'日语','text':'你好吗?'}))

