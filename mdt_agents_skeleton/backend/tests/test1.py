import os
from openai import OpenAI
os.environ["ARK_API_KEY"] = "96642efb-643c-402e-b010-2e5c274e3f12"

# 配置豆包模型的API参数
# 1. 豆包模型的API基础地址（需替换为实际端点，例如火山引擎的豆包API地址）
DOUBAO_BASE_URL = "https://ark.cn-beijing.volces.com/api/v3"  # 示例地址，以实际为准
# 2. 豆包模型的API密钥（从服务提供商获取）
DOUBAO_API_KEY = os.getenv("ARK_API_KEY")

if not DOUBAO_API_KEY:
    raise ValueError("请设置环境变量DOUBAO_API_KEY（豆包模型的API密钥）")

# 初始化OpenAI客户端（指向豆包模型服务）
client = OpenAI(
    api_key=DOUBAO_API_KEY,
    base_url=DOUBAO_BASE_URL  # 关键：指定豆包模型的API地址
)

def stream_doubao_response(prompt: str, model: str = "doubao-seed-1-6-250615"):
    """
    流式调用豆包模型，逐token返回响应
    
    :param prompt: 用户输入的提示词
    :param model: 豆包模型名称
    """
    print("豆包响应：", end="", flush=True)
    
    # 发起流式请求
    stream = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        stream=True,  # 启用流式返回
        max_tokens=500,  # 限制最大生成长度
        temperature=0.7  # 控制输出随机性
    )
    
    # 逐token处理流式响应
    for chunk in stream:
        # 提取当前token（过滤空内容）
        token = chunk.choices[0].delta.content
        if token:
            print(token, end="", flush=True)  # 实时打印
    
    print("\n\n流式输出结束")

# 示例：调用豆包模型并流式输出
if __name__ == "__main__":
    user_prompt = "请用流式输出的方式，介绍一下豆包大模型的特点和优势。"
    stream_doubao_response(user_prompt)
    