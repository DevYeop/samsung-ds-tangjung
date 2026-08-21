import requests
import json
import uuid
import os
from pathlib import Path
from pprint import pprint
from dotenv import load_dotenv
# api_base_url = 'http://apigw.samsungds.net:8000/gauss2/1/gauss2/37b/v2/chat/completions' #DS API HUB 내 제공되는 API URL + 활용할 Gauss endpoint
# credential_key = 'YOUR API KEY' # 발급받으신 credential key 입력해주세요. DSA-EDU

api_base_url = "https://api.openai.com/v1/chat/completions"
project_root = Path(__file__).resolve().parents[2]
load_dotenv(project_root / ".env")
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError(
        "OPENAI_API_KEY가 없습니다. 프로젝트 루트의 .env 파일에 "
        "OPENAI_API_KEY=... 형식으로 설정하세요."
    )

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

user_message = "고양이에 대해 설명해줘"
payload = json.dumps({
    # "model":"openai/gpt-oss-120b",
    "model": "gpt-5.6",
    "messages": [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": user_message}
],
    # "temperature": 1,
    # "top_p" : 0.8,
    # "top_k": 40,
    # "max_tokens": 200,
    "stream": False,
})

# headers = {
# 'x-dep-ticket': credential_key, # 발급받은 credential 정보
# 'Send-System-Name': 'DSA-EDU', # 전달받은 Send-System-Name (기존 사용자는 DS LLM API 에서 원래 사용하던 Send-System-Name을 사용해주세요.)
# 'User-Id': 'YOUR_KNOX_ID', # 본인 AD ID 입력
# 'User-Type': 'AD_ID',
# 'Prompt-Msg-Id': str(uuid.uuid4()),
# 'Completion-Msg-Id': str(uuid.uuid4()),
# 'Accept': 'text/event-stream; charset=utf-8',
# 'Content-Type': 'application/json'
# }

try:
    new_response = requests.request("POST", url=api_base_url, headers=headers, data=payload, timeout=None)
except Exception as e:
    print(e)
recv_json = new_response.json()
print("### 응답 Json")
pprint(recv_json)
print("### 결과 메시지")
print(recv_json["choices"][0]["message"]["content"])
