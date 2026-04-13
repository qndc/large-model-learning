
"""
向量存储服务
"""
from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings

import config_data as config


class VectorStoreService:

    def __init__(self, embedding):
        """初始化方法
        @:param embedding:嵌入模型的传入
        """
        self.embedding = embedding
        self.chroma_client = Chroma(
            collection_name=config.collection_name,
            embedding_function=embedding,
            persist_directory=config.persist_directory,
        )

    def get_retriever(self):
        """返回向量检索器，用于入链"""
        return self.chroma_client.as_retriever(search_kwargs={"k":config.similarity_threshold}) # 检索返回两个匹配的结果


if __name__ == '__main__':
    retriever = VectorStoreService(DashScopeEmbeddings(model="text-embedding-v4")).get_retriever()
    docs = retriever.invoke("身高183，体重150斤，适合什么码")
    for doc in docs:
        print(doc.page_content)