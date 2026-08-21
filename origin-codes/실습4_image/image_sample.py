# pip install langchain langchain-openai python-dotenv

import base64
import os
import uuid
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI


SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parents[1]
ENV_FILE = PROJECT_ROOT / ".env"
IMAGE_FILE = SCRIPT_DIR / "image.jpg"

OPENAI_BASE_URL = "https://api.openai.com/v1"
OPENAI_MODEL = "gpt-5.6"
IMAGE_PROMPT = "이미지를 상세히 한글로 설명해주세요."


load_dotenv(ENV_FILE)


# Samsung DS API 설정 예시입니다. OpenAI API로 실행할 때는 사용하지 않습니다.
#
# credential_key = os.getenv("CREDENTIAL_KEY")
# send_system_name = os.getenv("SEND_SYSTEM_NAME")
# user_id = os.getenv("USER_ID")
#
# # Gemma 3 사용 시
# samsung_base_url = (
#     "http://apigw.samsungds.net:8000/"
#     "gemma3/1/gemma/aiserving/gemma3/v1"
# )
# samsung_model_name = "google/gemma-3-27b-it"
#
# # Llama 4 사용 시
# samsung_base_url = (
#     "http://apigw.samsungds.net:8000/"
#     "llama4/1/llama/aiserving/llama-4/scout/v1"
# )
# samsung_model_name = "meta-llama/llama-4-scout-17b-16e-instruct"
#
# samsung_llm = ChatOpenAI(
#     base_url=samsung_base_url,
#     openai_proxy=samsung_base_url,
#     model=samsung_model_name,
#     default_headers={
#         "Content-Type": "application/json",
#         "x-dep-ticket": credential_key,
#         "Send-System-Name": send_system_name,
#         "User-Id": user_id,
#         "User-Type": "AD_ID",
#         "Prompt-Msg-Id": str(uuid.uuid4()),
#         "Completion-Msg-Id": str(uuid.uuid4()),
#     },
# )


def get_image_base64(file_path):
    """이미지를 Base64 문자열로 인코딩합니다."""
    with open(file_path, "rb") as reader:
        image_bytes = reader.read()
    base64_bytes = base64.b64encode(image_bytes)
    return base64_bytes.decode("utf-8")


def build_human_message(image_base64):
    """이미지 설명 프롬프트와 Base64 이미지를 멀티모달 메시지로 만듭니다."""
    return HumanMessage(
        content=[
            {"type": "text", "text": IMAGE_PROMPT},
            {
                "type": "image_url",
                "image_url": {
                    "url": f"data:image/jpeg;base64,{image_base64}"
                },
            },
        ]
    )


def create_llm():
    """환경변수의 OpenAI 설정으로 이미지 분석용 LLM을 생성합니다."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "OPENAI_API_KEY가 없습니다. 프로젝트 루트 .env 파일에 "
            "OPENAI_API_KEY=... 형식으로 설정하세요."
        )

    return ChatOpenAI(
        api_key=api_key,
        base_url=os.getenv("OPENAI_BASE_URL", OPENAI_BASE_URL),
        model=os.getenv("OPENAI_MODEL", OPENAI_MODEL),
    )


def analyze_image(file_path=IMAGE_FILE, llm=None):
    """이미지를 모델에 전달하고 분석 결과를 스트림으로 출력합니다."""
    image_path = Path(file_path)
    if not image_path.is_file():
        raise FileNotFoundError(
            f"분석할 이미지가 없습니다: {image_path}\n"
            "image_sample.py와 같은 폴더에 image.jpg를 넣어주세요."
        )

    image_base64 = get_image_base64(image_path)
    human_message = build_human_message(image_base64)
    image_llm = llm or create_llm()

    for chunk in image_llm.stream([human_message]):
        print(chunk.content, end="", flush=True)
    print()


def main():
    try:
        analyze_image()
    except (FileNotFoundError, RuntimeError) as exc:
        raise SystemExit(str(exc)) from exc


if __name__ == "__main__":
    main()
