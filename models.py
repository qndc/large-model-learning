import inspect
import os

from langchain_openai import ChatOpenAI

TONGYI_API_KEY = "DASHSCOPE_API_KEY"
TONGYI_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"
TONGYI_MAX_MODEL = "qwen-max-latest"
TONGYI_PLUS_MODEL = "qwen-plus"

DEEPSEEK_API_KEY = "Deepseek_Key"
DEEPSEEK_URL = "https://api.deepseek.com/v1"
DEEPSEEK_CHAT_MODEL = "deepseek-chat"
# DEEPSEEK_CHAT_MODEL = "deepseek-reasoner"

HUNYUAN_API_KEY = "HUNYUAN_API_KEY"
HUNYUAN_URL = "https://api.hunyuan.cloud.tencent.com/v1"
HUNYUAN_TURBO_MODEL = "hunyuan-turbos-latest"
HUNYUAN_T1_MODEL = "hunyuan-t1-latest"
HUNYUAN_LONGCONTEXT = "hunyuan-large-longcontext"

def get_lc_model_client(api_key=os.getenv(TONGYI_API_KEY),
                        base_url=TONGYI_URL,
                        model=TONGYI_PLUS_MODEL,
                        temperature=0.7,
                        verbose=False,
                        debug=False):
    """
        通过langchain获取指定平台和模型的客户端
        verbose，debug两个参数，分别控制是否输出调试信息，是否输出详细调试信息，默认不打印
    :param api_key:
    :param base_url:
    :param model:
    :param temperature:
    :param verbose:
    :param debug:
    :return:
    """
    function_name = inspect.currentframe().f_code.co_name
    if verbose:
        print(f"{function_name}-平台：{base_url},模型：{model},温度：{temperature}")
    if debug:
        print(f"{function_name}-平台：{base_url},模型：{model},温度：{temperature},api key:{api_key}")

    return ChatOpenAI(api_key=api_key, base_url=base_url, model=model, temperature=temperature,
                      extra_body={"enable_thinking":False})
