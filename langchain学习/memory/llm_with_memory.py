import langchain
import tiktoken
from Tools.scripts.dutree import store
from langchain_community.chat_message_histories import RedisChatMessageHistory
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.messages import trim_messages, BaseMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate, \
    MessagesPlaceholder
from langchain_core.runnables import RunnableWithMessageHistory, RunnablePassthrough
from transformers import AutoTokenizer

from models import get_lc_model_client

langchain.debug = True

prompt = ChatPromptTemplate.from_messages(
    [
        SystemMessagePromptTemplate.from_template("你是人工智能助手"),

        # 我们与大模型交互用的都是提示词，让大模型有记忆其实就是把历史对话放在每一次新对话的提示词中，所以需要一个占位符来存在历史消息
        MessagesPlaceholder(variable_name="history"), # 历史消息将插入这里

        HumanMessagePromptTemplate.from_template("{text}")
    ]
)

client = get_lc_model_client()

parser = StrOutputParser()

# 现在我们知道了历史消息插入到哪，还需要知道历史消息从哪儿取，对话结束后保存到哪，这里就需要用到存储消息历史的组件，比如 ChatMessageHistory， （实际应用中通常是数据库），也就是我们常说的存储层
store = {}
def get_session_history(session_id: str):
    if session_id not in store:
        # 每一个session_id都对应一个InMemoryChatMessageHistory对象，这里面是存放某个session_id的对话历史，而不是所有session_id的对话历史
        store[session_id] = InMemoryChatMessageHistory() # 这是内存保存，还支持RedisChatMessageHistory

    # 获取完整的历史记录，返回的是list
    # full_history = store[session_id].messages
    # newest_history = full_history[-10:] # 列表切片，返回最后10条历史记录
    # return InMemoryChatMessageHistory(messages=newest_history)
    return store[session_id]

# 创建上下文裁剪器，避免上下文超出限制
trimmer = trim_messages(
    max_tokens = 1000,
    strategy = "last", # 默认就是last
    include_system = True, # 永远保留system message
    token_counter=client,   # 这里如果交给大模型去计算token，如果大模型没有这个功能就会报错
    start_on="human",        # 裁剪后第一条必须是人类发的
)

# 构建 Chain：增加一个“裁剪”环节,我们在 prompt 之前，先拦截 chat_history 并对其进行裁剪
chain = (
    RunnablePassthrough.assign(
        history=lambda x: trimmer.invoke(x["history"]), # 这里就是先把history历史记录裁剪了，然后复制给history进行覆盖，这样prompt里面接收的history就是裁剪后的
    )
    | prompt
    | client
    | parser
)

# 创建RunnableWithMessageHistory，包装模型，就是负责请求大模型请组装历史消息，请求结束后保存消息 -- 也就是包装器
with_message_history = RunnableWithMessageHistory(
    runnable=chain, # 使用的模型
    get_session_history=get_session_history, # 存储层
    input_messages_key="text", # 输入的消息key
    history_messages_key="history", # 消息占位符
)

# session配置
session_config={"configurable": {"session_id": "user_001"}}

# 调用时传入 session_id
# print(with_message_history.invoke(
#     {"text": "你好，我叫小明"},
#     config=session_config
# ))
#
# print(with_message_history.invoke(
#     {"text": "你好，我是谁？"},
#     config=session_config
# ))

chain.get_graph().print_ascii()
print(chain.input_schema.model_json_schema())
print(chain.output_schema.model_json_schema())