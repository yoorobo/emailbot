# ✉️ AI 이메일 비서

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.58-FF4B4B?logo=streamlit&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-gpt--4.1--mini-412991?logo=openai&logoColor=white)
![License](https://img.shields.io/badge/status-KDT%20project-blue)

고객 문의를 입력하면 GPT가 이메일 답변 초안을 생성하고, **사람이 검토·수정·승인한 뒤** Gmail로 발송하는 앱입니다. AI가 초안까지, 발송 결정은 사람이 — **Human-in-the-loop**가 이 프로젝트의 설계 철학입니다.

```
고객 문의 → GPT 초안 생성 → 사람 검토·수정 → [발송 승인] → Gmail SMTP 발송
```

## Why Human-in-the-loop?

AI가 만든 답변을 검증 없이 자동 발송하면 부정확한 안내가 고객에게 그대로 나갑니다.
이 앱은 발송 직전에 사람의 승인 관문을 둡니다:

- 생성된 초안은 화면에 유지되고(`session_state`), 사람이 자유롭게 수정
- 실제로 발송되는 것은 GPT 원본이 아니라 **사람이 수정한 최종본**
- 입력 단계에도 4중 이메일 형식 검증으로 오발송을 차단

## Architecture

```mermaid
flowchart LR
    A[사용자 입력<br>문의·수신자·제목] --> B{검증 사다리<br>키·주소·형식·내용}
    B -->|통과| C[OpenAI API<br>gpt-4.1-mini]
    C --> D[session_state<br>초안 보관]
    D --> E[사람 검토·수정]
    E -->|발송 승인| F[Gmail SMTP<br>SSL:465]
    B -->|실패| W[경고 표시]
```

## Quickstart

```bash
git clone https://github.com/yoorobo/emailbot.git
cd emailbot

python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux

pip install -r requirements.txt
streamlit run main.py            # → http://localhost:8501
```

## Configuration

프로젝트 루트에 `.env` 파일을 만들고 아래 값을 설정합니다. `.env`는 절대 커밋하지 않습니다.

| 변수 | 설명 |
| --- | --- |
| `OPENAI_API_KEY` | OpenAI API 키 |
| `GMAIL_ADDRESS` | 발신 Gmail 주소 |
| `GMAIL_APP_PASSWORD` | Gmail **앱 비밀번호** 16자리 (2단계 인증 필요 · 일반 비밀번호 아님) |

## Project structure

| 파일 | 역할 |
| --- | --- |
| `main.py` | 통합 완결본 — 검증 → GPT 초안 → 검토·수정 → 발송 |
| `test.py` | SMTP 발송 함수 학습·미리보기용 |
| `requirements.txt` | 의존성 (streamlit 1.58.0 · openai 2.44.0 · python-dotenv 1.2.2) |

## Roadmap

- [ ] 발송 이력 저장 (누가 언제 어떤 답변을 승인했는지 — 감사 로그)
- [ ] 시스템 프롬프트 편집 UI (하네스 커스터마이징)
- [ ] 첨부파일 지원

## ⚠️ Notes

- **실제 메일이 발송되는 앱입니다.** 테스트는 반드시 본인 주소로 하세요.
- 공용 PC에서 발급한 앱 비밀번호는 사용 후 [폐기](https://myaccount.google.com/apppasswords)를 권장합니다.

---

*KDT 두드림 과정 2차 프로젝트 · 생성형 AI × RPA 자동화*
