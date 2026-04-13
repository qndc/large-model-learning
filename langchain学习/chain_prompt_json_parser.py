import langchain
from langchain_community.llms.tongyi import Tongyi
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from langchain_core.prompts import PromptTemplate

from models import get_lc_model_client

# langchain.debug = True

model = get_lc_model_client()

first_prompt = PromptTemplate.from_template(
    "我邻居姓:{lastname}，刚生了{gender}，请起名，封装成JSON格式返回给我，"
    "要求key是name, value是起的名字，请严格遵守格式要求"
)

second_prompt = PromptTemplate.from_template(
    "姓名{name}，请帮我解析含义。"
)

str_parse = StrOutputParser()

json_parser = JsonOutputParser()

chain = first_prompt | model | json_parser | second_prompt | model | str_parse

res = chain.stream({"lastname":"邓","gender":"男该"})

for chunk in res:
    print(chunk, end='',flush=True)
