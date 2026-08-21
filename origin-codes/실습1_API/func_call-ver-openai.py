import requests
import json
import uuid
import os
from pathlib import Path
from pprint import pprint
from dotenv import load_dotenv
import meal_api
# Configuration
# api_base_url = 'http://apigw.samsungds.net:8000/gauss2/1/gauss2/37b/v2/chat/completions'
# credential_key = 'YOUR_CREDENTIAL_KEY'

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


user_message = """아 배고프다. 오늘 MR1 점심 알려줘"""
# Payload construction
payload = json.dumps({
    # "model": "Gauss2-37b-instruct-v2.0",
    "model": "gpt-5.6",
    "messages": [
        {"role": "system", "content": "너는 식당 이름과 시간을 알려주는 AI야. 사용자에게 식당 이름과 시간을 알려줘. 예를 들어, '오늘 MR1 점심 메뉴 알려줘' 이라고 하면 'MR1 점심' 라고 알려줘. **출력 예시 : MR1 점심**"},
        {"role": "user", "content": user_message}
    ],
    # "temperature": 0.5,
    "stream": False,
})
# Headers construction
# headers = {
#     'x-dep-ticket': credential_key,
#     'Send-System-Name': 'DSA-EDU',
#     'User-Id': 'YOUR_KNOX_ID',                            # 본인 AD ID 입력
#     'User-Type': 'AD_ID',
#     'Prompt-Msg-Id': str(uuid.uuid4()),
#     'Completion-Msg-Id': str(uuid.uuid4()),
#     'Accept': 'text/event-stream; charset=utf-8',
#     'Content-Type': 'application/json'
# }
try:
    new_response = requests.request("POST", url=api_base_url, headers=headers, data=payload, timeout=None)
    new_response.raise_for_status()  # Raise an exception for HTTP errors
except requests.exceptions.RequestException as e:
    print(f"Request failed: {e}")
    exit(1)
recv_json = new_response.json()
print("### 응답 Json")
pprint(recv_json)
# Extracting LLM response
try:
    llm_response = recv_json["choices"][0]["message"]["content"]
    print("### 결과 메시지")
    print(llm_response)
except KeyError as e:
    print(f"Failed to extract LLM response: {e}")
    exit(1)
# Mapping configurations
restaurant_codes = [
    {'name': 'MR1', 'code': 'REST000032'},
    {'name': 'DSR', 'code': 'REST000039'},
    {'name': 'SR1', 'code': 'REST000023'}
]
menu_types = [
    {'name': '아침', 'code': 'BREAKFAST'},
    {'name': '점심', 'code': 'LUNCH'},
    {'name': '저녁', 'code': 'DINNER'}
]
# Processing LLM response
for restaurant in restaurant_codes:
    if restaurant['name'] in llm_response:
        restaurant_code = restaurant['code']
        for menu_type in menu_types:
            if menu_type['name'] in llm_response:
                result = meal_api.get_meal(restaurant_code, menu_type['code'])
                if result is not None:
                    print("### 식사 메뉴")
                    try:
                        # Assuming result is a list or other iterable containing dictionaries with 'courseName' and 'subMenuName'
                        for menu_item in result:
                            print(json.dumps({
                                'courseName': menu_item.get('courseName', ''),
                                'subMenuName': menu_item.get('subMenuName', '')
                            }, ensure_ascii=False))
                    except Exception as e:
                        print(f"Failed to process meal result: {e}")
