from operator import itemgetter

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda, RunnablePassthrough
from langchain_core.runnables import chain
from models import get_lc_model_client


# 定义普通函数
def add_one(x: int) -> int:
    """Add one to the end of an integer"""
    return x + 1

# 用RunnableLambda包装普通函数
runnable = RunnableLambda(add_one)

# 运行
# print(runnable.invoke(1))
# print(runnable.batch([1,2,3]))

# # 1. 定义一个格式化函数
# def to_titlecase(text: str) -> str:
#     """将文本转换为标题格式"""
#     return text.title()
#
# # 2. 定义一个计算长度的函数，并打印中间结果（用于调试）
# def log_and_get_len(text: str) -> int:
#     print(f"中间结果: {text}")
#     return len(text)
#
# # 构建一个链
# prompt = ChatPromptTemplate.from_template("给{topic}一个一句话描述")
# client = get_lc_model_client()
# parser = StrOutputParser()
#
# chain = prompt | client | parser | RunnableLambda(to_titlecase) | RunnableLambda(log_and_get_len)
#
# # 执行
# result = chain.invoke({"topic":"人工智能"})
# print(f"最终结果:{result}")


# # RunnableLambda 包装的函数只能接收一个参数。如果你的函数需要多个参数，可以通过一个包装函数将多个参数整合成一个字典传入
# def multiply_lengths(text1: str, text2: str) -> int:
#     return len(text1) * len(text2)
#
# # 定义包装函数，在函数中调用原始函数
# def wrapper_function(input_dict: dict) -> int:
#     return multiply_lengths(input_dict["text1"], input_dict["text2"])
#
# chain = (
#     {
#         "text1": itemgetter("input1"),  # 这里的itemgetter是从字典中获取指定键的值
#         "text2": itemgetter("input2")
#     } # 这里的字典是作为下面组件的输入
#     | RunnableLambda(wrapper_function)
# )
#
# # 执行
# print(chain.invoke({"input1": "hello", "input2": "world"})) # 25




# 假设我们有一个处理新问题的链
# contextualize_question = ... (一些 LangChain 组件)

# 这个函数根据是否有聊天历史，决定返回一个 Runnable 链，还是返回一个简单的 Passthrough
@chain # 引入from langchain_core.runnables import chain  ， 或者用 RunnableLambda 包装
def contextualize_if_needed(input_: dict): # 这里不固定返回值类型
    if input_.get("chat_history"):
        # 如果有历史，返回一个用于处理上下文的 Runnable 链（这里用字符串代替演示）
        # 注意：这里返回的是 RunnableLambda(lambda x: f"基于历史的问: {x['question']}") 这样的对象
        return RunnableLambda(lambda x : f"基于历史的问:{x['question']}")
    else:
        # 如果没有历史，直接返回问题本身
        return itemgetter("question")

# 完整的链
full_chain = (
    RunnablePassthrough.assign(question=RunnablePassthrough().pipe(contextualize_if_needed))
    # ... 后续处理
)

# 当有历史时，contextualize_if_needed 返回的 Runnable 会被自动调用
result1 = full_chain.invoke({"question": "埃及呢？", "chat_history": ["人类: 印尼人口多少", "AI: 约2.76亿"]})
print(result1)  # 输出: 基于历史的问: 埃及呢？

# 当没有历史时，直接获取问题
result2 = full_chain.invoke({"question": "埃及呢？", "chat_history": []})
print(result2)  # 输出: 埃及呢？