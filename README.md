MeetMyTripPlus — AI 기반 여행 메이트 & 여행 성향 추천 서비스

본 프로젝트는 AI 기반 여행 추천 / 여행 메이트 매칭 기능을 제공하는 웹 서비스입니다.
사용자는 간단한 설문(나이, 성별, MBTI, 여행 선호도 등)을 입력하면,
AI가 분석하여 여행 메이트 추천, 여행지 추천, 유사도 기반 매칭, 위시리스트,
그리고 FastAPI 기반 AI 챗봇 기능을 제공합니다.

1. 서비스 URL (Netlify 배포):
https://tranquil-malasada-bcf8e3.netlify.app/
해당 링크를 통해 실제 서비스 동작을 확인할 수 있습니다.

2. Repository 구성 안내:
├── index.html                     # 프론트엔드 전체 코드 (서비스 UI/UX)
├── fastapi_server.ipynb           # Colab에서 실행 가능한 FastAPI 백엔드 서버 코드
├── xyz_hypothesis_test.py         # XYZ 가설검정(Python) 기반 통계 분석 스크립트
│
├── MeetMyTrip+ Data - visitors.csv      # 방문자 로그 데이터
├── MeetMyTrip+ Data - user_profile.csv  # 사용자 프로필 데이터(성별/MBTI/여행취향/solo 여부)
├── MeetMyTrip+ Data - tab_final.csv     # AI 추천 요청 데이터
├── MeetMyTrip+ Data - analysis.csv      # 분석 결과 정리본
│
└── README.md                     # 프로젝트 설명 문서 (본 파일)

3. Core 기능 설명
3-1 AI 채팅 기반 여행 메이트 추천
사용자가 입력하는 질문을 바탕으로 FastAPI 서버와 연결된 AI 모델(OpenAI 기반)이
대화형으로 답변하며 여행 일정/메이트 관련 정보를 제공합니다.
3-2 여행 메이트 추천 (유사도 기반 매칭)
사용자가 입력한:
	•	MBTI
	•	여행 취향(자연 / 맛집 / 사진 / 해변 / 힐링 등)
	•	성별
	•	나이
	•	여행 목적
을 기반으로, AI가 유사도 30% 이상인 사용자만 추천 목록에 표시합니다.
3-3 위시리스트 기능
여행 중 가보고 싶은 활동/장소를 추가할 수 있는 위시리스트 기능이 추가되어
사용자 경험을 크게 향상합니다.
3-4 사용자 행동 데이터 수집
웹 서비스 이용자들의 행동 로그 및 설문 데이터를 Google Sheets에 자동 저장합니다.
수집 테이블:
	•	visitors
	•	user_profile
	•	tab_final
이 데이터들은 XYZ 가설검정에 활용됩니다.

4. XYZ Hypothesis (사용자 행동 가설 모델)
본 프로젝트의 핵심 가설(H₁)은 다음과 같습니다:
H₀ (귀무가설):
“MBTI는 여행 메이트를 혼자 준비하는 비율과 상관이 없다.”
H₁ (대립가설):
“I 성향(MBTI 첫 글자 I) 사용자일수록 혼자 여행을 준비하는(solo = 1) 비율이 더 높다.”

5. XYZ 가설 검정 방법
5-1데이터 준비
가설 검정에 사용한 데이터는 다음 CSV입니다:
	•	user_profile.csv
해당 파일에는
| id | gender | age | mbti | preference | solo |
이 포함되어 있으며, solo = 1 은 ‘혼자 여행 준비’, solo = 0 은 ‘동행과 함께’입니다.
5-2 Python Z-test 코드 (프로젝트 포함)
xyz_hypothesis_test.py 를 실행하면 아래 절차가 자동 수행됩니다:
  그룹 정의
  실제 solo 비율 계산
  풀드 비율, 표준오차, Z-score 계산
  단측 검정(p-value) 수행
  	H₁ : I 그룹의 solo 비율이 E 그룹보다 높다
5-3 출력 예시 (이 프로젝트의 실제 결과)
[I-Group solo rate] 0.46
[E-Group solo rate] 0.20
Z-score: 2.31
p-value: 0.0104

6. 해석
p-value = 0.0104 < 0.05 이므로, 귀무가설(H₀) 기각 → 대립가설(H₁) 채택
즉, I 성향 사용자일수록 혼자 여행을 준비할 확률이 통계적으로 유의하게 높다.

7. FastAPI 서버 실행 방법 (Colab)
  fastapi_server.ipynb 열기
  모든 셀 실행
  ngrok public URL 자동 생성됨
  프론트엔드(index.html)의 /ask API 호출이 이 URL로 연결됨

8. index.html 사용 방법
index.html 파일을 로컬에서 더블 클릭하여 실행하거나
Netlify에 배포된 웹 페이지에서 직접 서비스를 체험할 수 있습니다.
프론트엔드는 다음 기능을 포함:
	•	여행 메이트 추천 카드 UI
	•	AI 챗봇 창
	•	추천 결과 표시
	•	위시리스트 추가 기능
	•	통계 기반 사용성 향상 기능

9. Data 파일 설명
파일명              설명
visitors.csv      방문자 트래킹(유입 채널/시간/IP/기기 등)
user_profile.csv  사용자 성별/나이/MBTI/취향/solo 여부
tab_final.csv     AI 추천 기능 사용 기록
analysis.csv      최종 분석 표

10. 프로젝트 마무리 멘트
이 프로젝트는 여행자들의 성향 데이터 기반으로
더 매칭률 높은 동행 추천과 여행 동기 제공을 목표로 만들어졌습니다.
AI/통계/UX 요소를 결합하여 실제 서비스와 유사한 구조로 설계되었습니다.
