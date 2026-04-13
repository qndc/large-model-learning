import requests
from langchain.agents import create_agent
from langchain_community.chat_models import ChatTongyi
from langchain_core.tools import tool


def get_city_coordinates(city_name: str) -> tuple:
    """通过Open-Meteo地理编码API获取城市的经纬度"""
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=1"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        if data.get("results"):
            result = data["results"][0]
            return result["latitude"], result["longitude"]
    return None, None

@tool(description="天气查询工具")
def get_weather(city:str) -> str:
    """
    获取指定城市的实时天气。
    Args:
       city: 城市名称（英文或拼音）
    """

    # 获取城市坐标
    coordinates = get_city_coordinates(city)
    print(f"当前城市:{city}, 坐标:{coordinates[0]} {coordinates[1]}")

    url = f"https://api.open-meteo.com/v1/forecast?latitude={coordinates[0]}&longitude={coordinates[1]}&current_weather=true"

    resp = requests.get(url)

    if resp.status_code == 200:
        data = resp.json()
        weather = data['current_weather']
        return f"{city}当前天气: 温度 {weather['temperature']}°C, 风速 {weather['windspeed']} km/h"
    else:
        return "抱歉，暂时无法获取天气信息。"

# 创建智能体
agent = create_agent(
    model = ChatTongyi(model="qwen3-max"), # 智能体的大脑
    tools=[get_weather], # 向智能体提供可以使用的工具集
    system_prompt="你是一个天气查询助手，可以帮助用户查询天气。", # 系统提示词
)

# res = agent.invoke(
#     {
#         "messages":[
#             {
#                 "role":"user",
#                 "content":"shenzhen今天天气如何?"
#             },
#         ]
#     }
# )

# 大模型的最终返回是在最后一个AIMessage，因为会调用tool，没调用一个tool都会显示在返回的结果中
# 好处在于你可以通过查看整个 messages 列表来了解 Agent 的完整执行轨迹——它调用了哪些工具、得到了什么结果、最后怎么回答的。这对调试和监控非常有用。
# print(res['messages'][-1].content)

# print("-"*50)

# 打印完整会话的链路
# for i, msg in enumerate(res['messages']):
#     msg_type = msg.__class__.__name__
#     if hasattr(msg, 'tool_calls') and msg.tool_calls:
#         # 有工具调用时，打印工具详情
#         print(f"{i}: {msg_type}: 调用工具 -> {msg.tool_calls}")
#     else:
#         # 普通消息，打印内容摘要
#         content_preview = msg.content[:50] if msg.content else "[空]"
#         print(f"{i}: {msg_type}: {content_preview}")


# 流式执行

for chunk in agent.stream(
    {"messages":[{"role":"user","content":"shenzhen今天天气如何?"}]},
    stream_mode="values"
):
    latest_message = chunk["messages"][-1]

    if latest_message.content:
        print(type(latest_message).__name__, latest_message.content)

    try:
        if latest_message.tool_calls:
            print(f"工具调用: {[tool_call['name'] for tool_call in latest_message.tool_calls]}")
    except AttributeError as e:
        pass
