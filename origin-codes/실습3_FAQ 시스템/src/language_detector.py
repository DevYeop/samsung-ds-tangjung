import requests
import json
import uuid
import os
from dotenv import load_dotenv
load_dotenv()
class LanguageDetector:
    def __init__(self):
        self.api_base_url = os.getenv('API_BASE_URL')
        self.credential_key = os.getenv('CREDENTIAL_KEY')
        self.send_system_name = os.getenv('SEND_SYSTEM_NAME')
        self.user_id = os.getenv('USER_ID')
    def detect_language(self, text: str) -> str:
        """
        주어진 텍스트의 언어를 감지합니다.

        Args:
            text (str): 감지할 텍스트

        Returns:
            str: 감지된 언어 코드 (ISO 639-1)
        """
        prompt = f"""
        다음 텍스트의 언어를 ISO 639-1 코드로 감지해주세요.
        응답은 언어 코드만 반환해주세요 (예: ko, en, ja, zh).
        텍스트: {text}
        """
        payload = json.dumps({
            "model":"Gauss2-37b-instruct-v2.0",
            "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ],
            "temperature": 1,
            "top_k": 40,
            "max_tokens": 200,
            "stream": False
        })
        headers = {
            'x-dep-ticket': self.credential_key,
            'Send-System-Name': self.send_system_name,
            'User-Id': self.user_id,
            'User-Type': 'AD_ID', # 유저 AD ID
            'Prompt-Msg-Id': str(uuid.uuid4()),
            'Completion-Msg-Id': str(uuid.uuid4()),
            'Accept': 'text/event-stream; charset=utf-8',
            'Content-Type': 'application/json'
            }
        response = requests.request("POST", self.api_base_url, headers=headers, data=payload, timeout=None)
        try:
            response.raise_for_status()  # HTTP 에러 발생 시 예외 발생
            recv_json = response.json()
            print("Response JSON:")
            print(recv_json)
            if recv_json.get('choices'):
                return recv_json['choices'][0]['message']['content'].strip().lower()
            else:
                print("No choices in response")
                return None
        except requests.RequestException as e:
            print(f"Request failed: {e}")
            return None
if __name__ == "__main__":
    detector = LanguageDetector()
    text = "Hello, how are you?"
    detected_language = detector.detect_language(text)
    print(f"Detected language: {detected_language}")
