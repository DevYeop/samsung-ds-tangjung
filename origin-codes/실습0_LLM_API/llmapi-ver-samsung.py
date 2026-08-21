import requests
import json
import uuid
from pprint import pprint
# api_base_url = 'http://apigw.samsungds.net:8000/gauss2/1/gauss2/37b/v2/chat/completions' #DS API HUB 내 제공되는 API URL + 활용할 Gauss endpoint
# credential_key = 'YOUR API KEY' # 발급받으신 credential key 입력해주세요. DSA-EDU

api_base_url = 'http://apigw.samsungds.net:8000/gpt-oss/1/gpt-oss-120b/v1/chat/completions' #DS API HUB 내 제공되는 API URL + 활용할 Gauss endpoint
credential_key = 'YOUR_CREDENTIAL_KEY' # 발급받으신 credential key 입력해주세요. DSA-EDU

user_message = "고양이에 대해 설명해줘"
payload = json.dumps({
    # "model":"Gauss2-37b-instruct-v2.0",
        "model":"openai/gpt-oss-120b",
    "messages": [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": user_message}
],
    "temperature": 1,
    "top_p" : 0.8,
    "top_k": 40,
    "max_tokens": 200,
    "stream": False,
})
headers = {
'x-dep-ticket': credential_key, # 발급받은 credential 정보
'Send-System-Name': 'DSA-EDU', # 전달받은 Send-System-Name (기존 사용자는 DS LLM API 에서 원래 사용하던 Send-System-Name을 사용해주세요.)
'User-Id': 'YOUR_KNOX_ID', # 본인 AD ID 입력
'User-Type': 'AD_ID',
'Prompt-Msg-Id': str(uuid.uuid4()),
'Completion-Msg-Id': str(uuid.uuid4()),
'Accept': 'text/event-stream; charset=utf-8',
'Content-Type': 'application/json'
}
try:
    new_response = requests.request("POST", url=api_base_url, headers=headers, data=payload, timeout=None)
except Exception as e:
    print(e)
recv_json = new_response.json()
print("### 응답 Json")
pprint(recv_json)
print("### 결과 메시지")
print(recv_json["choices"][0]["message"]["content"])
