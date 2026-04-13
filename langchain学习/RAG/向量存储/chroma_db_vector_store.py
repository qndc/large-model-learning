"""
把文档作为向量存储到向量数据库中
1. 要确保langchain-chroma 和chromadb 这两个库安装了
2. chromaDB 简介
    ChromaDB 既可以像 SQLite 那样嵌入在你的代码里直接运行，也可以像 MySQL 那样启动一个独立的服务器供客户端连接，下载驱动包的时候底层依赖的是sqlLite
    支持两种模式：
        嵌入式模式: 在代码中直接创建客户端对象，数据就保存在本地，无需连接远程服务器。
        客户端-服务器模式: 需要通过 HttpClient 指定服务器地址和端口进行连接
    只需 pip install chromadb。这个包本身既包含了启动服务器的功能，也包含了作为客户端连接服务器的功能

"""
from langchain_chroma import Chroma
from langchain_community.document_loaders import CSVLoader
from langchain_community.embeddings import DashScopeEmbeddings

# 定义chroma向量存储
chroma_vector_store = Chroma(
    collection_name="study_test", # 当前向量存储起个名字，类似于数据库的表的名称
    embedding_function=DashScopeEmbeddings() , # 文档嵌入模型
    persist_directory="./chroma_db" # 指定数据存放的文件夹
)

# 定义文档加载器
loader = CSVLoader(
    file_path='../../data/info.csv',
    encoding="utf-8",
    source_column="source"
)

if __name__ == '__main__':

    # 加载文档
    documents = loader.load()

    # 存储文档
    chroma_vector_store.add_documents(documents, ids=["id"+str(i) for i in range(1,len(documents)+1)])

    # 查询文档
    search_results = chroma_vector_store.similarity_search(
        "Python是不是简单易学",
        3, # 展示几条检索的结果
        filter={"source": "黑马程序员"}, # 根据指定字段过滤结果
    )

    for document in search_results:
        print(document)

