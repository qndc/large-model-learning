"""
embedding models 是文本嵌入模型，把输入的内容转换为浮点数列表（向量）
"""
from langchain_community.embeddings import DashScopeEmbeddings

# 初始化嵌入模型对象，默认使用的是：text-embedding-v1
embed = DashScopeEmbeddings()

# 测试
# print(embed.embed_query("我喜欢你"))
# 批量转换
print(embed.embed_documents(['我喜欢你','你好吗','晚上吃的啥']))

