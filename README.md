<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/callijee22-ship-it/callijee22-ship-it/main/assets/logo-white.svg">
  <img src="https://raw.githubusercontent.com/callijee22-ship-it/callijee22-ship-it/main/assets/logo-black.svg" alt="류지예 로고" width="220">
</picture>

# SK네트웍스 Family 엔코아AI캠퍼스
## AI 레디 데이터 엔지니어링 캠프 2기 프로젝트 기록

캠프 프로젝트를 **우심운까 → 메달리온 → 티켓가드 → 4차(HDFS 로그 이상 탐지)** 순서로 정리하고, 메인 프로젝트는 별도로 관리합니다. 프로젝트 파일은 각각의 브랜치에 있습니다.
류지예가 담당하거나 제작에 참여한 화면·디자인·문서와 프로젝트별 개발 기록을 함께 보관합니다.

## 프로젝트 한눈에 보기

| 프로젝트 | 내용 | 맡은 일 |
|---|---|---|
| [우심운까](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/tree/01_%EC%9A%B0%EC%8B%AC%EC%9A%B4%EA%B9%8C) | 생활체육 웹 서비스 | 지도·지역 랭킹 화면, 캐릭터·운동방 이미지 |
| [메달리온](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/tree/02_%EB%A9%94%EB%8B%AC%EB%A6%AC%EC%98%A8) | F1 데이터 정제·검증·분석 | 프로젝트 기록 정리 |
| [티켓가드](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/tree/03_%ED%8B%B0%EC%BC%93%EA%B0%80%EB%93%9C) | 티켓 예매 시뮬레이션과 이상 징후 관찰 | 팀장, 사용자·관리자 화면, 디자인, 문서·발표 |
| [HDFS 로그 이상 탐지](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/tree/04_HDFS-%EB%A1%9C%EA%B7%B8-%EC%9D%B4%EC%83%81-%ED%83%90%EC%A7%80) | 로그 이상 예측과 모델 운영 | 운영 대시보드, 통합 실행 구성 |
| [부엉이뷰](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/tree/MAIN_%EB%B6%80%EC%97%89%EC%9D%B4%EB%B7%B0) | 집 안 위험 알림과 상황 확인 | 알림·보호자 앱의 화면 흐름과 디자인 기준 |

## 01. 우심운까
### 우리 심심한데 운동이나 할까?

지역과 운동 취향을 바탕으로 운동 장소를 탐색하고, 운동 기록과 캐릭터·운동방 꾸미기를 통해 다음 운동으로 이어지도록 설계한 생활체육 웹 서비스입니다.

**참여한 작업** · 초기 M4/PAGE1 지도·지역 랭킹·팝업 UI, 추천 화면 이동 연결, 캐릭터·의상·운동방 이미지 제작 및 수정, 발표자료 정리

| 운동복 캐릭터 시안 | 운동방 테마 디자인 |
|:---:|:---:|
| <img src="https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/raw/01_%EC%9A%B0%EC%8B%AC%EC%9A%B4%EA%B9%8C/docs/visual-assets/lv5_winter_all_poses.png" alt="류지예 제작 참여: 겨울 운동복을 여러 캐릭터와 포즈에 적용한 시트" width="440"> | <img src="https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/raw/01_%EC%9A%B0%EC%8B%AC%EC%9A%B4%EA%B9%8C/docs/visual-assets/room-assets/blue-oriental/final_room.png" alt="류지예 제작 참여: 블루 오리엔탈 운동방 테마와 가구 배치 시안" width="440"> |
| 레벨 5 운동복의 형태와 배치를 여러 캐릭터·포즈에 맞춰 조정한 시안입니다. | 방 배경과 가구 자산을 조합해 운동방 꾸미기의 분위기를 구성한 시안입니다. |

[프로젝트와 개인 기여 보기](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/tree/01_%EC%9A%B0%EC%8B%AC%EC%9A%B4%EA%B9%8C) · [디자인 자료](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/tree/01_%EC%9A%B0%EC%8B%AC%EC%9A%B4%EA%B9%8C/docs/visual-assets) · [기여 범위 근거](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/blob/01_%EC%9A%B0%EC%8B%AC%EC%9A%B4%EA%B9%8C/docs/CONTRIBUTION_EVIDENCE.md)

## 02. 메달리온
### Delta Lake Medallion · F1 Team Builder Intelligence

