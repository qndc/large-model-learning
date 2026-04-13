from langchain_community.document_loaders import CSVLoader
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore

# 定义内存向量存储
vector_store = InMemoryVectorStore(
    embedding=DashScopeEmbeddings() # 指定向量模型
)

# 我们是把document添加到向量中，所以要加载文档
loader = CSVLoader(
    file_path='../../data/info.csv',
    encoding='utf-8',
    source_column='source' # 数据来源列
)


if __name__ == '__main__':

    # 加载文档
    documents = loader.load()

    # 添加文档到向量
    vector_store.add_documents(
        documents, # 被添加的文档，类型：list[document]
        ids=[ "id"+str(i) for i in range(1, len(documents)+1)] # 给添加的文档提供id(字符串), list[str]
    )

    # 删除向量
    # vector_store.delete(["id1","id2"])

    # 检索
    search_result = vector_store.similarity_search(
        "Python是不是简单易学", # 检索的内容
          3 # 检索的类型要几个
    )

    for document in search_result:
        print(document)

