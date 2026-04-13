from langchain_core.runnables import RunnablePassthrough, RunnableLambda

# passthrough = RunnablePassthrough()
#
# result = passthrough.invoke({"name": "Alice", "age": 30})
#
# print(result) # {'name': 'Alice', 'age': 30}, 真就是原封不动的传递输入，输出等于输入

# 原始输入
input_data = {"name": "Alice", "age": 30}

# 定义一些处理逻辑
def get_birth_year(age):
    from datetime import datetime
    return datetime.now().year - age

def create_greeting(name):
    return f"Hello, {name}!"

# 使用assign添加新字段，把输出与输入整合为一个新字典
chain = RunnablePassthrough.assign(
    birth_year = RunnableLambda(lambda x: get_birth_year(x["age"])),
    greeting = RunnableLambda(lambda x: create_greeting(x["name"])),
)

print(chain.invoke(input_data)) # {'name': 'Alice', 'age': 30, 'birth_year': 1996, 'greeting': 'Hello, Alice!'}

