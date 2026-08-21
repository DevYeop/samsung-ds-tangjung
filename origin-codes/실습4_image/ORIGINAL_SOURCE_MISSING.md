# 원본 소스 미확보 및 재구성 기록

실제 `image_sample.py` 원본 전체는 확보되지 않았습니다. 현재의
`image_sample.py`는 `origin-md/플젝개요.md`에 남아 있던 축약 예제를
기준으로 실행 가능하게 재구성한 파일이며, 원본과 완전히 동일하다고
간주하지 않습니다.

재구성본은 원래 기록된 LangChain, Base64 이미지 인코딩, 멀티모달
메시지와 스트림 출력 구조를 유지합니다. 기본 실행 설정은 프로젝트
루트 `.env`의 OpenAI API 키를 사용하며, Samsung DS API의 Gemma 3 및
Llama 4 설정은 참고용 주석으로 보존했습니다.
