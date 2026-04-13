"""
使用链的方式与大模型交互，主要分为三部分
1. 客户端
2. 提示词模板
3. 输出解析器
"""
import langchain
from fastapi import FastAPI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate
from langserve import add_routes

from models import get_lc_model_client

# 开启调试模式
langchain.debug = True

# 客户端构建
client = get_lc_model_client(verbose=True)

# 构建提示词模板
chat_template = ChatPromptTemplate.from_messages([
    SystemMessagePromptTemplate.from_template('你是翻译专家，请翻译将下面的内容翻译为{language}'),
    HumanMessagePromptTemplate.from_template('{text}')
])

# 构建解析器
parser = StrOutputParser()

# 组成链
chain = chat_template | client | parser

# 发布为REST API
app = FastAPI(
    title="翻译API",
    version="1.0",
    description="一个使用LangServe部署的翻译服务"
)

# 将链注册为API端点
add_routes(app,chain,path='/translate')

# 启动服务
if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)

