# SK네트웍스 Family 엔코아AI캠퍼스
## AI 레디 데이터 엔지니어링 캠프 2기 프로젝트 기록

캠프 프로젝트를 **우심운까 → 메달리온 → 티켓가드 → 4차(HDFS 로그 이상 탐지)** 순서로 정리하고, 메인 프로젝트는 별도로 관리합니다. 프로젝트 파일은 각각의 브랜치에 있습니다.
류지예가 담당하거나 제작에 참여한 화면·디자인·문서와 프로젝트별 개발 기록을 함께 보관합니다.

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

**참여한 작업** · 운영 대시보드(탭 6개) 제작, 통합 실행 구성과 설치·운영 문서, 이상 유형별 로그 순서 분석

[프로젝트와 개인 기여 보기](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/tree/04_%EB%AF%B8%EC%A0%95) · [대시보드 화면](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/tree/04_%EB%AF%B8%EC%A0%95/01_%EB%8C%80%EC%8B%9C%EB%B3%B4%EB%93%9C%ED%99%94%EB%A9%B4) · [기여 근거](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/blob/04_%EB%AF%B8%EC%A0%95/04_%EA%B8%B0%EC%97%AC%EA%B7%BC%EA%B1%B0/%EA%B8%B0%EC%A4%80%EA%B3%BC%ED%95%9C%EA%B3%84.md)

## MAIN. 부엉이뷰 (OwlView)

[메인 프로젝트 브랜치](https://github.com/callijee22-ship-it/SK-Networks-Family-Encore-AI-Campus/tree/MAIN_%EB%B6%80%EC%97%89%EC%9D%B4%EB%B7%B0) · 진행 준비 단계

## 기록 원칙

- 팀 전체 결과와 개인 담당·참여 범위를 구분하고, 작업 기록과 산출물에 근거해 설명합니다.
- 디자인 이미지는 제작·수정에 참여한 대표 자료이며, 시안과 서비스 적용 상태는 각 프로젝트의 상세 기록에서 구분합니다. 이미지 생성 도구를 활용한 시안과 수정 작업도 포함합니다.
- 진행 내용·선택 이유·문제 해결 과정과 한계를 남기며, 계획이나 중간본을 검증 완료 성과로 표현하지 않습니다.
- 원본 프로젝트 소스, 개인 작업 기록, 발표·디자인 자료를 프로젝트별 브랜치에서 확인할 수 있도록 정리합니다.
