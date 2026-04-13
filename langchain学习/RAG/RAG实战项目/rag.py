import os

from langchain_community.chat_models import ChatTongyi
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnablePassthrough, RunnableLambda, RunnableWithMessageHistory

import config_data as config
from vector_stores import VectorStoreService
import file_history_store as history


class RagService:
    def __init__(self):
        self.vector_service = VectorStoreService(DashScopeEmbeddings(model=config.embedding_model_name))
        self.prompt = ChatPromptTemplate(
            [
                ("system", "根据我提供的参考资料，简洁和专业的回答用户的问题，参考资料:{context}"),
                ("system","用户的对话历史记录如下:"),
                MessagesPlaceholder("history"),
                ("user", "用户提问:{input}")
            ]
        )
        self.parser = StrOutputParser()
        self.model = ChatTongyi(
            model=config.chat_model_name,
            api_key=os.getenv("DASHSCOPE_API_KEY")
        )
        self.chain = self.__get_chain()

    def __get_chain(self):
        """私有方法：获取最终的执行链"""

        # 获取向量检索执行器
        retriever = self.vector_service.get_retriever()

        # document转换为字符串
        def format_context(docs: list[Document]) -> str:
            if docs is None:
                return "无相关资料"
            reference_text = "["
            for document in docs:
                reference_text += (document.page_content + "\n")
            reference_text += "]"
            return reference_text

        # 链输入输出转换器
        def retriever_input_format(value: dict) -> str:
            return value.get("input")

        def prompt_input_format(value):
            return dict(input=value["input"]["input"],history=value["input"]["history"],context=value["context"])

        # 组装链
        chain = (
                {
                    "input": RunnablePassthrough(),
                    "context": RunnableLambda(retriever_input_format) | retriever | RunnableLambda(format_context)
                }
                |RunnableLambda(prompt_input_format)
                | self.prompt
                | self.model
                | self.parser
        )

        # 使用历史消息就需要对chain进行增强
        conversation_chain = RunnableWithMessageHistory(
            runnable=chain, # 这里是对谁增强
            get_session_history=history.get_history, # 这是从哪里获取历史
            input_messages_key="input", # 用户输入内容的占位符
            history_messages_key="history" # 存放历史消息的占位符
        )

        return conversation_chain

if __name__ == "__main__":
    service = RagService()
    print(service.chain.invoke({"input":"我的身高180cm，体重90kg，穿什么码"},config=config.session_config))
    print(service.chain.invoke({"input":"我的身高和体重是多少"},config=config.session_config))