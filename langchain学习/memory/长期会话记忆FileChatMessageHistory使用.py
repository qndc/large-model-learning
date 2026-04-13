from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate, \
    MessagesPlaceholder
from langchain_core.runnables import RunnableWithMessageHistory

from langchain学习.memory.长期会话记忆FileChatMessageHistory import FileChatMessageHistory
from models import get_lc_model_client

# 获取模型
model = get_lc_model_client()

# 定义提示词
prompt = ChatPromptTemplate.from_messages([
    SystemMessagePromptTemplate.from_template("你需要根据会话历史回答用户问题："),
    MessagesPlaceholder("history"), # 历史消息占位符
    HumanMessagePromptTemplate.from_template("请回答如下问题:{input}")
])

# 定义解析器
parser = StrOutputParser()

# 定义chain
chain = prompt | model | parser

# 获取历史消息，返回history类，然后langchain的RunnableWithMessageHistory就会自己使用我们实现的父类的方法
def get_history(session_id):
    return FileChatMessageHistory(session_id=session_id,storage_path='./chat_history')


# 使用包装器，对原链路进行增强，增加获取历史消息的功能
chain_with_memory = RunnableWithMessageHistory(
    runnable=chain,
    get_session_history=get_history,
    input_messages_key="input", # 输入的消息key
    history_messages_key="history", # 消息占位符
)

if __name__ == '__main__':
    # session配置
    session_config = {"configurable": {"session_id": "user_001"}}

    # 执行
    # print(chain_with_memory.invoke(
    #     {"input": "你好，我叫小明"},
    #     config=session_config
    # ))
    #
    # print(chain_with_memory.invoke(
    #     {"input": "你好，我是谁？"},
    #     config=session_config
    # ))

    print(chain_with_memory.invoke(
        {"input": "你好，我是谁？"},
        config=session_config
    ))
