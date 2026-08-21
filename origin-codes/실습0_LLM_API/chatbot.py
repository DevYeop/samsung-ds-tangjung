import streamlit as st
import requests
import json
import uuid
# 이게 완성본....
# API 설정
# API_BASE_URL = 'http://apigw.samsungds.net:8000/gauss2/1/gauss2/37b/v2/chat/completions'
# CREDENTIAL_KEY = 'YOUR_CREDENTIAL_KEY' # DS API HUB에서 발급받은 credential key 입력
API_BASE_URL = 'http://apigw.samsungds.net:8000/gpt-oss/1/gpt-oss-120b/v1/chat/completions' #DS API HUB 내 제공되는 API URL + 활용할 Gauss endpoint
CREDENTIAL_KEY = 'YOUR_CREDENTIAL_KEY' # 발급받으신 credential key 입력해주세요. DSA-EDU
def call_llm_api(user_message, temperature, top_p, top_k, max_tokens):
    """LLM API 호출 함수"""
    payload = json.dumps({
        # "model": "Gauss2-37b-instruct-v2.0",
                "model":"openai/gpt-oss-120b",
        "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": user_message}
        ],
        "temperature": temperature,
        "top_p": top_p,
        "top_k": top_k,
        "max_tokens": max_tokens,
        "stream": False,
    })
    headers = {
        'x-dep-ticket': CREDENTIAL_KEY,
        'Send-System-Name': 'DSA-EDU',
        'User-Id': 'YOUR_KNOX_ID',  # 본인의 Knox ID 입력
        'User-Type': 'AD_ID',
        'Prompt-Msg-Id': str(uuid.uuid4()),
        'Completion-Msg-Id': str(uuid.uuid4()),
        'Accept': 'text/event-stream; charset=utf-8',
        'Content-Type': 'application/json'
    }
    try:
        response = requests.request(
            "POST",
            url=API_BASE_URL,
            headers=headers,
            data=payload,
            timeout=None
        )
        response.raise_for_status()
        recv_json = response.json()
        return recv_json["choices"][0]["message"]["content"]
    except Exception as e:
        return f"API 호출 오류: {str(e)}"
# Streamlit 앱 설정
st.title("🤖 LLM 챗봇")
st.markdown("DS API HUB을 활용한 LLM 응답 생성 챗봇입니다.")
# 사이드바에서 파라미터 조정
st.sidebar.header("파라미터 설정")
temperature = st.sidebar.slider("Temperature", 0.0, 2.0, 1.0, 0.1)
top_p = st.sidebar.slider("Top P", 0.0, 1.0, 0.8, 0.1)
top_k = st.sidebar.slider("Top K", 1, 100, 40, 1)
max_tokens = st.sidebar.slider("Max Tokens", 50, 1000, 200, 50)
# 사용자 입력
user_message = st.text_area("메시지를 입력하세요:", height=150)
# 전송 버튼
if st.button("응답 생성", type="primary"):
    if not user_message.strip():
        st.warning("메시지를 입력해주세요.")
    else:
        with st.spinner("응답을 생성 중입니다..."):
            response = call_llm_api(user_message, temperature, top_p, top_k, max_tokens)
        if response.startswith("API 호출 오류:"):
            st.error(response)
        else:
            st.subheader("응답 결과")
            st.markdown(response)
            # JSON 전체 응답도 확인하고 싶을 때
            with st.expander("원본 JSON 응답 보기"):
                st.json({
                    "model": "Gauss2-37b-instruct-v2.0",
                    "content": response,
                    "parameters": {
                        "temperature": temperature,
                        "top_p": top_p,
                        "top_k": top_k,
                        "max_tokens": max_tokens
                    }
                })
# 하단에 실행 방법 안내
with st.expander("ℹ️ 실행 방법"):
    st.markdown("""
    ### 실행 순서

    1. **의존성 설치**:
    ```bash
    pip install streamlit requests
    ```

    2. **코드 수정**:
    - `CREDENTIAL_KEY` 변수에 DS API HUB에서 발급받은 credential key 입력
    - `YOUR_KNOX_ID`를 본인의 Knox ID로 변경

    3. **실행**:
    ```bash
    streamlit run chatbot.py --server.port 8080
    ```

    4. **브라우저에서 확인**:
    - URL: http://localhost:8080
    """)
# 앱 실행 (port 8080)
if __name__ == "__main__":
    import subprocess
    import sys
    # streamlit run을 재실행하여 port 8080 사용
    if sys.argv[0].endswith('streamlit'):
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "chatbot.py",
            "--server.port", "8080",
            "--server.headless", "true"
        ])