F1 경기 데이터를 수집·정제·검증하고, 드라이버와 팀의 특성을 비교해 **드라이버 영입과 팀 운영 판단에 필요한 근거**를 살펴보는 프로젝트입니다. 단순히 빠른 선수를 고르는 데서 그치지 않고, 비교 조건과 데이터 품질을 확인하며 결과를 해석하는 데 초점을 두었습니다.

이미지 대신 데이터가 활용 가능한 근거로 바뀌는 과정을 정리했습니다.

| 단계 | 다루는 내용 | 목적 |
|---|---|---|
| Bronze · 원본 | 경기 원천 데이터 보관 | 원본을 유지해 처리 과정을 추적 |
| Silver · 정제·검증 | 결측·오류·중복·참조 관계 점검, 복구·격리와 품질 기록 | 비교에 사용할 데이터의 신뢰 범위 확인 |
| Gold · 분석·활용 | 드라이버·팀별 비교 자료와 판단 근거 구성 | 실제 기록과 한계를 함께 보며 후보·팀 특성 검토 |

**주요 내용** · 데이터 표준사전, 진단·복구와 품질 검증, 데이터베이스 적재 구조, 드라이버·팀 비교 분석과 설명 자료

[프로젝트 기록](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/tree/02_%EB%A9%94%EB%8B%AC%EB%A6%AC%EC%98%A8) · [F1 프로젝트 소스와 상세 설명](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/tree/02_%EB%A9%94%EB%8B%AC%EB%A6%AC%EC%98%A8/mlo-02-p2-team1) · [초기 참고 자료](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/blob/02_%EB%A9%94%EB%8B%AC%EB%A6%AC%EC%98%A8/materials-summary.md)

## 03. 티켓가드
### TicketGuard

사용자는 공연을 탐색하고 예매 흐름을 따라가며, 운영자는 예매 이벤트와 이상 징후를 살펴볼 수 있도록 구성한 티켓 예매 시뮬레이션 팀 프로젝트입니다.

**참여한 작업** · 사용자·관리자 화면 구성과 개선, 로고·파비콘·공연 포스터 제작 및 수정, README·도식 정리, 발표자료·대본·질의응답 준비

| 로고·파비콘 디자인 | 공연 포스터 디자인 |
|:---:|:---:|
| <img src="https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/raw/03_%ED%8B%B0%EC%BC%93%EA%B0%80%EB%93%9C/04_%EA%B5%AC%ED%98%84%EC%BD%94%EB%93%9C_%EC%B0%B8%EA%B3%A0%EC%8A%A4%EB%83%85%EC%83%B7/docs/images/ticketguard-logo-purple.png" alt="류지예 제작 참여: 티켓과 방패 모티프를 결합한 티켓가드 로고" height="260"> | <img src="https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/raw/03_%ED%8B%B0%EC%BC%93%EA%B0%80%EB%93%9C/02_%EC%B6%94%EA%B0%80%EC%82%B0%EC%B6%9C%EB%AC%BC/posters-2026-winter/01-blue-hour-jazz.png" alt="류지예 제작 참여: 예매 화면용 겨울밤의 재즈 공연 포스터" height="260"> |
| 티켓·방패 모티프의 시안과 수정본을 만들고 로고·파비콘용 이미지로 정리했습니다. | 공연 탐색 화면의 분위기와 장르를 전달하도록 포스터 이미지를 제작·정리했습니다. |

[프로젝트와 개인 기여 보기](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/tree/03_%ED%8B%B0%EC%BC%93%EA%B0%80%EB%93%9C) · [디자인 자료](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/tree/03_%ED%8B%B0%EC%BC%93%EA%B0%80%EB%93%9C/01_%EC%A0%95%EB%A6%AC%EB%90%9C%EC%82%B0%EC%B6%9C%EB%AC%BC/05_%EB%94%94%EC%9E%90%EC%9D%B8%EA%B2%B0%EA%B3%BC%EB%AC%BC) · [기여 근거](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/blob/03_%ED%8B%B0%EC%BC%93%EA%B0%80%EB%93%9C/05_%EA%B8%B0%EC%97%AC%EA%B7%BC%EA%B1%B0/%EC%84%A0%EC%A0%95%EA%B8%B0%EC%A4%80%EA%B3%BC%ED%95%9C%EA%B3%84.md) · [전체 자료 목록](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/blob/03_%ED%8B%B0%EC%BC%93%EA%B0%80%EB%93%9C/%EC%9E%90%EB%A3%8C%EB%AA%A9%EB%A1%9D.csv)

