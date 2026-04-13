# 读取API KEY
import langchain
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate, SystemMessagePromptTemplate, \
    HumanMessagePromptTemplate

from langchain学习.chain_prompt_parser_service import chat_template
from models import get_lc_model_client

# 使用langchain语法调用大模型
# client = ChatOpenAI(
#     api_key=os.getenv("DASHSCOPE_API_KEY"),
#     base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
#     model="qwen-plus")
client = get_lc_model_client(verbose=True)

langchain.debug = False

# # 实现翻译助手
# msg = [
#     ('system','你是翻译助手，请将下面的内容翻译为英文'),
#     ('user','')
# ]
# # 调用模型
# result = client.invoke(msg)
# print(result)

# # 原始文字模板，{}是占位符
# temp_str = "你是一个专业的程序员，请对 {text} 进行简短描述"
#
# # 使用langchain提供的提示词模板,字符串模板:PromptTemplate，可以解析字符串中的
# prompt_temp = PromptTemplate.from_template(temp_str) # 将字符串转换为langchain的字符串提示词模板
# prompt = prompt_temp.format(text="langchain") # 可以使用langchain的字符串提示词模板进行字符串的格式化
#
# result = client.invoke(prompt)
# print(result)

# 提示词模板的第二种写法
# chat_temp = ChatPromptTemplate.from_messages([
#     SystemMessagePromptTemplate.from_template(
#         input_variables=['text'],
#         template="请将下面的内容翻译成 {language}"
#     ),
#     HumanMessagePromptTemplate.from_template("{text}")
# ])

# # 聊天模型提示词模板，使用的时候需要有角色，参与角色扮演
# chat_template = ChatPromptTemplate.from_messages([
#     # ('system',"请将下面的内容翻译成 {language}"),
#     # ('human',"{text}")
#     # 也可以下面的方式写提示词
#     SystemMessagePromptTemplate.from_template("请将下面的内容翻译成 {language}"),
#     HumanMessagePromptTemplate.from_template("{text}")
# ])
#
# # 调用大模型
# result = client.invoke(chat_template.format(language="韩语",text ="你好呀，今天怎么样？"))
# print(result)

# chat_template = ChatPromptTemplate.from_messages([
#     SystemMessagePromptTemplate.from_template('你是一个翻译专家，请将下面的内容翻译为{language}'),
#     HumanMessagePromptTemplate.from_template('{text}')
# ])
#
#
#
#
# result = client.invoke(chat_template.format(language='日语',text='谢谢你'))
#
# # 使用字符串解析器
# parser = StrOutputParser()
# print(parser.invoke(result))

# langchain.debug = False
#
# chat_template = ChatPromptTemplate.from_messages([
#     SystemMessagePromptTemplate.from_template("你是AI翻译助手，你不能做翻译依赖的其他事情，请将下面的内容翻译为{language}"),
#     HumanMessagePromptTemplate.from_template("{text}")
# ])
#
# output_parser = StrOutputParser()
#
# chain = chat_template | client | output_parser
#
# print(chain.invoke({'language':"日语","text":"你好呀，初次见面"}))

# client = get_lc_model_client(verbose=True)

prompt = ChatPromptTemplate.from_messages([
    SystemMessagePromptTemplate.from_template("你是AI旅游规划专家,请帮你根据用户的问题规划旅游计划"),
    HumanMessagePromptTemplate.from_template("{question}")
])

res = client.stream(prompt.format(question="请帮忙规划一下去上海3天2夜的行程"))

# 流式输出
for chunk in res:
    print(chunk.content, end='', flush=True)