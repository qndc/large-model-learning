import langchain
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda, RunnablePassthrough
from langchain_core.vectorstores import InMemoryVectorStore

from models import get_lc_model_client

langchain.debug = True

# 构建模型
model = get_lc_model_client(verbose=True)

# 构建提示词模板
chat_prompt = ChatPromptTemplate([
    ("system","根据我提供的参考资料，简洁和专业的回答用户的问题，参考资料:{context}"),
    ("user","用户提问:{input}")
])

# 构建输出解析器
parser = StrOutputParser()

# 构建向量存储
vector_store = InMemoryVectorStore(embedding=DashScopeEmbeddings())

# 准备资料，可以使用文档加载器和add_documents添加数据，也可以直接使用add_texts添加数据，传入的是list[str]
vector_store.add_texts(["减肥就是要少吃多练","在减肥期间吃东西很重要，清淡少油控制卡路里摄入并运动起来","跑步是很好的运动哦"])

# 用户的提问
input_text = "如何减肥？"

# 检索文档
documents = vector_store.similarity_search(input_text,3)

# document转换为字符串
def get_context(docs: list[Document]) -> str:
    reference_text = "["
    for document in docs:
        reference_text += document.page_content
    reference_text += "]"
    return reference_text

# 打印提示词内容
def print_prompt(prompt):
    print(prompt.to_string())
    print("="*20)
    return prompt

# 我们现在是通过手动的方式进行检索，那我们也是可以把RAG的检索作为chain的一部分，as_retriever返回的是VectorStoreRetriever
# VectorStoreRetriever继承BaseRetriever，BaseRetriever继承了RunnableSerializable，RunnableSerializable继承了Runnable，所以可以直接入链
retriever = vector_store.as_retriever(search_kwargs={"k":2})

"""
现在分析一下retriever和chat_prompt的输入输出
retriever：
    - 输入：用户的提问          str
    - 输出：向量库的检索结果     list[document]
chat_prompt：
    - 输入：用户的提问 + 向量库的检索结果   dict
    - 输出：完整的提示词                 PromptValue
如果不转换的话，检索结果是无法直接提供给提示词模板的，所以我们需要把用户的提问和向量库的检索结果转换为字典: {context:"",input:""}
因为链是下一个的输入是上一个的输出，所以只取retriever的输出是不够的，因为会把用户的输入丢掉了，所以要用RunnablePassthrough
"""

# 构建执行链
chain = ( {"input": RunnablePassthrough(),"context":retriever | RunnableLambda(get_context) } |
         chat_prompt | RunnableLambda(print_prompt) | model | parser)


# 如果通过invoke调用，那么链上的所有组件都是使用Invoke进行执行
# 这里的input_text本来只会给到retriever,但是使用了RunnablePassthrough()，所以也会拿到一份输入，RunnablePassthrough()就是作为占位符的作用
# RunnablePassthrough 本身是一个特殊的 Runnable，它什么都不做，只是原封不动地传递输入
result = chain.invoke(input_text)

print(result)

