# Samsung Electronics DS API Assistant 실습 예시 및 해설

안녕하세요, 여러분.

짧은 하루, 8시간이라는 강의 시간 안에 처음부터 끝까지 준비한 내용을 모두 전하려다 보니 시간이 많이 소요된 점이 아쉬움으로 남습니다. 준비한 만큼 충분히 전해 드리지 못한점과 함께, 보여 주신 열의와 정성스러운 질문에 제대로 보답드리지 못한 것 같아 마음에 남습니다.

부족하지만 이 자료가 학습과 복습에 도움이 되기를 바랍니다. 자세한 사항이나 궁금한 점이 있으면 강의 때처럼 편하게 질문해 주세요. 시간 내어 답변 드리겠습니다.

짧은 기간 동안 정말 고생 많으셨구, 남은 하반기도 좋은 성과를 만들어 가시며 늘 건승하시길 바랍니다.🙇🏻

---

# 개요

LLM API 호출, 프롬프트, Function Calling, FAQ 처리, 이미지 분석, LangChain/RAG를 위한 교육용 예제입니다.

## Windows 시작하기

PowerShell에서 프로젝트 폴더로 이동한 뒤 다음을 실행하세요.

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
Copy-Item .env.example .env
notepad .env
```

PowerShell 실행 정책 때문에 가상환경 활성화가 막히면, 현재 창에서만 다음을 한 번 실행한 후 다시 시도하세요.

```powershell
Set-ExecutionPolicy -Scope Process Bypass
```

`.env` 파일에는 OpenAI 키를 아래처럼 입력합니다.

```env
OPENAI_API_KEY=여기에_발급받은_키를_입력
```

`.env`는 Git이 무시하는 개인 설정 파일입니다. 키는 코드에 직접 쓰지 마세요.

## 실행 예시

```powershell
python ".\origin-codes\실습0_LLM_API\llmapi-ver-openai.py"
python ".\origin-codes\실습1_API\func_call-ver-openai.py"
python ".\origin-codes\실습4_image\image_sample.py"
```

RAG 예제는 `origin-codes\번외-랭체인-RAG` 폴더에 있습니다. PDF 기반 예제는 코드에서 지정한 PDF 파일도 같은 폴더 또는 실행 위치에 준비해야 합니다.

## API 키 보안 및 교육용 키 안내

공개 저장소에 API 키를 올리면 자동으로 저장소를 탐색하는 봇에 의해 키가 수집되어 악의적으로 사용될 수 있습니다. 키는 반드시 `.env`에만 보관하고, GitHub·Teams·메일·채팅·스크린샷에 올리지 마세요.

이미 공개된 적이 있는 키는 코드에서 지웠더라도 즉시 폐기하고 새 키를 발급받아야 합니다. 이전 커밋이나 원격 저장소의 기록에도 남아 있을 수 있기 때문입니다.

실습 및 복습에 사용할 OpenAI 키가 필요하면, 안내받은 연락처로 문자 주세요. 교육용으로 공유 가능한 키를 안내해 드리겠습니다.

## Samsung DS API 예제

Samsung DS API를 사용하는 기존 예제와 자격증명 설정은 변경하지 않았습니다. Samsung API 키가 없는 경우에는 OpenAI 예제를 사용하세요.
