# 创建提示示例
from models import get_lc_model_client
import langchain
from langchain_core.prompts import PromptTemplate, FewShotPromptTemplate

langchain.debug = False

client = get_lc_model_client()

examples = [
    {"sinput":"2+2","soutput":"4","description":"加法运算"},
    {"sinput":"5-2","soutput":"3","description":"减法运算"},
]

# 配置示例格式
examples_prompt_tmplt_text = "算式: {sinput} 值:{soutput} 描述:{description}"

# 创建示例提示词模板
examples_prompt_template = PromptTemplate.from_template(examples_prompt_tmplt_text)

# 创建少样本提示词模板
prompt = FewShotPromptTemplate(
    example_prompt = examples_prompt_template,
    examples = examples,
    prefix = "你是一个数学专家，能够准确说出算式类型.",
    suffix = "现在给你算式：{input}, 值：{output}, 请告诉我类型:",
    input_variables = ["input", "output"]
)

# 查看少样本提示词
print(prompt.format(input = "2-1", output = "1"))

# 请求大模型
result = client.invoke(prompt.format(input = "2-1", output = "1"))

print(result.content)