## 04. HDFS 로그 이상 탐지
### 4차 프로젝트 · 운영 대시보드

HDFS 로그에서 이상 블록을 예측하고, 드리프트 감지·재학습·롤백까지의 흐름을 한 화면에서 살펴보는 MLOps 팀 프로젝트입니다.

**참여한 작업** · 운영 대시보드(탭 6개) 제작, 통합 실행 구성과 설치·운영 문서, 이상 유형별 로그 순서 분석 (5명 팀, 2026-12-10 ~ 12-24)

<p align="center"><img src="https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/raw/04_HDFS-%EB%A1%9C%EA%B7%B8-%EC%9D%B4%EC%83%81-%ED%83%90%EC%A7%80/06_%EC%8B%9C%EC%97%B0%EC%98%81%EC%83%81/%EC%8B%9C%EC%97%B0_%EC%9A%94%EC%95%BD.gif" alt="로그 판정, 드리프트 감지와 재학습, 나쁜 모델의 자동 롤백이 차례로 진행되는 시연 요약" width="820"></p>

로그 판정, 드리프트 감지와 재학습, 자동 롤백을 이은 23초 요약입니다. [전체 영상 보기 (2분 25초, mp4)](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/blob/04_HDFS-%EB%A1%9C%EA%B7%B8-%EC%9D%B4%EC%83%81-%ED%83%90%EC%A7%80/06_%EC%8B%9C%EC%97%B0%EC%98%81%EC%83%81/HDFS_%EC%8B%9C%EC%97%B0%EC%98%81%EC%83%81.mp4) · [2배속으로 보기 (1분 14초)](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/blob/04_HDFS-%EB%A1%9C%EA%B7%B8-%EC%9D%B4%EC%83%81-%ED%83%90%EC%A7%80/06_%EC%8B%9C%EC%97%B0%EC%98%81%EC%83%81/HDFS_%EC%8B%9C%EC%97%B0%EC%98%81%EC%83%81_2%EB%B0%B0%EC%86%8D.mp4)  
영상은 ③ 담당 팀원이 만들었고, 허락을 받아 실었습니다. 류지예가 맡은 부분은 대시보드 화면과 통합 실행 구성입니다.

> **무엇이 보여야 하고, 무엇이 구분되어야 하는지**를 중심으로 만들었습니다. 그리고 팀원들의 의견이 최대한 반영되도록 노력했습니다.

| 시연 탭 | 드리프트 탭 |
|:---:|:---:|
| <img src="https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/raw/04_HDFS-%EB%A1%9C%EA%B7%B8-%EC%9D%B4%EC%83%81-%ED%83%90%EC%A7%80/01_%EB%8C%80%EC%8B%9C%EB%B3%B4%EB%93%9C%ED%99%94%EB%A9%B4/01_%EC%8B%9C%EC%97%B0.png" alt="배치별 진행 단계와 들어오는 로그, 모델 변화를 보여 주는 시연 탭" width="440"> | <img src="https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/raw/04_HDFS-%EB%A1%9C%EA%B7%B8-%EC%9D%B4%EC%83%81-%ED%83%90%EC%A7%80/01_%EB%8C%80%EC%8B%9C%EB%B3%B4%EB%93%9C%ED%99%94%EB%A9%B4/05_%EB%93%9C%EB%A6%AC%ED%94%84%ED%8A%B8.png" alt="패턴 네 개의 거리와 임계값을 비교하는 드리프트 탭" width="440"> |
| 로그 수신부터 모델 교체·롤백까지 어디까지 왔는지 따라갑니다. | 핵심 패턴 4개 중 2개 이상이 기준을 넘으면 드리프트로 표시합니다. |

실제 HDFS 데이터로 돌린 화면이며, 성능 수치는 팀 전체의 결과입니다.

