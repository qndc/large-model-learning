from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate

from models import get_lc_model_client

client = get_lc_model_client()

prompt = ChatPromptTemplate.from_messages(
    [
        SystemMessagePromptTemplate.from_template("你是人工智能助手"),
        HumanMessagePromptTemplate.from_template("{text}")
    ]
)

parser = StrOutputParser()

chain = prompt | client | parser

print(chain.invoke({"text":"你好，我是邓超"})) # 哇！邓超老师您好！
print(chain.invoke({"text":"你好，我是谁？"})) # 你好！😊 我还不知道你是谁呢——你没有告诉我你的名字或身份。