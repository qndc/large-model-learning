"""
本地会话保存
"""
import json
import os
from typing import Sequence

from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.messages import BaseMessage, message_to_dict, messages_from_dict
import config_data as config


class FileChatMessageHistory(BaseChatMessageHistory):

    def __init__(self, session_id, storage_path):
        self.session_id = session_id
        self.storage_path = storage_path
        self.file_path = os.path.join(storage_path, session_id)  # 会话文件完整路径，这里是每个会话一个文件

        # 确保文件是存在的
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)

    def add_messages(self, messages: Sequence[BaseMessage]) -> None:
        """
        添加消息到已有的消息list中
        :param messages:    新消息
        :return:
        """
        # Sequence序列，类似于list、tuple元组，直接当做list用就行
        # 获取已有的消息，这里self.messages表示已有的消息，其实就是下面的messages函数，@property就是把messages函数作为了当前类的成员变量
        all_messages = list(self.messages) # all_messages是Sequence[BaseMessage]类型的
        all_messages.extend(messages) # 追加消息

        # 把数据同步写入到本地文件中，这里要注意，把类对象写入文件，本质上写的是一堆二进制，为了方便，我们把all_messages转为字典，借助json模块以Json字符串写入文件
        # 先把all_messages从BaseMessage的集合，转换为字典的集合
        new_messages = [message_to_dict(message) for message in all_messages]
        with open(self.file_path, 'w', encoding="utf-8") as f:
            json.dump(new_messages, f)

    @property
    def messages(self) -> Sequence[BaseMessage]:
        """从文件中获取消息"""
        # 文件里面存的是list[字典]，所以读取处理后，要把list[字典]转换为list[BaseMessage]，可以使用langchain提供的messages_from_dict方法
        try:
            with open(self.file_path, 'r', encoding="utf-8") as f:
                messages = json.load(f)
                return messages_from_dict(messages)
        except FileNotFoundError:
            return []


    def clear(self) -> None:
        """清除消息"""
        try:
            with open(self.file_path, 'w', encoding='utf-8') as f:
                json.dump([], f)
        except FileNotFoundError:
            pass  # 忽略异常

def get_history(session_id) -> FileChatMessageHistory:
    return FileChatMessageHistory(session_id, storage_path=config.chat_history_storage_path)