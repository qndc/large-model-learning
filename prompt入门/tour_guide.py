import datetime
import os
from xmlrpc.client import DateTime

import yaml

from openai import OpenAI

# 1. 初始化大模型客户端 (以通义千问/豆包/OpenAI兼容接口为例)
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)


class AIService:
    def __init__(self, config_path='tour_guide.yaml'):
        # 加载配置文件
        with open(config_path, 'r', encoding='utf-8') as f:
            self.prompts = yaml.safe_load(f)

    def get_suggestion(self, city_name, model="qwen-plus"):
        # 2. 从配置中提取五层结构并组装
        p = self.prompts['tour_guide_v1']

        # 2. 获取当前真实日期并格式化
        now = datetime.datetime.now()
        real_date_str = now.strftime("%Y年%m月%d日")

        # 组装完整的 System Prompt，并将变量 {city} 替换为实际值
        system_content = (
            f"{p['role']}\n"
            f"{p['task'].format(city=city_name, current_date=real_date_str)}\n"
            f"{p['example']}\n"
            f"{p['constraints']}"
        )

        # 3. 构造请求消息
        messages = [
            {"role": "system", "content": system_content},
            {"role": "user", "content": f"我想去{city_name}旅游，请给点建议。"}
        ]

        # 4. 调用大模型并执行流式输出（体验更好）
        response = client.chat.completions.create(
            model=model,  # 替换为你实际使用的模型名称
            messages=messages,
            temperature=0.7,
            stream=True
        )

        # 5. 打印流式返回的内容
        print(f"--- 正在为您生成【{city_name}】的导游方案 (参考日期: {real_date_str}) ---\n")
        full_response = ""
        for chunk in response:
            content = chunk.choices[0].delta.content
            if content:
                print(content, end="", flush=True)
                full_response += content
        return full_response


# 执行程序
if __name__ == "__main__":
    ai_guide = AIService()
    ai_guide.get_suggestion("西安")