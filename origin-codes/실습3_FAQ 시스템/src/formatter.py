import json
import pandas as pd
from typing import List, Dict, Any
import requests
import uuid
import os
from dotenv import load_dotenv
load_dotenv()
class QAFormatter:
    def __init__(self):
        self.api_base_url = os.getenv('API_BASE_URL')
        self.credential_key = os.getenv('CREDENTIAL_KEY')
        self.send_system_name = os.getenv('SEND_SYSTEM_NAME')
        self.user_id = os.getenv('USER_ID')
    def _get_llm_response(self, prompt: str) -> str:
        """
        LLM API를 호출하여 응답을 받습니다.

        Args:
            prompt: 입력 프롬프트

        Returns:
            LLM 응답 내용
        """
        payload = json.dumps({
            "model": "Gauss2-37b-instruct-v2.0",
            "messages": [
                {"role": "system", "content": "당신은 Q&A 구조화 전문가입니다. 주어진 Q&A를 표준화된 형식으로 변환하고 적절한 카테고리 태그를 추가해주세요. 사용자에게 도움이 되는 실용적인 팁을 제공해주세요."},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.7,
            "top_k": 40,
            "max_tokens": 1000,
            "stream": False,
        })
        headers = {
            'x-dep-ticket': self.credential_key,
            'Send-System-Name': self.send_system_name,
            'User-Id': self.user_id,
            'User-Type': 'AD_ID',
            'Prompt-Msg-Id': str(uuid.uuid4()),
            'Completion-Msg-Id': str(uuid.uuid4()),
            'Accept': 'application/json',
            'Content-Type': 'application/json'
        }
        try:
            response = requests.post(self.api_base_url, headers=headers, data=payload, timeout=None)
            response.raise_for_status()
            return response.json()["choices"][0]["message"]["content"]
        except requests.RequestException as e:
            print(f"LLM API 호출 실패: {e}")
            return None
    def standardize_qa(self, question: str, answer: str) -> Dict[str, Any]:
        """
        LLM을 사용하여 Q&A를 표준화된 형식으로 변환합니다.

        Args:
            question: 질문
            answer: 답변

        Returns:
            표준화된 Q&A 딕셔너리
        """
        prompt = f"""
        다음 Q&A를 표준화된 형식으로 변환해주세요:
        질문: {question}
        답변: {answer}
        다음 형식으로 변환해주세요:
        1. 질문을 명확하고 간단하게 재구성
        2. 답변을 단계별로 구조화
        3. 사용자에게 도움이 될 수 있는 팁을 최소 1개 이상 추가
        4. 필요한 경우 추가 설명이나 팁 포함
        5. 카테고리 태그 추가
        팁은 다음과 같은 내용을 포함해주세요:
        - 주의사항이나 예방 조치
        - 더 효율적인 사용 방법
        - 문제 해결을 위한 대체 방법
        - 사용자 경험을 향상시키는 방법
        - 자주 발생하는 실수나 오해에 대한 설명
        JSON 형식으로 출력해주세요:
        {{
            "question": {{
                "main": "주요 질문",
                "details": ["상세 질문 1", "상세 질문 2"],
                "tags": ["태그1", "태그2"]
            }},
            "answer": {{
                "steps": ["단계 1", "단계 2"],
                "tips": [
                    "팁 1: 주의사항이나 예방 조치",
                    "팁 2: 더 효율적인 사용 방법",
                    "팁 3: 문제 해결을 위한 대체 방법"
                ],
                "additional_info": "추가 정보"
            }}
        }}
        태그는 다음 카테고리 중에서 선택해주세요:
        - #기기설정: 기기의 기본 설정 관련
        - #기본기능: 전화, 메시지, 카메라 등 기본 기능
        - #앱사용법: 앱 설치, 삭제, 사용 방법
        - #문제해결: 오류, 버그, 문제 해결
        - #보안: 보안, 개인정보 관련
        - #연결: 와이파이, 블루투스 등 연결 관련
        - #백업: 데이터 백업 및 복원
        - #최적화: 성능, 배터리 최적화
        - #액세서리: 기기 액세서리 사용법
        - #업데이트: 소프트웨어 업데이트 관련
        """
        llm_response = self._get_llm_response(prompt)
        if llm_response is None:
            return {
                "question": {
                    "main": question,
                    "details": [],
                    "tags": ["#기본기능"]
                },
                "answer": {
                    "steps": [answer],
                    "tips": [],
                    "additional_info": ""
                }
            }
        try:
            standardized_qa = json.loads(llm_response)
            return standardized_qa
        except json.JSONDecodeError:
            return {
                "question": {
                    "main": question,
                    "details": [],
                    "tags": ["#기본기능"]
                },
                "answer": {
                    "steps": [answer],
                    "tips": [],
                    "additional_info": ""
                }
            }
    @staticmethod
    def format_qa(
        question: str,
        answer: str,
        original_question: str,
        original_answer: str,
        question_language: str,
        answer_language: str
    ) -> Dict[str, Any]:
        """
        Q&A 쌍을 표준 형식으로 변환합니다.

        Args:
            question: 번역된 질문
            answer: 번역된 답변
            original_question: 원본 질문
            original_answer: 원본 답변
            question_language: 질문의 원본 언어
            answer_language: 답변의 원본 언어

        Returns:
            표준화된 Q&A 딕셔너리
        """
        formatter = QAFormatter()
        standardized = formatter.standardize_qa(question, answer)
        return {
            "question": {
                "text": question,
                "original_text": original_question,
                "language": question_language,
                "structured": standardized["question"],
            },
            "answer": {
                "text": answer,
                "original_text": original_answer,
                "language": answer_language,
                "structured": standardized["answer"]
            }
        }
    @staticmethod
    def format_batch(qa_list: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Q&A 리스트를 표준 형식으로 변환합니다.

        Args:
            qa_list: Q&A 리스트

        Returns:
            표준화된 Q&A 리스트
        """
        return [QAFormatter.format_qa(**qa) for qa in qa_list]
    @staticmethod
    def to_json(qa_list: List[Dict[str, Any]], output_path: str) -> None:
        """
        Q&A 리스트를 JSON 파일로 저장합니다.

        Args:
            qa_list: Q&A 리스트
            output_path: 출력 파일 경로
        """
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(qa_list, f, ensure_ascii=False, indent=2)
    @staticmethod
    def to_csv(qa_list: List[Dict[str, Any]], output_path: str) -> None:
        """
        Q&A 리스트를 CSV 파일로 저장합니다.

        Args:
            qa_list: Q&A 리스트
            output_path: 출력 파일 경로
        """
        # 데이터프레임으로 변환
        df = pd.DataFrame([
            {
                "question": qa["question"]["text"],
                "answer": qa["answer"]["text"],
                "original_question": qa["question"]["original_text"],
                "original_answer": qa["answer"]["original_text"],
                "question_language": qa["question"]["language"],
                "answer_language": qa["answer"]["language"]
            }
            for qa in qa_list
        ])
        # CSV 파일로 저장
        df.to_csv(output_path, index=False, encoding='utf-8')
