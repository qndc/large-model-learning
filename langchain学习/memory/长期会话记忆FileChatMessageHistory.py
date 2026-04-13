import json
import os
from typing import Sequence

from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.messages import BaseMessage, message_to_dict, messages_from_dict


# langchain内置消息转换工具
# message_to_dict: 单个消息对象（BaseMessage类实例）-> 字典, AIMessage、SystemMessage、HumanMessage等都是它的子类
# messages_from_dict: [字典、字典、...] -> [消息、消息、...]

class FileChatMessageHistory(BaseChatMessageHistory):

    # 初始化函数
    def __init__(self, session_id, storage_path):
        self.session_id = session_id # 会话id
        self.storage_path = storage_path # 存储的文件夹路径
        self.file_path = os.path.join(storage_path, session_id) # 会话文件完整路径

        # 确保文件是存在的
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)


    def add_messages(self, messages: Sequence[BaseMessage]) -> None:
        """
        添加消息到已有的消息list中
        :param messages:    新消息
        :return:
        """
        # Sequence序列，类似于list、tuple元组，直接当做list用就行
        # 获取已有的消息，这里self.messages表示已有的消息，我们没有定义，实际上父类已经定义了，我们继承了所以直接用
        all_messages = list(self.messages)
        all_messages.extend(messages) # 追加新消息

        # 把数据同步写入到本地文件中，这里要注意，把类对象写入文件，本质上写的是一堆二进制，为了方便，我们把BaseMessage消息转为字典，借助json模块以Json字符串写入文件
        # new_messages = []
        # for message in messages:
        #     msg = message_to_dict(message)
        #     new_messages.append(msg)

        # 推导式，这里执行完后，new_messages里面存的是一一个的字典
        new_messages = [message_to_dict(message) for message in all_messages]

        # 写入文件，这里的w，是覆盖写入
        with open(self.file_path, 'w', encoding='utf-8') as f:
            json.dump(new_messages, f)


    @property # 相当于把这个方法变成了成员变量
    def messages(self) -> list[BaseMessage]:
        """从文件中获取消息"""
        # 文件里面存的是list[字典]，所以读取处理后，要把list[字典]转换为list[BaseMessage]，可以使用langchain提供的messages_from_dict方法
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                messages_data = json.load(f)
                return messages_from_dict(messages_data)
        except FileNotFoundError:
            return []


    def clear(self) -> None:
        """清除消息，直接把文件清空即可"""
        try:
            with open(self.file_path, 'w', encoding='utf-8') as f:
                json.dump([], f)
        except FileNotFoundError:
            pass # 忽略异常