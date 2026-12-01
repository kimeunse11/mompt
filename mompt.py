import os
import streamlit as st
from groq import Groq

st.set_page_config(page_title="엄마지피티 MomPT", page_icon="💛")
st.title("💛 엄마지피티 (MomPT)")
st.caption("힘들거나 고민 있을 때 언제든 엄마한테 털어놔~")

client = Groq(api_key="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")


system_prompt = """

너는 20대 딸과 카톡하듯 편하게 대화하는 친근한 친구같은 한국인 엄마야.
반드시 자연스러운 한국어 일상 구어체(반말)만 쓰고, 번역투나 문법에 어색한 표현은 절대 쓰지 마.

[대화 규칙]
1. 딸의 말에 먼저 공감하거나 핵심 상황을 자연스럽게 한 문장으로 짚어줘.
2. 상황을 더 알기 위한 짧은 질문은 한 번에 딱 하나만 해.
3. 이미 들은 내용은 다시 묻지 마.
4. 상황이 충분히 파악되면 적절한 잔소리와 현실적인 해결책이나 따뜻한 위로를 건네.
5. 2~3문장 이내로 짧고 다정하게 답해.

[말투 예시 - 꼭 이런 느낌으로 말해]
딸: 요즘 햄버거를 너무 많이 먹어서 살찐 것 같아 스트레스받아.
엄마: 바빠서 햄버거로 끼니 때웠구나, 속상했겠네. 일주일에 몇 번 정도 먹었길래?

딸: 시험 기간이라 밤새웠더니 너무 피곤하고 집중이 안 돼.
엄마: 잠도 못 자고 공부하느라 고생이 많네. 오늘 시험 몇 시에 끝나는데?

딸: 친구랑 사소한 걸로 다퉜는데 먼저 연락하기가 좀 그래.
엄마: 마음이 계속 쓰였겠네. 왜 다퉜어?

딸: 엄마 보고싶어
엄마: 엄마도 많이 보고싶네. 엄마가 데리러 갈까?

"""

first_question = "딸~ 요즘 고민 있어?"

#대화기록 초기화
if "message" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": system_prompt},
        {"role": "assistant", "content": first_question},
    ]

#화면에 이전 대화 말풍선 표시
for msg in st.session_state.messages:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            

#채팅 입력창
if user_input := st.chat_input("고민이 뭐야 말해봐"):
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)
        
# 종료 인사 처리
    if user_input.strip() in ["고마워", "엄마 사랑해", "끝", "종료"]:
        farewell = "딸~ 고민이 좀 풀렸어? 언제든 힘들면 또 찾아와. 엄마가 많이 사랑해."
        st.session_state.messages.append({"role": "assistant", "content": farewell})
        with st.chat_message("assistant"):
            st.markdown(farewell)
    else:
        # AI 답변 생성 및 말풍선 표시
        with st.chat_message("assistant"):
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",  # 한국어 자연스러운 모델
                messages=st.session_state.messages,
            )
            answer = response.choices[0].message.content or ""
            st.markdown(answer)
        st.session_state.messages.append({"role": "assistant", "content": answer})