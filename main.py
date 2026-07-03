import os
import smtplib
from email.message import EmailMessage

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

# ──────────────────────────────────────────────
# 헬퍼 함수 1: 이메일 형식 검사
# 왜: 잘못된 주소로 자동 발송되는 사고를 막는 첫 관문 (RPA 안전장치)
# ──────────────────────────────────────────────
def is_valid_email(email):
    # "abc@naver.com" → ["abc", "naver.com"]
    email_parts = email.split("@")

    # 검사 1: @가 정확히 1개인가 (조각이 2개여야 함)
    if len(email_parts) != 2:
        return False

    # 검사 2: @ 앞뒤가 비어있지 않은가 ("@naver.com", "abc@" 차단)
    local_part, domain = email_parts
    if not local_part or not domain:
        return False

    # 검사 3: 도메인에 점(.)이 있는가 ("abc@naver" 차단)
    if "." not in domain:
        return False

    # 검사 4: 점으로 나눈 조각이 모두 차있고("naver..com" 차단),
    #         마지막 조각(com, kr 등)이 2글자 이상인가
    domain_parts = domain.split(".")
    return all(domain_parts) and len(domain_parts[-1]) >= 2


# ──────────────────────────────────────────────
# 헬퍼 함수 2: GPT 답변 생성 (4차시, 강사 코드)
# 왜: GPT 호출을 함수로 분리 → 버튼 코드가 짧아지고 재사용 가능
# ──────────────────────────────────────────────
def generate_reply(customer_message):
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "system",   # 하네스: 역할·회사명 지정
                "content": "너는 친절하고 정확한 고객 응대 이메일을 작성하는 AI 비서야. 우리회사 이름은 두드림이야",
            },
            {
                "role": "user",     # f-string으로 지시문 + 고객 문의를 한 메시지에
                "content": f"아래 고객 문의에 대한 이메일 답변을 한국어로 작성해줘.\n\n{customer_message}",
            },
        ],
    )
    return response.choices[0].message.content


# ──────────────────────────────────────────────
# 헬퍼 함수 3: 이메일 한 통을 만드는 함수 (6차시, 강사 코드)
# create_email_message(보내는 사람, 받는 사람, 제목, 내용)
# ──────────────────────────────────────────────
def create_email_message(sender, recipient, subject, body):
    message = EmailMessage()
    message['From'] = sender
    message['To'] = recipient
    message['Subject'] = subject
    message.set_content(body)
    return message


# ──────────────────────────────────────────────
# 헬퍼 함수 4: 실제로 Gmail을 통해 이메일을 보내는 함수 (6차시, 강사 코드)
# 왜: 편지 만들기(create)와 발송(send)을 분리 → 미리보기 재사용 가능
# ──────────────────────────────────────────────
def send_email(recipient, subject, body):
    sender = os.getenv("GMAIL_ADDRESS")
    app_password = os.getenv("GMAIL_APP_PASSWORD")

    if not sender or not app_password:
        raise ValueError(".env 파일에 GMAIL_ADDRESS 와 GMAIL_APP_PASSWORD 를 입력하세요. ")

    # 이메일 메시지 생성
    message = create_email_message(sender, recipient, subject, body)

    # Gmail SMTP 서버에 연결하여 이메일 전송 (SSL 암호화, 포트 465)
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(sender, app_password)
        smtp.send_message(message)


# ──────────────────────────────────────────────
# 화면 구성 (2차시 영역)
# ──────────────────────────────────────────────
st.set_page_config(page_title="AI 이메일 비서", page_icon="✉️")  # 브라우저 탭 제목·아이콘
st.title("AI 이메일 비서")
st.write("고객 문의를 입력하면 GPT가 이메일 답변 초안을 생성하고, 확인 후 발송하는 프로젝트입니다.")

recipient_email = st.text_input("수신자 이메일")                    # 한 줄 입력
subject = st.text_input("이메일 제목", value="고객 문의 답변 드립니다.")
customer_message = st.text_area("고객 문의 내용", height=180)       # 여러 줄 입력

# ──────────────────────────────────────────────
# 검증 + GPT 답변 생성 (3~4차시 영역)
# 왜: if/elif 사다리 = 위에서부터 하나만 걸림. 전부 통과해야 GPT 호출
# 원칙: 저장은 버튼 안, 표시는 버튼 밖 (표시 위치는 한 곳만)
# ──────────────────────────────────────────────
if st.button("GPT 답변 생성"):
    if not os.getenv("OPENAI_API_KEY"):          # 관문 0: API 키 있나
        st.error(".env 파일에 OpenAI API 키를 입력하세요")
        st.stop()                                # 키 없으면 여기서 중단
    if not recipient_email:                      # 관문 1: 이메일 비었나
        st.warning("수신자 이메일을 입력하세요.")
    elif not is_valid_email(recipient_email):    # 관문 2: 형식 맞나
        st.warning("올바른 이메일 주소를 입력하세요. 예: customer@example.com")
    elif not customer_message:                   # 관문 3: 문의 내용 비었나
        st.warning("고객 문의 내용을 입력하세요")
    else:                                        # 전부 통과 → GPT 호출
        with st.spinner("GPT 답변을 작성하는 중입니다..."):
            st.session_state.generated_reply = generate_reply(customer_message)  # 저장만
        st.success("답변 생성이 완료되었습니다.")

# ──────────────────────────────────────────────
# 답변 검토·수정 + 발송 (5~6차시 영역)
# 왜: AI 초안을 바로 발송하지 않고 사람이 확인·수정 후 발송하는 관문 (버튼 밖!)
# 발송되는 것은 GPT 원본이 아니라 사람이 수정한 edited_reply
# ──────────────────────────────────────────────
if "generated_reply" in st.session_state:        # 답변이 생성된 적 있으면 표시
    st.subheader("답변 확인 및 수정")
    edited_reply = st.text_area(
        "발송할 답변",
        value=st.session_state.generated_reply,  # 저장된 답변을 초기값으로
        height=260,
    )

    if st.button("이메일 발송"):
        if not edited_reply:                     # 발송 직전 최종 방어: 본문 비었나
            st.warning("발송할 답변이 비어 있습니다.")
        else:
            with st.spinner("이메일을 발송하는 중입니다..."):
                send_email(recipient_email, subject, edited_reply)  # 수정본 발송
            st.success(f"{recipient_email} 주소로 이메일이 발송되었습니다.")