- **대시보드**: 시연·누적·모델·자동화·드리프트·API·송신을 탭 6개로 나누고, 운영 DB·MLflow·Airflow의 기록을 읽어 표시합니다. API·송신 탭은 다른 팀원의 화면 코드를 붙이고 표시 오류를 고친 것입니다.
- **통합 실행**: API·MLflow·Airflow·대시보드를 함께 띄우는 Docker Compose와 단일 서버용 k3s 설정, 운영 스크립트를 구성했습니다.
- **문제 해결**: 옛 DB에서 탭이 멈춘 문제와 0.81%가 81.34%로 보인 문제를 찾아 고쳤습니다. [상황과 해결 과정](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/tree/04_HDFS-%EB%A1%9C%EA%B7%B8-%EC%9D%B4%EC%83%81-%ED%83%90%EC%A7%80#문제를-찾아-고친-사례)
- **화면 원칙**: 기록이 없는 값은 0으로 채우지 않고 `—`나 "모름"으로 표시합니다.

[프로젝트와 개인 기여 보기](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/tree/04_HDFS-%EB%A1%9C%EA%B7%B8-%EC%9D%B4%EC%83%81-%ED%83%90%EC%A7%80) · [대시보드 화면](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/tree/04_HDFS-%EB%A1%9C%EA%B7%B8-%EC%9D%B4%EC%83%81-%ED%83%90%EC%A7%80/01_%EB%8C%80%EC%8B%9C%EB%B3%B4%EB%93%9C%ED%99%94%EB%A9%B4) · [작업 보고서](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/blob/04_HDFS-%EB%A1%9C%EA%B7%B8-%EC%9D%B4%EC%83%81-%ED%83%90%EC%A7%80/05_%EC%9E%91%EC%97%85%EB%B3%B4%EA%B3%A0%EC%84%9C.md) · [기여 근거](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/blob/04_HDFS-%EB%A1%9C%EA%B7%B8-%EC%9D%B4%EC%83%81-%ED%83%90%EC%A7%80/04_%EA%B8%B0%EC%97%AC%EA%B7%BC%EA%B1%B0/%EA%B8%B0%EC%A4%80%EA%B3%BC%ED%95%9C%EA%B3%84.md)

## MAIN. 부엉이뷰 (OwlView)
### 뷰엉이 알림·보호자 앱 · 파이널 프로젝트

집 안의 위험 알림을 받은 보호자가 당시 상황을 확인하고, 위험이 맞는지 판단을 남기는 모바일 앱입니다. 6명 팀에서 알림·보호자 앱을 맡았고, 아래는 본개발 전 준비 단계의 결과입니다.

<p align="center"><img src="https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/raw/MAIN_%EB%B6%80%EC%97%89%EC%9D%B4%EB%B7%B0/%EB%94%94%EC%9E%90%EC%9D%B8/%EB%94%94%EC%9E%90%EC%9D%B8%EC%8B%9C%ED%8A%B8_%EC%A0%84%EC%B2%B4.png" alt="홈, 영상 확인, 가족, 설정 화면과 색, 부품, 아이콘 기준을 담은 디자인 시트" width="820"></p>

**직접 정한 것** · 알림에서 사건 화면으로 바로 가는 흐름, 달력 홈, 화면 구성과 문구, 판단 버튼의 표현, 색 기준  
**AI 도구와 함께 만든 것** · 앱 코드, 모의 서버, 디자인 시트  
**사용 기술** · React Native, Expo, TypeScript, Firebase Cloud Messaging, Node.js

| 풀어 간 문제 | 고친 방법 |
|---|---|
| "오탐", "미탐"이라는 판단 문구가 어려움 | "잘못된 알림", "알림 안 옴"으로 풀어 쓰고 아이콘 모양도 구분 |
| 영상을 보기까지 단계가 많음 | 알림을 누르면 영상 확인 화면이 바로 열리고, 그 아래에 판단·신고 버튼을 모으도록 설계 |
| 전송이 끊겨 다시 보낸 의견이 중복될 수 있음 | 의견마다 고유 번호를 붙여 한 번만 저장. 모의 서버 시험으로 확인 |

| 앱 구조도 | 실행 화면(사건 상세) |
|:---:|:---:|
| <img src="https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/raw/MAIN_%EB%B6%80%EC%97%89%EC%9D%B4%EB%B7%B0/%EB%AC%B8%EC%84%9C/%EA%B7%B8%EB%A6%BC/%EC%95%B1_%EA%B5%AC%EC%A1%B0%EB%8F%84.png" alt="알림이 앱으로 들어와 사건 상세와 의견 보내기로 이어지는 구조도" width="440"> | <img src="https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/raw/MAIN_%EB%B6%80%EC%97%89%EC%9D%B4%EB%B7%B0/%EC%8B%A4%ED%96%89%ED%99%94%EB%A9%B4/02_%EC%82%AC%EA%B1%B4_%EC%83%81%EC%84%B8.webp" alt="모의 데이터로 실행한 앱의 사건 상세" width="240"> |

**설계 기록** · [앱 아키텍처](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/blob/MAIN_%EB%B6%80%EC%97%89%EC%9D%B4%EB%B7%B0/%EB%AC%B8%EC%84%9C/01_%EC%95%B1_%EC%95%84%ED%82%A4%ED%85%8D%EC%B2%98.md) · [구현 방식 결정 문서](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/blob/MAIN_%EB%B6%80%EC%97%89%EC%9D%B4%EB%B7%B0/%EB%AC%B8%EC%84%9C/02_%EA%B5%AC%ED%98%84%EB%B0%A9%EC%8B%9D_%EA%B2%B0%EC%A0%95%EB%AC%B8%EC%84%9C.md) · [FCM 푸시 구축 매뉴얼](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/blob/MAIN_%EB%B6%80%EC%97%89%EC%9D%B4%EB%B7%B0/%EB%AC%B8%EC%84%9C/03_FCM_%ED%91%B8%EC%8B%9C_%EA%B5%AC%EC%B6%95_%EB%A7%A4%EB%89%B4%EC%96%BC.md)  
**디자인 과정** · [1차 시안](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/tree/MAIN_%EB%B6%80%EC%97%89%EC%9D%B4%EB%B7%B0/%EB%94%94%EC%9E%90%EC%9D%B8/%EC%8B%9C%EC%95%881_%EC%84%B8%EA%B0%80%EC%A7%80_%EB%B0%A9%ED%96%A5) · [2차 시안](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/tree/MAIN_%EB%B6%80%EC%97%89%EC%9D%B4%EB%B7%B0/%EB%94%94%EC%9E%90%EC%9D%B8/%EC%8B%9C%EC%95%882_%EC%9E%85%EC%B2%B4_%EA%B7%B8%EB%A6%BC) · [스타일 가이드](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/tree/MAIN_%EB%B6%80%EC%97%89%EC%9D%B4%EB%B7%B0/%EB%94%94%EC%9E%90%EC%9D%B8/%EC%8A%A4%ED%83%80%EC%9D%BC%EA%B0%80%EC%9D%B4%EB%93%9C) · [컴포넌트 가이드](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/tree/MAIN_%EB%B6%80%EC%97%89%EC%9D%B4%EB%B7%B0/%EB%94%94%EC%9E%90%EC%9D%B8/%EC%BB%B4%ED%8F%AC%EB%84%8C%ED%8A%B8%EA%B0%80%EC%9D%B4%EB%93%9C)

**지금 상태** · 모의 데이터로 알림 기록, 사건 상세, 의견 보내기가 브라우저에서 동작합니다. 새 디자인 적용, 실제 휴대폰 푸시 수신, 3D 뷰어·원본 영상·실제 서버 연결은 남아 있습니다.

[프로젝트와 역할 보기](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/tree/MAIN_%EB%B6%80%EC%97%89%EC%9D%B4%EB%B7%B0) · [디자인 자료](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/tree/MAIN_%EB%B6%80%EC%97%89%EC%9D%B4%EB%B7%B0/%EB%94%94%EC%9E%90%EC%9D%B8) · [앱 코드](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/tree/MAIN_%EB%B6%80%EC%97%89%EC%9D%B4%EB%B7%B0/%EC%95%B1) · [포트폴리오 파일](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/blob/MAIN_%EB%B6%80%EC%97%89%EC%9D%B4%EB%B7%B0/%ED%8F%AC%ED%8A%B8%ED%8F%B4%EB%A6%AC%EC%98%A4.html)

## 기록 원칙

- 팀 전체 결과와 개인 담당·참여 범위를 구분하고, 작업 기록과 산출물에 근거해 설명합니다.
- 디자인 이미지는 제작·수정에 참여한 대표 자료이며, 시안과 서비스 적용 상태는 각 프로젝트의 상세 기록에서 구분합니다. 이미지 생성 도구를 활용한 시안과 수정 작업도 포함합니다.
- 진행 내용·선택 이유·문제 해결 과정과 한계를 남기며, 계획이나 중간본을 검증 완료 성과로 표현하지 않습니다.
- 원본 프로젝트 소스, 개인 작업 기록, 발표·디자인 자료를 프로젝트별 브랜치에서 확인할 수 있도록 정리합니다.
