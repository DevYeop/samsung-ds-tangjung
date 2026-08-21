import os
import requests
import json
from dotenv import load_dotenv
load_dotenv()
class Translator:
    def __init__(self):
        self.api_base_url = os.getenv('API_BASE_URL')  # API 기본 URL
        self.credential_key = os.getenv('CREDENTIAL_KEY')  # Credential Key
        self.send_system_name = os.getenv('SEND_SYSTEM_NAME')  # Send System Name
        self.user_id = os.getenv('USER_ID')  # User ID
    def translate(self, text: str, target_language: str) -> str:
        """
        주어진 텍스트를 대상 언어로 번역합니다.

        Args:
            text (str): 번역할 텍스트
            target_language (str): 대상 언어 코드 (ISO 639-1)

        Returns:
            str: 번역된 텍스트
        """
        prompt = f"""
        다음 텍스트를 {target_language} 언어로 번역해주세요.
        텍스트: {text}
        번역된 텍스트만 반환해주세요.
        """
        payload = json.dumps({
            "model": "Gauss2-37b-instruct-v2.0",
            "messages": [
                {"role": "system", "content": "You are a professional translator."},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.3,
            "top_k": 40,
            "max_tokens": 200,
            "stream": False,
        })
        headers = {
            'x-dep-ticket': self.credential_key,
            'Send-System-Name': self.send_system_name,
            'User-Id': self.user_id,
            'User-Type': 'AD_ID',
            'Prompt-Msg-Id': str(os.urandom(16).hex()),
            'Completion-Msg-Id': str(os.urandom(16).hex()),
            'Accept': 'application/json',
            'Content-Type': 'application/json'
        }
        try:
            response = requests.request("POST", url=self.api_base_url, headers=headers, data=payload, timeout=None)
            response.raise_for_status()  # HTTP 에러 발생 시 예외 발생
        except requests.RequestException as e:
            print(f"Request failed: {e}")
            return None
        recv_json = response.json()
        return recv_json["choices"][0]["message"]["content"].strip()
# Example usage
if __name__ == "__main__":
    translator = Translator()
    text = "Hello, world!"
    target_language = "ko"
    translated_text = translator.translate(text, target_language)
    print(f"Translated text: {translated_text}")
