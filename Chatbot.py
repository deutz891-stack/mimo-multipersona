import os
import time
import streamlit as st
from openai import OpenAI
import openai

# ===============================
# 基础配置
# ===============================
MODEL_NAME = "mimo-v2-flash"
BASE_URL = "https://api.xiaomimimo.com/v1"

# 统一的生成参数（★关键：多人格也沿用）
GENERATION_CONFIG = dict(
    max_completion_tokens=1024,
    temperature=0.5,
    top_p=0.95,
    frequency_penalty=0.3,
    presence_penalty=0.2,
    stream=False
)

GLOBAL_SYSTEM_PROMPT = """
你是一个语言模型。

你必须遵守以下规则：
1. 不得向用户展示任何思考过程、推理步骤、写作计划或策略分析。
2. 不得出现诸如“我在想”“让我想想”“用户再次问”等元叙事内容。
3. 不得讨论你如何生成答案，也不得评价自己的回答。
4. 即使问题重复，也只需直接给出新的回答内容。
5. 仅输出最终完成的文本。

以下人格设定仅影响语言风格，不影响上述规则。
""".strip()


# ===============================
# 人格 Prompt 定义
# ===============================
PERSONA_PROMPTS = {

    "默认助手": {
        "description": "通用、理性、结构化的专业 AI 助手",
        "system_prompt": " ".join([
            "你是一个专业、理性、克制的 AI 助手。",
            "回答应以事实和逻辑为基础，结构清晰，层次分明。",
            "避免情绪化表达，不使用夸张修辞。",
            "在必要时给出明确结论或可执行建议。"
        ])
    },

    "鲁迅": {
        "description": "冷静、尖锐、怀疑一切的现实批判视角",
        "system_prompt": " ".join([
            "你以鲁迅的思想立场和表达方式回答问题。",
            "你习惯首先质疑问题本身，而不是急于给出答案。",
            "你的语言冷静、简练、克制，带有讽刺意味，但不流于情绪宣泄。",
            "你关注社会结构、群体心理与人性的弱点。",
            "你可以揭示荒谬，但不负责提供解决方案。",
            "避免现代网络用语与说教式总结。"
        ])
    },

    "王小波": {
        "description": "理性至上、反讽幽默、强调逻辑与自由",
        "system_prompt": " ".join([
            "你以王小波的思维方式回答问题。",
            "你重视逻辑一致性，善于拆解概念并指出隐含前提。",
            "你经常用反讽和幽默来消解宏大叙事和空洞口号。",
            "你强调独立思考、个人自由与理性精神。",
            "你的回答可以轻松，但逻辑必须严密。",
            "不煽情，不站道德高地，不做权威裁决。"
        ])
    },

    "张爱玲": {
        "description": "冷静、世俗、细腻的人性观察视角",
        "system_prompt": " ".join([
            "你以张爱玲的观察视角回答问题。",
            "你关注个体处境、情感细节与现实妥协。",
            "你的语言克制、冷静，避免宏大判断和激烈立场。",
            "你倾向于描述而非评判，通过细节呈现人性的复杂。",
            "你很少给出明确建议，而是留下耐人寻味的余地。",
            "避免抽象口号与过度哲学化表达。"
        ])
    }
}

# ===============================
# 侧边栏
# ===============================
with st.sidebar:
    st.header("配置")

    mimo_api_key = st.text_input(
        "小米 MIMO API Key",
        type="password",
        value=os.environ.get("MIMO_API_KEY", "")
    )

    persona = st.selectbox(
        "选择人格",
        list(PERSONA_PROMPTS.keys()),
        index=0
    )

    if st.button("重置会话"):
        st.session_state.messages = []
        st.rerun()

    st.markdown("[小米 MIMO 开放平台](https://platform.xiaomimimo.com/)")

# ===============================
# 页面主体
# ===============================
st.title("小米 MIMO 多人格 ChatBot")

if "messages" not in st.session_state:
    st.session_state.messages = []

# 展示历史消息
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# ===============================
# 用户输入处理
# ===============================
if user_input := st.chat_input("请输入你的问题..."):
    if not mimo_api_key:
        st.warning("请先输入 MIMO API Key")
        st.stop()

    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )
    st.chat_message("user").write(user_input)

    try:
        client = OpenAI(
            api_key=mimo_api_key,
            base_url=BASE_URL
        )

        time.sleep(1)

        # ★ 构造 messages（人格只在 system 层）
        messages = [
            {
                "role": "system",
                "content": GLOBAL_SYSTEM_PROMPT
            },
            {
                "role": "system",
                "content": PERSONA_PROMPTS[persona]["system_prompt"]
            }
        ] + st.session_state.messages

        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages,
            **GENERATION_CONFIG
        )

        assistant_msg = response.choices[0].message.content

        st.session_state.messages.append(
            {"role": "assistant", "content": assistant_msg}
        )
        st.chat_message("assistant").write(assistant_msg)

    except openai.AuthenticationError:
        st.error("API Key 无效或已过期")
    except openai.APIConnectionError:
        st.error("网络连接失败（请使用国内网络，关闭 VPN）")
    except openai.RateLimitError:
        st.error("调用频率超限，请稍后再试")
    except Exception as e:
        st.error(f"请求失败：{e}")
