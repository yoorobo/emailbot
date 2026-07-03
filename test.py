import os
import smtplib
from email.message import EmailMessage

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

#이메일 한 통을 만드는 함수
#create_email_message function(보내는 사람 이메일, 받는 사람 이메일, 제목, 내용)

def create_email_message(sender, recipient, subject, body):
    message = EmailMessage()
    message['From'] = sender
    message['To'] = recipient
    message['Subject'] = subject
    message.set_content(body)
    return message

#실제로 Gmail을 통해 이메일을 보내는 함수
#1. 함수정의,send_email function( 받는 사람 이메일, 제목, 내용)
def send_email(recipient, subject, body):
    sender = os.getenv("GMAIL_ADDRESS")
    app_password = os.getenv("GMAIL_APP_PASSWORD")

    if not sender or not app_password:
        raise ValueError(".env 파일에 GMAIL_ADDRESS 와 GMAIL_APP_PASSWORD 를 입력하세요. ")

    #2. 이메일 메시지 생성
    message = create_email_message(sender, recipient, subject, body)

    #3. Gmail SMTP 서버에 연결하여 이메일 전송
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(sender, app_password)
        smtp.send_message(message)


st.set_page_config(page_title="AI 이메일 비서", page_icon="✉️")  # 브라우저 탭 제목·아이콘

st.title("AI 이메일 비서")
st.write("이번 차시에서는 Gmail STMP 발송 함수를 학습합니다. ")

recipient_email = st.text_input("수신자 이메일")  # 한 줄 입력
subject = st.text_input("이메일 제목", value="고객 문의 답변 드립니다.") 
body = st.text_area("이메일 본문", height=220)  # 여러 줄 입력

if st.button("이메일 메시지 미리보기"):
    if not recipient_email:
        st.warning("수신자 이메일을 입력하세요.")
    elif not body:
        st.warning("이메일 본문을 입력하세요.")
    else:
        sender = os.getenv("GMAIL_ADDRESS", "sender@example.com")
        preview_message = create_email_message(sender, recipient_email, subject, body)
        st.subheader("이메일 메시지 구조")
        st.code(str(preview_message))
