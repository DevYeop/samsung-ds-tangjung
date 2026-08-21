import json
import pandas as pd
from typing import List, Dict, Union, Any
from language_detector import LanguageDetector
from translator import Translator
from formatter import QAFormatter
from pathlib import Path
class QAProcessor:
    def __init__(self, target_language: str = "ko"):
        self.language_detector = LanguageDetector()
        self.translator = Translator()
        self.formatter = QAFormatter()
        self.target_language = target_language
    def process_text_file(self, input_path: str, output_path: str) -> None:
        """
        텍스트 파일에서 Q&A를 읽어 처리합니다.

        Args:
            input_path (str): 입력 파일 경로
            output_path (str): 출력 파일 경로
        """
        with open(input_path, 'r', encoding='utf-8') as f:
            content = f.read()
        # 간단한 Q&A 분리 (실제로는 더 복잡한 파싱 로직이 필요할 수 있음)
        qa_pairs = self._parse_text_to_qa(content)
        processed_qa = self._process_qa_list(qa_pairs)
        # JSON 형식으로 저장
        self.formatter.to_json(processed_qa, output_path)
    def process_json_file(self, input_path: str, output_path: str) -> None:
        """
        JSON 파일에서 Q&A를 읽어 처리합니다.

        Args:
            input_path (str): 입력 파일 경로
            output_path (str): 출력 파일 경로
        """
        with open(input_path, 'r', encoding='utf-8') as f:
            qa_list = json.load(f)
        processed_qa = self._process_qa_list(qa_list)
        self.formatter.to_json(processed_qa, output_path)
    def process_csv_file(self, input_path: str, output_path: str, target_language: str = "ko") -> None:
        """
        CSV 파일에서 Q&A 데이터를 읽어 처리합니다.

        Args:
            input_path: 입력 CSV 파일 경로
            output_path: 출력 JSON 파일 경로
            target_language: 번역할 대상 언어 (기본값: 한국어)
        """
        # CSV 파일 읽기
        df = pd.read_csv(input_path)
        # 첫 번째 Q&A만 처리
        qa_list = []
        row = df.iloc[3]  # 첫 번째 행만 가져오기
        qa_list.append({
            "question": row["question"],
            "answer": row["answer"]
        })
        # 1. 언어 감지
        question_lang = self.language_detector.detect_language(row["question"])
        answer_lang = self.language_detector.detect_language(row["answer"])
        print(f"\n1. 언어 감지 결과:")
        print(f"질문: {question_lang}")
        print(f"답변: {answer_lang}")
        # 2. 번역
        translated_question = self.translator.translate(row["question"], target_language)
        translated_answer = self.translator.translate(row["answer"], target_language)
        print(f"\n2. 번역 결과:")
        print(f"원본 질문: {row['question']}")
        print(f"번역된 질문: {translated_question}")
        print(f"원본 답변: {row['answer']}")
        print(f"번역된 답변: {translated_answer}")
        # 3. 구조화
        formatted_qa = self.formatter.format_qa(
            question=translated_question,
            answer=translated_answer,
            original_question=row["question"],
            original_answer=row["answer"],
            question_language=question_lang,
            answer_language=answer_lang
        )
        print(f"\n3. 구조화된 결과:")
        print(json.dumps(formatted_qa, ensure_ascii=False, indent=2))
        print("\n" + "="*50)
        # Q&A 처리
        processed_qa_list = self._process_qa_list(qa_list, target_language)
        # JSON 파일로 저장
        self.formatter.to_json(processed_qa_list, output_path)
    def _parse_text_to_qa(self, text: str) -> List[Dict[str, str]]:
        """
        텍스트를 Q&A 쌍으로 파싱합니다.

        Args:
            text (str): 파싱할 텍스트

        Returns:
            List[Dict[str, str]]: Q&A 쌍 리스트
        """
        # 실제 구현에서는 더 정교한 파싱 로직이 필요할 수 있음
        qa_pairs = []
        lines = text.split('\n')
        for i in range(0, len(lines)-1, 2):
            if i+1 < len(lines):
                qa_pairs.append({
                    'question': lines[i].strip(),
                    'answer': lines[i+1].strip()
                })
        return qa_pairs
    def _process_qa_list(self, qa_list: List[Dict[str, str]], target_language: str) -> List[Dict[str, Any]]:
        """
        Q&A 리스트를 처리합니다.

        Args:
            qa_list: Q&A 리스트
            target_language: 번역할 대상 언어

        Returns:
            처리된 Q&A 리스트
        """
        processed_qa_list = []
        for qa in qa_list:
            # 언어 감지
            question_lang = self.language_detector.detect_language(qa["question"])
            answer_lang = self.language_detector.detect_language(qa["answer"])
            # 번역
            translated_question = self.translator.translate(qa["question"], target_language)
            translated_answer = self.translator.translate(qa["answer"], target_language)
            # 포맷팅
            processed_qa = self.formatter.format_qa(
                question=translated_question,
                answer=translated_answer,
                original_question=qa["question"],
                original_answer=qa["answer"],
                question_language=question_lang,
                answer_language=answer_lang
            )
            processed_qa_list.append(processed_qa)
        return processed_qa_list
def main():
    # CSV 파일 처리
    processor = QAProcessor(target_language="ko")
    
    faq_dir = Path(__file__).resolve().parent.parent / "galaxy_faq"

    # 각 언어별 CSV 파일 처리
    csv_files = [
        (faq_dir / "galaxy_s25_faq_kor.csv", "ko"),
        (faq_dir / "galaxy_s25_faq_en.csv", "en"),
        (faq_dir / "galaxy_s25_faq_ja.csv", "ja"),
        (faq_dir / "galaxy_s25_faq_vi.csv", "vi"),
    ]
    
    # csv_files = [
    #     ("../galaxy_faq/galaxy_s25_faq_kor.csv", "ko"),
    #     ("../galaxy_faq/galaxy_s25_faq_en.csv", "en"),
    #     ("../galaxy_faq/galaxy_s25_faq_ja.csv", "ja"),
    #     ("../galaxy_faq/galaxy_s25_faq_vi.csv", "vi")
    # ]
    
    
    for input_file, source_lang in csv_files:
        output_file = f"result_{source_lang}.json"
        print(f"\n처리 중: {input_file}")
        processor.process_csv_file(
            input_path=input_file,
            output_path=output_file,
            target_language="ko"  # 모든 파일을 한국어로 번역
        )
        print(f"처리 완료: {output_file}")
if __name__ == "__main__":
    main()
