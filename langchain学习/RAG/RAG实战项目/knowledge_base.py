"""
知识库离线处理服务：知识库更新、文件内容md5去重
"""
import datetime
import hashlib
import os

from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

import config_data as config


def check_md5(md5_str):
    """
    检查传入的md5字符串是否已经存在，目前的md5字符串报错在md5.txt中
    :param md5_str:md5字符串
    :return False - 不存在，True - 存在
    """
    if not os.path.exists(config.md5_path):
        return False
    else:
        with open(config.md5_path, 'r', encoding='utf-8') as f:
            for line in f.readlines():
                line = line.strip() # 处理字符串前后的回车和空格
                if line == md5_str:
                    return True # 存在

            return False # 不存在



def save_md5(md5_str):
    """保存md5字符串"""
    with open(config.md5_path, 'a', encoding='utf-8') as f: # a 是追加
        f.write(md5_str + "\n")


def get_md5_str(input_str: str, encoding='utf-8'):
    """将传入的字符串转换为md5字符串"""
    str_bytes = input_str.encode(encoding=encoding)
    return hashlib.md5(str_bytes).hexdigest()


class KnowledgeBaseService:
    def __init__(self):
        # 先初始化本地文件夹，不存在创建，存在跳过
        os.makedirs(config.persist_directory, exist_ok=True),

        self.chroma_server = Chroma(
            collection_name=config.collection_name,
            embedding_function=DashScopeEmbeddings(model="text-embedding-v4"),
            persist_directory=config.persist_directory,
        ) # 向量存储器实例

        self.spliter = RecursiveCharacterTextSplitter(
            chunk_size=config.chunk_size,  # 分段的最大字符串
            chunk_overlap=config.chunk_overlap, # 分段直接允许重叠的字符数，用来保持语义一致性
            separators=config.separators, # 文本分段依据
            length_function=len  # 字符统计依据（函数）
        )  # 文本分割器实例


    def upload_by_str(self,data,filename):
        """
        将传入的字符串进行向量化，并保存到向量数据库中
        :param data:    知识内容
        :param filename:文件名
        :return:
        """
        # 获取传入字符的md5值
        md5_str = get_md5_str(data)

        # 判断是否存在，不存在就保存，存在就直接返回
        if check_md5(md5_str):
            return "内容已存在与知识库中，跳过处理"
        else:
            # 文档分割
            if len(data) > 1000:
                knowledge_chunks: list[str] = self.spliter.split_text(data)
            else:
                knowledge_chunks: list[str] = [data]

            # 向量化
            self.chroma_server.add_texts(
                knowledge_chunks,
                metadatas=[{
                    "source": filename,
                    "create_time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                } for _ in knowledge_chunks]  # 这里是每一个知识块都共用一个元数据
            )

            # 保存md5
            save_md5(md5_str)

            return "内容已保存到知识库中"



if __name__ == '__main__':
    print(KnowledgeBaseService().upload_by_str("testtest2","test.txt"))