# AI 이메일 비서 (emailbot)

고객 문의를 입력하면 GPT가 이메일 답변 초안을 생성하고, **사람이 검토·수정한 뒤** Gmail SMTP로 발송하는 앱입니다. AI 초안을 바로 보내지 않고 사람이 최종 확인하는 **Human-in-the-loop** 구조가 핵심입니다.

> KDT 두드림 2차 프로젝트

## 동작 흐름

```
고객 문의 입력 → GPT 답변 초안 생성 → 사람 검토·수정 → Gmail SMTP 발송
```

## 기술 스택

`requirements.txt` 기준:

- streamlit 1.58.0
- openai 2.44.0
- python-dotenv 1.2.2

## 파일 구성

| 파일 | 설명 |
| --- | --- |
| `main.py` | 통합 완결본 (검증 → GPT 초안 → 검토·수정 → 발송) |
| `test.py` | SMTP 학습·미리보기용 |
| `requirements.txt` | 의존성 목록 |

## 실행 방법

```bash
# 가상환경 생성·활성화
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

# 의존성 설치
pip install -r requirements.txt

# 실행 (기본 포트 8501)
streamlit run main.py
```

## 환경변수 (`.env`)

프로젝트 루트에 `.env` 파일을 만들고 아래 값을 설정합니다.

```
OPENAI_API_KEY
GMAIL_ADDRESS
GMAIL_APP_PASSWORD
```

- ⚠️ `GMAIL_APP_PASSWORD`는 Gmail **앱 비밀번호**입니다(2단계 인증 필요). 일반 계정 비밀번호가 아닙니다.

## 주의

- 실제 메일이 발송되는 앱입니다. 테스트는 반드시 **본인 주소**로 하세요.
