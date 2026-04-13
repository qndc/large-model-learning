from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnableLambda

from models import get_lc_model_client

#
#
# # 定义一些简单的 Runnable
# def add_one(x: int) -> int:
#     return x + 1
#
# def square(x: int) -> int:
#     return x * x
#
# def double(x: int) -> int:
#     return x * 2
#
# # 串行的方式
# chain1 = RunnableSequence(add_one, square,double)
# print(chain1.invoke(1)) # 8
#
# # 并行的方式
# chain2 = RunnableParallel(
#     add = add_one,  # 直接传函数，会被自动包装为 RunnableLambda
#     square = RunnableLambda(square), # 也可以显示包装为runnable
#     double = double,
# )
#
# print(chain2.invoke(1)) # {'add': 2, 'square': 1, 'double': 2}

# 假设我们有两个不同的提示模板
prompt1 = ChatPromptTemplate.from_template("用一句话描述 {topic}")
prompt2 = ChatPromptTemplate.from_template("用三个关键词概括 {topic}")

model = get_lc_model_client()
parser = StrOutputParser()

# 可以并行执行两个链
parallel_chain = RunnableParallel(
    description=prompt1 | model | parser,
    keywords=prompt2 | model | parser
)

# print(parallel_chain.invoke({"topic":"人工智能"}))

# 然后可以继续串联
full_chain = parallel_chain | RunnableLambda(lambda x: f"描述：{x['description']}\n关键词：{x['keywords']}")

result = full_chain.invoke({"topic": "人工智能"})
print(result)