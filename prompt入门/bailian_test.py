import os

from openai import OpenAI

clent = OpenAI(
    # 若没有配置环境变量，请用百炼API Key将下行替换为：api_key="sk-xxx"
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)

def get_completion( prompt,model="qwen-plus"):
    response = clent.chat.completions.create(
        # 模型列表：https://help.aliyun.com/zh/model-studio/getting-started/models
        model=model,
        # message 表示用户输入的内容，role表示我们和大模型扮演的角色，
        messages=[
            {
                "role": "system",  # 指定大模型的角色，默认为system，必须放在最前面
                "content": "你是人工智能助手，你是百科全书",
            },
            {
                "role": "user",  # 指定用户的角色，默认为user
                "content": prompt
            }
        ]
    )
    # {"id":"chatcmpl-8f095ff8-8c57-98a2-9fb1-6c66afa3dd02","choices":[{"finish_reason":"stop","index":0,"logprobs":null,"message":{"content":"负面","refusal":null,"role":"assistant","annotations":null,"audio":null,"function_call":null,"tool_calls":null}}],"created":1771147360,"model":"qwen-plus","object":"chat.completion","service_tier":null,"system_fingerprint":null,"usage":{"completion_tokens":1,"prompt_tokens":42,"total_tokens":43,"completion_tokens_details":null,"prompt_tokens_details":{"audio_tokens":null,"cached_tokens":0}}}
    return response.choices[0].message.content
    # return response.model_dump_json()

prompt = """
将文本分类为中性、负面或正面。
文本：我认为这次假期很糟糕。
情感：
"""


print(get_completion(prompt))


