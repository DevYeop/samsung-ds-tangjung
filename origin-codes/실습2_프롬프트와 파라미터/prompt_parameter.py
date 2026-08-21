# 메모 기반 복원본입니다. 원본 prompt_parameter.ipynb의 전체 셀은 확보되지 않았습니다.
#
# ## 실습2\_프롬프트와 파라미터/ - 프롬프트 엔지니어링
# ### prompt_parameter.ipynb - 프롬프트 및 파라미터 실습 노트북
# **목적**: 프롬프트 설계와 파라미터 조절의 영향 비교
# **주요 셀:**
#
# 1. **API 설정 셀**
#    - `api_base_url`, `credential_key` 정의
#
# 2. **시스템 프롬프트 비교**
#
#    ```python
#    # 기본 프롬프트
#    system_message = "You are a helpful assistant."
#
#    # 전문 프롬프트 (반려동물 AI)
#    system_message = """🐾 시스템 프롬프트 (System Prompt) - 반려동물 전문 AI 어시스턴트
#
#    당신은 수의학, 반려동물 영양학, 행동학, 위생, 사육환경 등 반려동물 관련 전문지식을 갖춘 AI 어시스턴트입니다.
#    ```
#
# 3. **사용자 메시지**
#
#    ```python
#    user_message = "고양이에 대해 설명해줘"
#    ```
#
# 4. **헤더 설정 셀**
#    - 8 개 필수 헤더 정의
#
# 5. **API 호출 셀**
#    - 파라미터 포함 요청
#    - 응답 처리
#
# 6. **결과 출력 셀**
#    - JSON 전체 응답
#    - 텍스트 콘텐츠만 출력
#
# **학습 포인트:**
#
# - 시스템 프롬프트 설계 (역할 부여, 출력 형식 지정)
# - 파라미터별 영향 비교 (temperature, top_p, top_k, max_tokens)
# - 응답 형식 제어
#
import json
import uuid
from pprint import pprint
import requests
API_BASE_URL = "http://apigw.samsungds.net:8000/gpt-oss/1/gpt-oss-120b/v1/chat/completions"
CREDENTIAL_KEY = "YOUR_CREDENTIAL_KEY"
USER_ID = "YOUR_KNOX_ID"
MODEL = "openai/gpt-oss-120b"
system_message = "You are a helpful assistant."
# 전문 프롬프트와 비교하려면 위의 system_message 대신 아래 내용을 사용하세요.
# system_message = (
#     "🐾 시스템 프롬프트 (System Prompt) - 반려동물 전문 AI 어시스턴트\n"
#     "당신은 수의학, 반려동물 영양학, 행동학, 위생, 사육환경 등 "
#     "반려동물 관련 전문지식을 갖춘 AI 어시스턴트입니다."
# )
user_message = "고양이에 대해 설명해줘"
# 아래 값을 하나씩 바꾼 뒤 다시 실행하여 답변 차이를 확인하세요.
temperature = 1.0
top_p = 0.8
top_k = 40
max_tokens = 200
def main():
    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": system_message},
            {"role": "user", "content": user_message},
        ],
        "temperature": temperature,
        "top_p": top_p,
        "top_k": top_k,
        "max_tokens": max_tokens,
        "stream": False,
    }
    headers = {
        "x-dep-ticket": CREDENTIAL_KEY,
        "Send-System-Name": "DSA-EDU",
        "User-Id": USER_ID,
        "User-Type": "AD_ID",
        "Prompt-Msg-Id": str(uuid.uuid4()),
        "Completion-Msg-Id": str(uuid.uuid4()),
        "Accept": "text/event-stream; charset=utf-8",
        "Content-Type": "application/json",
    }
    response = requests.request(
        "POST",
        url=API_BASE_URL,
        headers=headers,
        data=json.dumps(payload),
        timeout=None,
    )
    response.raise_for_status()
    result = response.json()
    print("### 응답 Json")
    pprint(result)
    print("### 결과 메시지")
    print(result["choices"][0]["message"]["content"])
if __name__ == "__main__":
    main()
