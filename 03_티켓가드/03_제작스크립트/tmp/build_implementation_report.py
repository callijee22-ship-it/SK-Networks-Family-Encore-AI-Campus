from pathlib import Path
from xml.sax.saxutils import escape
import json, re, subprocess, html
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Flowable, Image, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.graphics.shapes import Drawing, Rect, Line, Polygon, String
from pypdf import PdfReader

ROOT=Path(r'C:\workspace\Ticket_Guard')
OUT=ROOT/'output'/'implementation-report-2026-11-24'
QA=ROOT/'tmp'/'implementation-report-qa'
OUT.mkdir(parents=True,exist_ok=True)
QA.mkdir(parents=True,exist_ok=True)
pdfmetrics.registerFont(TTFont('KR',r'C:\Windows\Fonts\malgun.ttf'))
pdfmetrics.registerFont(TTFont('KRB',r'C:\Windows\Fonts\malgunbd.ttf'))
pdfmetrics.registerFontFamily('KR',normal='KR',bold='KRB',italic='KR',boldItalic='KRB')
NAVY=colors.HexColor('#18344E'); BLUE=colors.HexColor('#2458D6'); PALE=colors.HexColor('#EEF4FD'); GRAY=colors.HexColor('#607083')
pages=[]
def page(title,sub=''):
    blocks=[('title',title)]
    if sub: blocks.append(('sub',sub))
    pages.append(blocks)
    return blocks
def para(p,text): p.append(('p',text))
def section(p,title,text=''):
    p.append(('h',title))
    if text: para(p,text)
def table(p,heads,rows,widths=None): p.append(('table',(heads,rows,widths)))
def note(p,text): p.append(('note',text))
def diagram(p,labels,caption): p.append(('diagram',(labels,caption)))

p=page('예매 웹 및 관리자 대시보드\n구현 결과 보고서','TicketGuard  |  WEB AND ADMIN REPORT  |  2026년 11월 24일')
para(p,'사용자 예매 화면과 접근 제어 개선부터 관리자 전용 앱 분리, MongoDB 조회 연결, Spark 기반 이상 관측의 사전·사후 화면 구현까지 정리한 결과 보고서이다.')
table(p,['작성 기준','내용'],[
 ['담당','류지예'],['담당 영역','사용자 예매 웹 및 관리자 대시보드'],['작업 브랜치','develop / admin_dashboard'],
 ['develop 기준','6b97ded · 2026년 11월 11일'],['관리자 기준','b123e82 · 2026년 11월 24일'],
 ['추가 현황','현재 작업 폴더의 포스터 카탈로그 연결 변경 별도 반영'],['확인 방법','Git 이력·소스·시험 코드·팀원 보고서 대조'],
 ['운영 검증','이번 보고서 작성 중 운영 DB 접속·앱 실행·시험 재실행 없음'],],[98,389])
section(p,'주요 구현 결과')
table(p,['영역','결과'],[['사용자 웹','메인·탐색 UI, 게시판 화면, 입장 제한, 로그인 실패 제한, 오류 화면'],['관리자 콘솔','독립 FastAPI 앱, 인증 연결, 이벤트 조회, 공통 헤더·사이드바·로그아웃'],['이상 관측','서버 관측 적재·규칙 평가·공개 문서, 사전·사후 검토 화면']],[98,389])
note(p,'보고서의 기능 설명은 담당 영역의 현재 동작을 설명한다. 모든 기반 코드를 혼자 작성했다는 의미는 아니며 직접 변경과 팀원 기반의 사용·연동을 구분했다.')

p=page('목차','구현 구조와 기능 명세를 먼저 설명하고, 검증 근거와 후속 작업을 이어서 제시한다.')
toc=[('Ⅰ','개요와 담당 범위',3),('Ⅱ','시스템 구성과 처리 경계',4),('Ⅲ','사용자 화면 구성',5),('Ⅳ','예매 단계와 상태 관리',6),('Ⅴ','예매 입장 제한',7),('Ⅵ','로그인과 오류 처리',8),('Ⅶ','UI 통일과 공연 콘텐츠',9),('Ⅷ','웹 요청과 API 명세',10),('Ⅸ','이벤트와 관측 연결',11),('Ⅹ','관리자 앱 구조',12),('Ⅺ','관리자 지표와 화면 해석',13),('Ⅻ','이상 관측 처리 구조',14),('ⅩⅢ','사전 및 사후 탐지 규칙',15),('ⅩⅣ','판정 상태와 데이터 사전',16),('ⅩⅤ','QA 및 DB 연동 경계',17),('ⅩⅥ','검증 체계와 예외 사례',18),('ⅩⅦ','구현 결과와 발견 사항',19),('ⅩⅧ','실행과 배포',20),('ⅩⅨ','개인 작업 이력',21),('ⅩⅩ','한계와 후속 과제',22),('붙임 1','소스 근거 목록',23),('붙임 2','용어와 인수인계 확인표',25)]
table(p,['구분','내용','쪽'],[[a,b,str(c)] for a,b,c in toc],[52,393,42])

p=page('Ⅰ 개요와 담당 범위','작업 기간 2026년 11월 3일부터 11월 24일까지  |  기준 자료 W01~W10 A01~A07 P01~P03')
section(p,'1 목적','공연 탐색부터 예매 결과 확인까지 사용자가 흐름을 이해할 수 있도록 화면을 정리하고, 예매 입장과 접근 권한을 서버에서 확인하도록 보완했다. 관리자에게는 시스템 이벤트와 이상 관측의 근거를 읽는 별도 화면을 제공했다.')
section(p,'2 담당 범위')
table(p,['구분','직접 변경한 주요 내용','기반 또는 협업 영역'],[
 ['예매 웹','메인·탐색 UI, 가입 화면 골격, 게시판, 입장 제한, 오류·로그인 제한','기존 예매 서비스·이벤트 수집·QA 시험 훅'],
 ['관리자','전용 앱 초기 분리, DB 접속 조정, 셸·홈·계정 영역 UI','사용자 흐름 공개 지표와 네트워크 지표'],
 ['이상 관측','규칙·저장 추가, clean 평가 필드, 사전·사후 화면','기존 Kafka·Spark ingest와 MongoDB 운영 기반'],
 ['공연 콘텐츠','포스터 5종 생성, 현재 폴더의 카탈로그 연결 현황','가격·좌석은 기존 데모 기준의 임시 설정'],],[64,215,208])
section(p,'3 완료 상태의 구분','구현 완료는 해당 경로와 검사 코드가 소스에 반영된 상태를 뜻한다. 시험 통과와 운영 배포 완료는 별도로 판단한다. 과거 팀원 보고서의 합격 건수와 지연 수치는 그 시험 환경의 결과로만 인용하며 본인의 최신 운영 성능으로 옮겨 적지 않는다.')
section(p,'4 브랜치와 작성자 확인','develop 6b97ded는 admin_dashboard b123e82의 이력에 포함돼 있다. 공통 커밋을 중복 실적으로 세지 않았다. Git 작성자 정보가 같더라도 제목에 다른 담당자가 명시된 변경은 별도로 분류했다. 최초 MongoDB 연결 시도 중 되돌린 커밋은 현재 유지 기능에서 제외했다.')
note(p,'참고 보고서는 QA의 구현 결과 중심 구성과 DB의 명세·근거 중심 구성을 참고했다. DB 보고서의 db 브랜치 c9a8f39는 본 보고서의 두 기준 커밋과 다르므로 early_* 등 다른 브랜치의 기능을 개인 완료 성과로 추가하지 않았다.')

p=page('Ⅱ 시스템 구성과 처리 경계','사용자 예매 처리와 분석·관리자 조회의 책임을 나눈 구성  |  W01 W02 W03 A01 P01')
diagram(p,[('사용자 브라우저','공연 탐색 · 예매 입력'),('Django 예매 웹','권한 · 단계 · 재고 확인'),('이벤트 전달','서버·브라우저 관측'),('Kafka 및 Spark','검증 · 적재 · 이상 평가'),('MongoDB 공개 자료','정제 이벤트 · 집계 · 상태'),('관리자 앱','읽기 전용 근거 확인')],'그림 2-1 예매와 분석의 연결 구조 · 구현 책임을 나타낸 도식이며 실시간 실행 상태를 뜻하지 않는다')
section(p,'1 예매 처리 경로','예매 확정은 Django 서비스가 보안 확인·요청 순번·서버 가격·재고를 검사한 뒤 처리한다. Spark 분석의 완료를 기다려 좌석을 확정하는 구조가 아니다. 현재 재고와 예매 원장은 MockRepository의 프로세스 메모리에 있다.')
section(p,'2 관측과 분석 경로','예매 업무 결과와 브라우저 행동 관측이 이벤트로 전달되고 파이프라인에서 저장·집계된다. 이상 관측은 기존 ingest에 추가한 처리이며 원본 수집기와 QA 정답표를 직접 읽는 방식으로 구현하지 않았다.')
section(p,'3 관리자 접근 경로','외부 요청은 기존 게이트웨이를 통해 들어온다. 관리자 세션 검증 뒤 QA 또는 관리자 앱으로 전달한다. 관리자 앱은 전용 패키지와 조회 모듈을 사용하며 QA 시험 실행 상태나 정답표를 조회·초기화하지 않는다.')
table(p,['구성','담당하는 판단','보장 범위'],[['예매 서비스','예매 가능 여부와 확정 결과','현재 단일 프로세스 잠금 내부'],['Spark 이상 관측','수신한 근거와 정책에 따른 신호','관측 시간창과 용량 상한 내부'],['관리자 화면','공개 결과의 형식·버전·상태 확인','표시 계약과 읽기 권한 내부']],[89,199,199])

p=page('Ⅲ 사용자 화면 구성','현재 라우트와 화면별 역할  |  W01 W04 W05')
table(p,['화면','경로','주요 역할'],[
 ['공연 목록','/','비로그인 탐색, 공연명·장소 검색, 장르 선택, 추천 공연'],
 ['로그인','/login/','개발 계정·관리자 구분, 실패 횟수와 잠금 안내'],
 ['회원가입','/signup/','가입 진입 화면 골격 · 실제 회원 생성은 미연결'],
 ['공연 상세','/detail/{showId}/','일정·장소·가격·좌석 유형, 예매 시작'],
 ['대기열','/queue/','대기 순서와 예상 시간, 상태 재조회'],
 ['보안 확인','/captcha/','PNG 보안문자 입력·교체·오답 안내'],
 ['좌석 및 인원','/select/','지정석 1~4석 또는 자유석 1~4명 선택'],
 ['예매 완료','/complete/{bookingId}/','확정 결과와 예매 번호 확인'],
 ['예매 내역','/history/','현재 사용자 소유 예매만 표시'],
 ['공지 및 자유게시판','/notices/ · /free-board/','분류·검색 입력·빈 목록 안내'],],[82,148,257])
section(p,'1 접근과 단계 확인','비로그인 사용자는 공연 목록과 로그인·가입 화면을 볼 수 있다. 공연 상세와 예매 후속 화면은 로그인이 필요하다. 대기열·보안문자·선택 화면의 주소를 직접 입력해도 서버의 현재 단계와 다르면 올바른 단계로 이동한다.')
section(p,'2 화면과 도메인 판단 분리','템플릿과 JavaScript는 입력과 상태 표시를 담당하고, 예매 가능 여부는 서버가 결정한다. 브라우저가 표시한 금액이나 선택 좌석만으로 확정하지 않는다. 완료 화면도 예매 소유권을 확인한 결과를 렌더링한다.')
note(p,'본 장의 화면 목록은 구현된 라우트 명세다. 실서비스 회원가입·결제·게시물 작성까지 완료됐다는 의미는 아니다.')

p=page('Ⅳ 예매 단계와 상태 관리','기존 예매 서비스에 UI와 입장 제한을 연결한 현재 동작  |  W02 W03 W06')
diagram(p,[('공연 선택','로그인 · 오픈 시각 확인'),('queue','입장 한도와 순서 확인'),('captcha','정답 검증 · 오답 누적'),('select','좌석 또는 인원 선택'),('complete','서버 가격과 재고 확정')],'그림 4-1 기본 상태 전이 · 취소와 만료는 진행 중 상태에서 분기한다')
section(p,'1 예매 시도와 탭 소유권','계정의 현재 예매 시도에 attemptId와 pageId를 연결한다. 다른 페이지가 기존 진행을 덮어쓰지 않도록 거부하고, 이전 시도의 요청도 구분한다. heartbeat가 기준 시간을 넘으면 미완료 시도를 만료 처리한다. 이는 실제 다중 브라우저 전체를 통합한 운영 세션 제어와는 구분된다.')
section(p,'2 확정과 중복 요청','미확정 요청은 sequence가 이전 접수 순번보다 커야 한다. 이미 확정된 시도는 저장된 예매를 먼저 반환해 중복 구매를 줄인다. 지정석은 유효 좌석·중복 선택·선판매 여부를, 자유석은 수량과 잔여 재고를 확인한다. 가격은 서버 공연 데이터로 계산한다.')
table(p,['상태','의미','종료 또는 다음 단계'],[['queue','등록됐으나 입장 미허용','captcha / cancelled / expired'],['captcha','입장 후 보안 확인 중','select / cancelled / expired'],['select','선택 및 확정 가능','complete / cancelled / expired'],['complete','예매 결과 존재','같은 시도의 확정 재요청은 기존 결과'],['cancelled / expired','취소 또는 권한 만료','새로운 예매 진입 필요']],[94,183,210])
section(p,'3 재고 모델의 한계','MockRepository는 sold 집합과 remaining 수량을 전역으로 가진다. 공연·회차별로 분리된 실제 재고 원장과 다르며, 여러 공연을 추가했다고 재고도 각각 독립된 것은 아니다. 서버 재시작과 다중 프로세스 운영에는 영속 저장·조건부 원자 갱신 설계가 필요하다.')

p=page('Ⅴ 예매 입장 제한','직접 구현 5715739  |  W02 W03 W06')
section(p,'1 정책','사이트 전체에서 한 구간 최대 40개의 예매 시도를 입장시키고 기본 구간 길이는 5초로 설정했다. 한도가 남고 선행 대기자가 없으면 대기 화면을 거치지 않고 보안 확인으로 이동한다. 구간 기준은 처리 시점의 단조 시계이며 절대 시각의 고정 5초 버킷에 맞춘다는 의미는 아니다.')
table(p,['설정','기본값','해석'],[['BOOKING_ADMISSION_BATCH_SIZE','40','구간당 입장 허용 시도 수'],['BOOKING_ADMISSION_INTERVAL_SECONDS','5초','현재 구간 만료 후 한도 갱신'],['총 대기열 상한','200명 제한 없음','누적 입장 수와 구간 한도를 구분']],[246,58,183])
section(p,'2 처리 규칙','새 예매 요청이나 상태 조회에서 대기열을 처리한다. 등록 rank 순으로 남은 한도만큼 입장시키며 취소·만료한 시도는 제외한다. 비어 있던 구간의 잔여 한도를 다음 구간에 누적하지 않는다. 입장 후 취소해도 이미 소비한 구간 한도를 반환하지 않는다.')
table(p,['입력 사례','기대 상태'],[['81개 시도가 같은 기준 시각에 진입','40개 captcha · 41개 queue'],['5초 경계 이전 상태 조회','대기자 추가 입장 없음'],['다음 구간 경계 도달','앞선 40개 입장 · 1개 대기 유지'],['동일 계정·탭의 시작 재요청','기존 시도 반환 · 한도 추가 소비 없음'],['6구간에 40개씩 진입','누적 240개 입장 가능'],['대기 선두 시도 만료','해당 시도 제외 후 다음 순번 처리']],[225,262])
section(p,'3 검증 근거','web/test_admission.py는 시계를 고정하고 병렬 시작, 경계 시각, FIFO, 200명 초과 누적, 중복 시작과 만료자 제외를 검사한다. 표의 수치는 이 테스트가 요구하는 기대값이며 이번 문서 작성에서 새로 측정한 부하 처리량은 아니다.')
note(p,'구간 입장 제한은 일반 요청 속도 제한과 목적·키가 다르다. 이 기능만으로 보안문자 새로 받기나 모든 API의 초당 호출 수가 제한되지는 않는다.')

p=page('Ⅵ 로그인과 오류 처리','직접 구현 6b97ded  |  W01 W07 W08')
section(p,'1 브라우저별 로그인 실패 제한','서명한 임의 식별 쿠키 tg_login을 사용해 브라우저별 실패 횟수를 집계한다. 사용자명을 바꿔도 같은 브라우저의 실패가 누적된다. 기본 5회 실패하면 300초 동안 올바른 비밀번호도 거부하고 HTTP 429를 반환한다. 성공 또는 잠금 만료 뒤에는 해당 상태를 정리한다.')
table(p,['상황','응답 및 화면','한계'],[['잘못된 자격 증명','401 LOGIN_FAILED · 실패 횟수 안내','실제 사용자 인증 DB는 미연결'],['실패 한도 도달·잠금 중','429 LOGIN_LOCKED','브라우저 쿠키 삭제 시 새 식별 가능'],['정상 로그인','세션 재발급 · 역할별 이동','개발용 서명 쿠키 세션 사용'],['잠금 시간 만료','다시 로그인 가능','상태는 단일 프로세스 메모리']],[121,192,174])
section(p,'2 404 및 500 전용 화면','티켓 형태의 오류 화면과 공통 테마를 추가했다. 404는 요청 경로와 이동 안내를, 500은 사용자 안내와 오류 식별자를 제공한다. 요청 식별자의 앞 8자리에서 ERR 번호를 만들어 관측 이벤트의 requestId와 대조할 수 있게 했다.')
diagram(p,[('요청 식별자','capture_request_id'),('화면 오류 번호','ERR 및 앞 8자리'),('서버 관측 이벤트','requestId로 대조')],'그림 6-1 오류 제보와 서버 관측을 연결하는 식별자 구조')
section(p,'3 예외 화면 자체의 안전성','500 템플릿 렌더링도 실패하면 최소 HTML 500 응답으로 대체한다. 내부 예외 메시지를 화면에 그대로 노출하지 않는다. 개발 오류 미리보기는 DEBUG에서만 허용하며 요청 경로의 HTML 이스케이프 검사도 마련했다.')
section(p,'4 로그아웃','관리자 콘솔 로그아웃은 기존 Django action API와 CSRF 검증을 사용한다. 진행 중 시도를 취소하고 세션을 비운 뒤 로그인 화면으로 이동한다. 브라우저 상태 제거에 실패하더라도 서버 세션 종료 흐름을 계속한다. [A06]')

p=page('Ⅶ UI 통일과 공연 콘텐츠','직접 변경 5715739 6b97ded 및 현재 작업 폴더  |  W04 W05 L01')
section(p,'1 화면 공통화','메인과 예매 세부 화면의 색상·여백·카드·버튼·상단 탐색 표현을 정리했다. 게시판과 오류 화면에도 동일한 서비스 맥락을 유지하고, 브라우저 지원 및 연결 상태 안내를 공통 컴포넌트와 스크립트로 보완했다.')
section(p,'2 게시판 현재 범위','공지사항과 자유게시판에 카테고리 및 검색 입력, 목록 틀과 빈 상태 안내를 구성했다. 현재 board_page는 posts=[]와 total_count=0을 전달한다. 실제 글 작성·저장·수정·삭제와 DB 기반 검색 결과는 별도 구현이 필요하다.')
section(p,'3 최신 공연 카탈로그 변경')
table(p,['공연','일정','장르','데모 좌석'],[['겨울밤의 재즈','11.28 토 19:30','콘서트','지정석'],['첫눈의 선율','11.29 일 17:00','클래식','지정석'],['11월의 마지막 밤','11.30 월 20:00','콘서트','자유석'],['겨울의 왈츠','12.05 토 18:00','무용','지정석'],['마음을 녹이는 밤','12.06 일 19:00','콘서트','자유석']],[149,139,75,124])
section(p,'4 미커밋 변경의 확인 범위','현재 폴더에서 web/poster_catalog.py와 정적 이미지 5개, 공연 데이터 병합, 클래식·무용 장르 추가 및 실제 요일 계산을 확인했다. 기존 템플릿의 토요일 고정 표시는 계산한 weekday를 읽도록 변경됐다. 카탈로그 테스트 파일도 존재하지만 이번 작성에서 실행하지 않았다.')
p.append(('gallery',[ROOT/'static'/'images'/f for f in ['01-blue-hour-jazz.png','02-first-snow-classic.png','03-november-indie.png','04-winter-ballet.png','05-warm-soul.png']]))
note(p,'그림 7-1 초겨울 공연 포스터 5종 · 모두 가상 공연이다. 가격과 좌석 유형은 데모 설정이며 실제 판매 정보가 아니다. 본 장의 새 연결 작업은 기준 커밋 이후 작업 폴더 상태다.')

p=page('Ⅷ 웹 요청과 API 명세','화면에서 사용하는 기존 요청 계약과 직접 보완한 오류·권한 처리  |  W01 W02 W09')
table(p,['경로와 메서드','용도','주요 조건'],[['POST /api/action/','로그인·예매 행동','JSON 객체 · 본문 16384바이트 이하 · CSRF'],['GET /captcha.png','보안문자 PNG','로그인·현재 시도·captcha 단계'],['POST /api/events/','브라우저 행동 이벤트','허용 종류·필드·시각·식별자 검사'],['GET /api/events/','개발 로그·전달 상태','현재 사용자 범위 · 일부 DEBUG 조건'],['POST /api/capture/','관측 자료 수집','별도 capture 계약·검증 경로'],['GET /auth/check-admin/','게이트웨이 관리자 검사','관리자 역할이면 200 및 검증 헤더'],['POST /api/qa/reset/','격리 시험 초기화 훅','활성 설정과 관리자 권한 필요']],[156,144,187])
section(p,'1 action 명령')
table(p,['명령','주요 입력','결과'],[['login','username · password','고객 또는 관리자 경로로 이동'],['start','showId · pageId','시도 생성 또는 현재 시도 반환'],['heartbeat','attemptId · pageId','소유권·만료 확인과 상태 갱신'],['verify','attemptId · pageId · answer','성공 시 select 이동'],['confirm','attemptId · pageId · sequence · seats/quantity','서버 검증 후 완료 경로'],['cancel / logout','현재 시도와 취소 사유 / 세션','진행 취소 또는 세션 종료']],[91,224,172])
section(p,'2 응답 해석','성공 상태는 stage·redirect·rank·wait·wrong·sequence 등의 화면 상태를 반환한다. 예매 오류는 error·code·redirect로 안내하고 좌석 충돌·수량 부족에는 최신 재고를 함께 보낸다. 이벤트 수신의 202는 접수 상태이며 Kafka 전달 완료를 뜻하는 200과 구분한다.')

p=page('Ⅸ 이벤트와 관측 연결','기존 공통 수집 기반의 사용 범위와 신규 기능 연결  |  W01 W09 P01')
section(p,'1 브라우저 관측과 서버 사실의 구분','브라우저의 검색·장르·화면 진입·좌석 선택은 사용자가 무엇을 시도했는지 보여 주는 관측이다. 예매 확정 성공과 실패, 입장 허용은 서버 처리 결과로 기록한다. 브라우저가 보낸 사용자 식별자나 결과를 그대로 확정 사실로 신뢰하지 않는다.')
table(p,['분류','대표 이벤트','해석'],[['탐색 관측','page_enter · search_change · genre_change','사용자가 화면에서 수행한 탐색'],['예매 진입','queue_enter · queue_register · queue_admitted','시도 시작과 실제 입장 허용'],['보안 확인','captcha_wrong · captcha_success','오답과 검증 결과'],['구매 업무','booking_confirm_request/success/fail','서버가 수락·처리한 확정 요청과 결과'],['재응답','booking_confirm_replayed','기존 결과 반환 · 새 구매로 세지 않음'],['접근 거부','booking_access_rejected · booking_not_open','단계·권한·오픈 조건 거부']],[80,240,167])
section(p,'2 공통 식별자','eventId는 이벤트 중복 대조, bookingAttemptId는 예매 시도, pageInstanceId는 페이지, showId·scheduleId는 공연·회차 연결에 사용한다. requestId는 오류 화면과 서버 요청 관측을 연결한다. 사용자 계정·브라우저 세션·예매 시도는 동일한 집계 단위가 아니다.')
section(p,'3 새 기능의 이벤트 연결','입장 제한은 queue_admitted에 대기 경과를, 로그인 제한은 실패 횟수와 잠금 사유를 연결한다. 오류 화면은 requestId를 표시한다. 이상 관측은 서버 업무 이벤트와 confirm 요청 관측에서 필요한 최소 근거만 투영한다.')
note(p,'Kafka 발행기·수집 스키마 전체는 협업 기반이다. 본인의 신규 화면이나 규칙이 이 기반을 사용한 사실과 공통 파이프라인 전체의 원저작 범위를 구분한다. 브라우저 종료 시 page_exit 수집은 유실될 수 있다.')

p=page('Ⅹ 관리자 앱 구조','초기 앱 분리 8c530f8 및 접속·UI 보완  |  A01 A02 A03 A06')
diagram(p,[('게이트웨이','Django 관리자 세션 확인'),('FastAPI 앱','require_admin 적용'),('전용 Reader','허용 자료만 제한 조회'),('표시 변환','단위 · 시각 · 결측 구분'),('템플릿 및 JS','수치 · 그래프 · 근거')],'그림 10-1 관리자 조회와 표시의 책임 분리')
table(p,['모듈','책임'],[['app.py · settings.py','앱 조립, /admin 기본 경로와 기존 관리자 URI 설정'],['dependencies.py','검증된 X-Admin-User 헤더 확인'],['mongo_reader.py','기존 정제 이벤트와 격리 사유 조회·분석'],['user_flow/','팀원 구현의 공개 흐름 조회·계약·표시'],['network_status/','팀원 구현의 네트워크 공개값 검증·표시'],['anomaly/','이상 게시 상태 조회 및 사전·사후 표시'],['templates/ · static/','화면, 탐색, 차트와 콘솔 UI']],[171,316])
section(p,'1 QA 앱과의 분리','관리자 패키지는 ticket_guard_admin으로 구성하고 ticket_guard_qa를 import하지 않는다. QA 시험 실행·정답표·점수 계산을 관리자 앱으로 옮기지 않는다. 공용 연결부를 수정할 때는 QA 회귀와 경계 확인이 필요하다.')
section(p,'2 조회와 시안 분리','/admin/은 공개 지표, /admin/db는 기존 이벤트, /admin/preview는 고정 샘플이다. 실제 조회 오류를 샘플로 가리지 않는다. 기본 관리자 URI는 하나이므로 서로 다른 논리 DB의 공개 자료가 동시에 보이는지는 배포 계약을 확인해야 한다.')
section(p,'3 최근 공통 콘솔 개선','홈 구성과 사이드바, 상단 헤더·계정 영역을 조정하고 로그아웃을 추가했다. 관리자 전용 템플릿뿐 아니라 QA 홈·공통 레이아웃 연결부도 일부 변경했으므로 QA 담당과 화면 계약을 함께 확인한다.')

p=page('Ⅺ 관리자 지표와 화면 해석','직접 구현한 초기 이벤트 조회와 팀원 공개 지표를 구분  |  A03 A04 A05')
table(p,['관점','표시 대상','해석 주의'],[['사용자 흐름','단계별 현재 수, 체류, 전환율, 예매율·동시 접속','공개 계약 단위는 browser_session'],['네트워크','요청·HTTP 4xx/5xx·측정 수·느린 요청','관측원별 미수집과 0을 구분'],['이상 관측','사전 신호·사후 계정·상세 근거','봇 확정·자동 차단으로 해석하지 않음'],['기존 이벤트','시도·사용자·이벤트 유형·실패 사유','최대 5000개 분석 · 전체 원장 통계와 다름']],[83,217,187])
section(p,'1 기존 이벤트 전환율','대기열 진입 또는 등록이 관측된 고유 bookingAttemptId를 시작 집합으로 삼는다. 그 집합 안에서 성공이 관측된 시도 비율을 계산하므로 시작이 없는 성공 이벤트를 분자에 넣지 않는다. 단계 체류 시간은 양쪽 시각과 올바른 순서가 있는 표본만 사용한다.')
section(p,'2 범위와 상한','기존 이벤트 화면에는 전체·오늘·최근 24시간, 공연·회차 및 시뮬레이션 구분 필터가 있다. 반면 컬렉션 건수와 격리 사유는 별도 전체 기간 값이다. 공개 흐름은 all 또는 공개된 [simulation, show, schedule] 완전 일치 조합을 사용한다. 두 화면의 필터를 같은 의미로 취급하지 않는다.')
section(p,'3 0과 미관측','분모 없음·표본 없음·형식 오류·연결 실패를 0으로 채우지 않는다. 평균·중앙값·비율을 임의로 다시 합산하지 않는다. 시계열이 끊겨 보이는 구간은 미관측일 수 있으며, 선을 연결해 정상 상태로 추정하지 않는다.')
section(p,'4 협업 기여의 경계','공개 사용자 흐름과 네트워크 지표·계약 검사는 홍석환 커밋이 포함된 기반이다. 본인 작업은 초기 관리자 분리와 이벤트 조회·접속 조정, 공통 UI 및 이상 탐지 기능 확장으로 기록한다. 공개 지표 전체를 개인 단독 구현으로 계산하지 않는다.')
note(p,'관리자 표시의 12시간 절단과 파이프라인 1시간 처리 관련 후속 기록이 남아 있다. 현재 배포 화면의 실제 범위와 자동 갱신 여부는 운영 환경에서 다시 확인해야 한다.')

p=page('Ⅻ 이상 관측 처리 구조','직접 구현 f2a4e5c 및 보완 73a9977  |  P01 P02 P03 A07')
diagram(p,[('정제 서버 이벤트','최소 관측 투영'),('anomaly_observations','동일 eventId와 지문 대조'),('규칙 평가','시간창 · 지연 유예 · 정책'),('결과 저장','이상 근거 → clean 평가'),('공개 문서','범위별 집계 → health ready'),('관리자 조회','버전 · 시각 · 상태 검증')],'그림 12-1 기존 ingest에 추가된 이상 관측 처리 순서')
section(p,'1 기존 적재 경로 유지','기존 Kafka 토픽·Consumer Group·Spark 체크포인트와 clean·quarantine 저장을 유지한다. 신규 별도 Spark 앱을 추가하지 않는다. 최소 관측은 기존 파티션에서 적재하지만 상관 평가는 드라이버의 제한된 시간창에서 수행한다.')
section(p,'2 중복과 부분 실패','동일 관측 ID의 지문이 다르면 거부한다. 최소 관측은 최초 삽입만 허용해 재처리로 만료 시각을 연장하지 않는다. 결과는 규칙 버전·규칙·기준 이벤트로 만든 식별자에 대체 저장한다. 저장 중 실패하면 health를 blocked로 바꾸고 배치를 실패시켜 재시도로 복구할 수 있게 한다.')
section(p,'3 공개 일관성','여러 컬렉션 쓰기는 하나의 DB 트랜잭션이 아니다. 관리자는 조회 전후 health가 같은 ready이고 게시 시각·규칙 버전이 맞을 때만 수치를 제공한다. 무이벤트 때도 기존 ingest에서 주기적으로 재계산한다. 공개 일관성 검사가 분산 트랜잭션을 대신 보장한다는 의미는 아니다.')
table(p,['제한','현재 기준'],[['표시 기간 / 지연 유예','최근 1시간 / 300초'],['읽기 범위','앞선 상관 문맥을 포함해 최대 2시간 및 유예'],['처리 용량','관측 25000개 · 전체 포함 101개 범위 · 게시물 8MiB'],['화면 목록','감지·계정 목록 200개 · 타임라인 100개'],['오래된 게시물','기준 시각이 120초보다 오래되면 공개 보류']],[143,344])

p=page('ⅩⅢ 사전 및 사후 탐지 규칙','정책이 비어 있는 규칙은 평가하지 않는다  |  P01 P02 A07')
table(p,['관점·규칙','근거와 조건','오해 방지'],[
 ['사전 overlap','서버가 관측한 confirm 요청 구간이 겹침','브라우저 왕복 시간으로 판단하지 않음'],
 ['사전 retry','동일 시도의 후속 구매 요청이 정책 시간창 안에 존재','좌석 판매·재고 부족 후속 요청과 성공 재응답 구분'],
 ['사전 pages','동일 계정·공연·회차의 다른 pageInstanceId에서 구매 요청','다중 페이지 관측이며 공유 계정·봇 확정 아님'],
 ['사후 fast','대기열 진입부터 구매 성공까지 시간이 정책보다 짧음','서버 함수 durationMs와 구분'],
 ['사후 purchases','정책 시간창 안에 서로 다른 구매 성공 2건 이상','bookingId로 중복 제거'],
 ['사후 limit','동일 계정·공연·회차의 최근 1시간 구매 수량 한도','전체 기간 누적 구매 한도 아님'],],[94,206,187])
section(p,'1 정책 입력','overlap은 활성 여부, retry·pages·fast·purchases는 양의 유한 초, limit는 양의 정수 수량으로 설정한다. 데모나 시안의 숫자를 운영 정책으로 자동 채우지 않는다. 정책 버전과 기준값을 근거에 함께 보관한다.')
section(p,'2 집계 단위','overlap·retry 카드는 고유 예매 시도, pages·사후 신호 카드는 고유 계정 단위다. 사전 총 감지 시도는 여러 규칙에 걸려도 한 번 세고, 분 단위 차트의 신호 수는 이벤트 수다. 카드 합계와 차트 합계를 동일 단위로 비교하지 않는다.')
section(p,'3 입력 제외와 보완','폴링·로그인·일반 화면 전환과 브라우저가 보낸 판정값은 규칙 입력에서 제외한다. capture의 회차가 없을 때는 같은 시도의 유일한 서버 업무 근거로만 보완한다. 늦게 도착한 재고 실패 근거로 취소되는 신호는 이력을 삭제하지 않고 철회 상태로 정정한다.')
note(p,'이 규칙 여섯 가지는 QA 보고서의 임시 R1~R6 클릭·기기·진입 패턴 규칙과 다르다. 규칙 수가 같다는 이유로 같은 탐지 체계 또는 QA 판정 연결 완료로 취급하지 않는다.')

p=page('ⅩⅣ 판정 상태와 데이터 사전','DB 보고서의 필드 명세 구성을 참고한 관련 자료 요약  |  P03 A07 RDB 39~49쪽')
table(p,['상태','값 또는 의미','화면 해석'],[['evaluated','isAnomaly true 또는 false · evaluatedRules','해당 근거와 규칙에서 평가됨'],['pending','isAnomaly null','지연 도착 유예 중'],['unavailable','isAnomaly null','정책 미설정 또는 근거 부족'],['unsupported','isAnomaly null','지원하지 않는 이벤트'],['context_only / outside_window / future','현재 표시 평가 범위와 구분','정상으로 채우지 않음'],['retracted','기존 이상 신호 isAnomaly false','늦은 예외 근거로 철회 · 이력 유지']],[151,172,164])
section(p,'1 관련 저장 대상')
table(p,['대상','문서 단위와 주요 필드'],[['clean_events','기존 정제 이벤트에 isAnomaly · evaluationStatus · evaluatedRules · ruleVersion 추가'],['anomaly_observations','eventId별 최소 관측 · time/received · user/attempt/page · show/schedule · fingerprint · expiresAt'],['anomaly_events','규칙 버전·규칙·이벤트별 근거 · phase · threshold · observed · evidence'],['anomaly_public','all 또는 완전 일치 범위의 게시물 · contractVersion · scope · asOf · policy · counts · 목록·시계열'],['anomaly_health','ingest 상태 문서 · processing/ready/blocked · asOf · ruleVersion']],[145,342])
section(p,'2 시각과 보존 형식','관측 time은 epoch 초, public.asOf는 시간대 있는 ISO 문자열, health.asOf와 expiresAt은 BSON Date를 사용한다. 이름이 같다고 자료형을 통일하면 안 된다. observations에는 expiresAt TTL 인덱스를 선언하며 이상 이력의 자동 삭제는 별도로 구현하지 않았다.')
note(p,'false는 평가한 규칙의 관측 범위에서 비해당이라는 뜻이다. 전체 행동의 정상 보증이 아니다. 이 표는 코드의 기록 계약이며 운영 DB의 실제 validator·인덱스 적용 여부는 확인하지 않았다.')

p=page('ⅩⅤ QA 및 DB 연동 경계','팀원 보고서와 대조한 인터페이스 및 담당 경계  |  RQA RDB A01 A04 P01')
table(p,['영역','제공하거나 사용하는 자료','경계'],[['사용자 웹','예매 HTTP·업무 이벤트·requestId','브라우저 입력을 서버 사실로 신뢰하지 않음'],['관리자','허용 이벤트·공개 뷰·이상 게시 상태','읽기 전용 · QA 정답·봇 설정 접근 안 함'],['DB 파이프라인','원본·정제·집계·게시 문서','운영 계정·권한·뷰 준비는 DB 책임'],['QA','시험 계정 요청·시스템 결과 조회·정답표 채점','정답표·봇 설정은 QA 전용 DB에만 보관']],[82,220,185])
section(p,'1 QA의 05 화면과 관리자 앱','QA 보고서의 05 DB 대시보드는 시험 도구 안의 조회 기능이며, 본인의 독립 관리자 앱과 배포 단위가 다르다. QA의 격리 건수 조회는 화면용 summary에서 분리돼 있어 화면 변경이 시험 집계에 영향을 주지 않도록 유지한다.')
section(p,'2 판정 연결의 남은 계약','QA는 시험 세션별 시스템 판정과 정답표를 비교한다. 현재 이상 관측은 이벤트·시도·계정별 신호와 공개 집계를 제공한다. 두 자료를 어떤 키와 시각·버전으로 대조할지, 보류·미평가·철회를 어떻게 채점할지 합의한 읽기 계약이 필요하다. 단순히 isAnomaly 필드가 있다는 이유로 QA 실제 판정 시험이 연결되었다고 보고하지 않는다.')
section(p,'3 DB 이름과 단일 관리자 URI','DB 보고서는 원본·시스템·흐름·QA 논리 DB를 구분한다. 관리자 앱은 기본 URI의 DB에서 공개 자료를 읽으므로 서로 다른 DB에 있는 flow·network·anomaly를 동시에 조회할 수 있는지는 배포별 확인 대상이다. 코드가 임의로 다른 DB를 찾아 합치지 않는다.')
section(p,'4 참고 문서의 기준 차이','QA 보고서의 모의 판정·실제 예매 결과와 DB 보고서의 c9a8f39 스키마는 각 문서의 확인 범위다. 새 prevention·early 기능이나 정제/격리 위치 조회 계약의 불일치가 관리자 기준 브랜치에도 같은 상태인지 별도로 대조해야 한다. 보고서의 정적 명세를 운영 적용 사실로 옮겨 적지 않는다.')

p=page('ⅩⅥ 검증 체계와 예외 사례','실행 결과 수치를 만들지 않고 현재 존재하는 검사와 기대 결과를 정리  |  W06 W08 A07 P02')
table(p,['검사 영역','대표 사례','소스'],[['입장','40명 제한·5초 경계·FIFO·누적 240·재요청·만료','web/test_admission.py'],['게시판','카테고리·빈 목록·샘플 비노출','web/test_board_pages.py'],['로그인','브라우저별 누적·잠금·만료·성공 초기화','web/test_login_guard.py'],['오류','404 경로 이스케이프·500 requestId·DEBUG 미리보기','web/test_error_pages.py'],['관리자','QA import 차단·권한·조회·페이지','admin_dashboard/tests/'],['이상 관측','지연 도착·중복 구매·철회·게시 오류·입력 제외','pipeline/tests/test_anomaly.py'],['이상 화면','오래된 게시·blocked·계약 오류·실제/시안','test_admin_anomaly.py'],['공연 추가','목록·상세·요일·장르·예매 가격','web/test_poster_catalog.py · 미커밋']],[67,255,165])
section(p,'1 사용자 예외와 기대 동작')
table(p,['예외','기대 처리'],[['보안문자 5회 오답','시도 취소 · 재진입 안내 · 정답 노출 없음'],['선택 좌석 선판매 / 잔여 수량 부족','409 및 최신 재고 · 재선택 안내'],['이전 순번 / 다른 탭 / 이전 시도','STALE_REQUEST / DUPLICATE_PAGE / STALE_ATTEMPT'],['완료 요청 재전송','기존 booking 반환 · 새 구매로 집계하지 않음'],['DB 실패·근거 없음·미설정 정책','명시 상태 · 샘플 또는 정상 0으로 대체하지 않음']],[208,279])
section(p,'2 시험 수준','단위·HTTP·템플릿 검사는 계약과 처리 분기를 확인한다. 격리 통합 스크립트는 별도 Kafka·Spark·MongoDB 경로를 확인하기 위한 것이다. 브라우저 UI 검사는 실제 렌더링과 상호작용을 별도로 확인해야 하며 단위 검사 존재만으로 운영 전체 경로의 성공을 보장하지 않는다.')

p=page('ⅩⅦ 구현 결과와 발견 사항','코드 완료와 팀원 시험 결과를 별도 근거로 표시  |  RQA 25~30쪽 RDB 117~118쪽')
table(p,['항목','확인 결과','판단 범위'],[['웹 UI·입장·오류·로그인 제한','기준 커밋과 전용 검사 코드 확인','구현 반영'],['관리자 앱·콘솔·이상 화면','기준 커밋과 조회·화면 코드 확인','구현 반영'],['새 포스터 카탈로그','미커밋 파일과 연결 변경 확인','현재 작업 폴더'],['최신 전체 검사·운영 배포','이번 작성에서 실행하지 않음','통과·배포 완료 주장 없음']],[137,197,153])
section(p,'1 QA 팀의 실제 환경 결과','제공된 QA 보고서 27쪽에는 50명 진입 중 예매 확정 42명·매진 8명·오류 0건, 좌석 클릭 이벤트 441/441 도착과 전달 지연 p95 36ms가 기록돼 있다. 이는 QA 팀이 기록한 당시 시험 결과이며 본인의 이번 재측정 결과나 운영 지연 목표 달성값이 아니다.')
section(p,'2 시스템 결함 후보와 보완 범위')
table(p,['QA 보고서의 후보','현재 소스에서의 구분','후속 확인'],[['보안문자 교체 횟수 무제한','오답 5회 제한과 새로 받기 제한은 별개','계정·시도별 교체 정책 및 QA 재시험'],['취소 후 재진입 반복','전역 FIFO·입장 배치 제한은 존재','계정별 재진입 횟수·간격 정책 검토'],['일반 요청 속도 제한 없음','입장 한도와 로그인 잠금은 특정 기능','API별 허용 속도·차단 코드 계약 확정']],[143,181,163])
section(p,'3 데이터 연결의 발견 사항','DB 보고서는 관리자 단일 URI와 논리 DB별 배포 정합성, QA의 일부 조회 계약 불일치 및 운영 상태 미조회 등을 남겼다. 담당 브랜치에서 동일 현상인지 확인한 뒤 계약과 수정 주체를 정해야 한다. 이 보고서 작성으로 해당 결함이 수정된 것은 아니다.')
note(p,'QA 모의 탐지율과 본인의 이상 관측 규칙 성능은 별개다. 자동 차단, 정확도 목표 또는 전체 지연 목표의 달성을 추정하지 않았다.')

p=page('ⅩⅧ 실행과 배포','명령은 소스 문서의 재현 절차이며 이번 작성 중 실행한 기록이 아니다  |  W10 A01 P01')
section(p,'1 구성과 의존성','사용자 웹은 Django와 Pillow, 관리자 앱은 FastAPI·Uvicorn·Jinja2·PyMongo를 사용한다. 관리자 패키지는 Python 3.13 이상을 요구한다. 기존 Compose와 게이트웨이 조립을 따르며 관리자 컨테이너에 별도 공개 포트를 추가하지 않는다.')
section(p,'2 웹 검사')
p.append(('code','docker compose exec -e EVENT_PUBLISHER=mock -T web python manage.py check\ndocker compose exec -e EVENT_PUBLISHER=mock -T web python manage.py test web -v 2'))
section(p,'3 관리자 및 지정 QA 회귀')
p.append(('code',"$env:PYTHONPATH='admin_dashboard/src;qa/src'\n.venv/Scripts/python.exe -m pytest admin_dashboard/tests qa/tests/unit_tests/test_live_mongo_reader.py -q"))
section(p,'4 이상 관측 규칙 검사')
p.append(('code',"$env:PYTHONPATH='pipeline'\n.venv/Scripts/python.exe -m pytest pipeline/tests/test_anomaly.py -q"))
section(p,'5 갱신과 환경 확인','Python 코드 변경은 현재 웹 실행 방식에 맞춰 재시작하고 의존성 변경은 이미지를 다시 빌드한다. 관리자만 갱신할 때에도 기존 게이트웨이·네트워크·의존 서비스가 준비됐는지 확인한다. 이상 관측 적용에는 Spark 쓰기 대상과 관리자 읽기 대상 DB, 정책과 조회 권한의 일치가 필요하다.')
table(p,['배포 확인','확인할 내용'],[['인증','비로그인·일반 사용자 차단 · 관리자만 조회'],['DB','URI 대상·권한·공개 뷰·자료형·버전'],['실제 화면','미연결·오류·오래된 자료의 상태 표시'],['분리','QA 정답표·봇 설정·시험 상태 비노출'],['복구','부분 쓰기·재시작·체크포인트·중복 재처리']],[94,393])
note(p,'실제 자격 증명·환경 파일 값은 포함하지 않았다. 시험 명령 실행 전 해당 브랜치와 의존성을 확인하고 운영 DB를 시험 데이터로 사용하지 않는다.')

p=page('ⅩⅨ 개인 작업 이력','공통 이력과 병합은 중복 계산하지 않음  |  Git 작성자와 제목·변경 파일 대조')
table(p,['일자','커밋','주요 변경'],[
 ['11.03','f829fa8','메인 페이지 UI 개편'],['11.04','e914709','공연 탐색 UI 개선'],['11.04','5638c48','회원가입 진입 화면 골격'],['11.09','8c530f8','관리자 전용 앱 생성과 DB 연결'],['11.09','7982714','MongoDB 접속·관리자 셸 개선'],['11.09','9c27d2b','QA 연결 화면 UI 조정'],['11.10','5715739','UI 통일·게시판·입장 제한'],['11.11','6b97ded','오류 화면·로그인 제한·공통 테마'],['11.23','f2a4e5c','Spark 이상 관측·사전/사후 화면'],['11.23','73a9977','관리자 UI와 이상 관측 처리 보완'],['11.24','006324a','콘솔 메인 구성 조정'],['11.24','1ce0a53','사이드바와 헤더 정렬'],['11.24','c1a4d31','로그아웃과 상단바 고정'],['11.24','b123e82','계정·탐색 영역 세부 조정'],],[58,75,354])
section(p,'1 되돌린 변경','2ac2133과 ebee288은 각각 7bfcab6과 3dafb1d로 되돌려졌다. 최초 연결 시도를 유지 중인 완료 기능으로 세지 않고 이후 관리자 독립 앱 구성을 기준으로 기록했다.')
section(p,'2 협업 이력','98d4793·6df9c63·ee3ba72는 작성자 정보가 같지만 제목에 설호현 담당으로 명시돼 개인 직접 성과에서 제외했다. c41c234·e435513·b0703a8은 홍석환의 사용자 흐름·네트워크·DB 연결 보완 기반으로 구분했다.')
section(p,'3 현재 폴더','새 포스터 5종과 카탈로그·요일·장르 연결 변경이 추가돼 있다. 아직 커밋 해시가 없는 상태이므로 위 확정 이력 표와 별도 관리한다.')

p=page('ⅩⅩ 한계와 후속 과제','구현 결과를 운영 가능한 서비스로 이어가기 위한 확인 항목')
section(p,'1 현재 한계','예매·대기열·로그인 실패 제한은 프로세스 메모리 기반이며 재시작 시 초기화된다. 전역 데모 재고는 공연·회차별 원장과 다르다. 회원가입·게시판의 실제 저장과 결제는 미연결이다. 관리자에는 읽기 경계와 상한이 있고 이상 관측은 서버가 수집한 근거에 한정된다.')
table(p,['우선순위','과제','완료 판단 기준'],[
 ['높음','최신 웹·관리자·이상 관측 회귀','커밋별 검사 로그와 실패·제한 기록'],
 ['높음','QA 시스템 판정 읽기 계약','시도·세션 키, 보류·철회, 버전·시간 의미 합의'],
 ['높음','DB와 관리자 동시 조회','flow·network·anomaly가 권한 있는 경로로 조회됨'],
 ['높음','반복 행동 제한 정책','교체·재진입·API 속도 정책과 실제 QA 재시험'],
 ['중간','공연·회차별 영속 재고','조건부 원자 갱신·중복 확정·다중 프로세스 시험'],
 ['중간','실제 회원가입·게시판','영속 저장·소유권·권한·검색 검증'],
 ['중간','지표 시간창과 갱신','1시간/12시간 표현·수동/자동·늦은 응답 처리 통일'],
 ['중간','이상 관측 규모와 보존','상한 초과·장시간 부하·복구·이력 보존 기간 검증'],
 ['중간','미커밋 공연 연결 검토','요일·장르·정적 자원·데모 재고 영향 검증 후 이력화'],],[57,173,257])
section(p,'2 실제 환경 수용 확인','관리자 로그인 후 실제 게시와 시안이 구분되는지, 실패 시 정상 수치로 보이지 않는지 확인한다. 웹 예매 결과와 서버 이벤트·저장 문서·화면 근거를 같은 식별자로 대조한다. 성능·정확도는 합의한 입력 규모와 환경에서 측정한다.')
section(p,'3 인수인계 결과','담당 코드와 주요 변경 커밋, 요청 계약, 상태 정의, 자료형과 표시 단위 및 연동 선행 조건을 이 보고서에 묶었다. 새로운 팀원은 다음 근거 목록과 확인표를 기준으로 코드와 시험 결과를 이어 확인할 수 있다.')

# The appendix includes file and symbol locations resolved from immutable branch snapshots.
sources=[
 ('W01','develop','web/views.py',['page','action','captcha','events']),
 ('W02','develop','web/services.py',['MockRepository']),
 ('W03','develop','docs/booking-admission.md',[]),
 ('W04','develop','templates/page.html',[]),
 ('W05','develop','web/board_views.py',['board_page']),
 ('W06','develop','web/test_admission.py',['AdmissionTests']),
 ('W07','develop','web/login_guard.py',['LoginGuard']),
 ('W08','develop','web/error_views.py',['error_code','server_error']),
 ('W09','develop','web/events.py',['build_event','emit']),
 ('W10','develop','README.md',[]),
 ('A01','admin_dashboard','admin_dashboard/README.md',[]),
 ('A02','admin_dashboard','admin_dashboard/src/ticket_guard_admin/app.py',['create_admin_dashboard_app']),
 ('A03','admin_dashboard','admin_dashboard/src/ticket_guard_admin/mongo_reader.py',['AdminMongoReader','build_dashboard']),
 ('A04','admin_dashboard','admin_dashboard/src/ticket_guard_admin/user_flow/contracts.py',['scope_key','validate']),
 ('A05','admin_dashboard','admin_dashboard/src/ticket_guard_admin/network_status/reader.py',['validate','read_network']),
 ('A06','admin_dashboard','static/console-account.js',[]),
 ('A07','admin_dashboard','admin_dashboard/src/ticket_guard_admin/anomaly/reader.py',['read_anomaly']),
 ('P01','admin_dashboard','pipeline/docs/anomaly.md',[]),
 ('P02','admin_dashboard','pipeline/anomaly/rules.py',['Policy','evaluate']),
 ('P03','admin_dashboard','pipeline/anomaly/store.py',['observe','publication','refresh']),
]
source_rows=[]
for sid,branch,path,symbols in sources:
    text=subprocess.check_output(['git','show',f'refs/heads/{branch}:{path}'],cwd=ROOT).decode('utf-8')
    hits=[]
    for sym in symbols:
        found=next((i for i,line in enumerate(text.splitlines(),1) if re.match(r'\s*(?:def|class)\s+'+re.escape(sym)+r'\b',line)),None)
        if found: hits.append(f'{sym} L{found}')
    source_rows.append([sid,branch,path,', '.join(hits) or '문서 또는 템플릿 전체'])

p=page('붙임 1 소스 근거 목록','코드 위치는 보고서 작성 때 확인한 두 기준 브랜치의 스냅샷을 사용했다.')
table(p,['ID','파일과 주요 위치'],[[sid,f'{branch} / {path}\n{loc}'] for sid,branch,path,loc in source_rows[:10]],[38,449])
section(p,'사용자 웹 보조 검사','web/test_board_pages.py, web/test_error_pages.py, web/test_login_guard.py는 각 화면·권한의 전용 검사다. 본문은 검사 코드의 기대 동작을 설명하며 이번 실행 통과 수치를 제공하지 않는다.')
p=page('붙임 1 소스 근거 목록 계속','관리자·이상 관측 자료  |  admin_dashboard b123e82 기준')
table(p,['ID','파일과 주요 위치'],[[sid,f'{branch} / {path}\n{loc}'] for sid,branch,path,loc in source_rows[10:]],[38,449])
note(p,'L은 해당 브랜치 스냅샷의 줄 번호다. 작업 폴더는 이후 변경될 수 있으므로 기준 커밋과 함께 대조한다. 파이프라인 규칙은 본인의 추가 범위이며 기반 ingest 전체의 단독 구현을 뜻하지 않는다.')

p=page('붙임 2 용어와 인수인계 확인표','참고 보고서와 최신 작업 폴더의 확인 범위를 함께 기록한다.')
table(p,['용어','뜻'],[['예매 시도','한 번의 예매 진행 · bookingAttemptId로 구분'],['페이지 인스턴스','예매 요청을 보낸 페이지 · pageInstanceId'],['브라우저 세션','공개 흐름 지표의 countingUnit · 계정 수와 다름'],['공개 문서·뷰','관리자 조회용 계약 · 내부 원본 전체와 다름'],['멱등 처리','같은 입력을 재처리해도 같은 식별자로 결과를 유지'],['미관측','자료가 없어 확인 불가 · 0 또는 정상과 구분'],['보류·철회','근거 대기 상태 / 기존 신호를 늦은 근거로 정정'],['시안','고정 샘플 화면 · 실제 운영 수치로 사용하지 않음']],[105,382])
section(p,'1 연동 담당 확인표')
table(p,['협업 담당','확인할 내용'],[['웹','회원가입·게시판 저장, 반복 행동 제한, 공유 상태·재고'],['DB','논리 DB 연결, 읽기 권한, 공개 뷰와 버전, 운영 정책'],['QA','시스템 판정 읽기 계약, 모의/실제 분리, 최신 회귀 실행'],['관리자','단위·결측·오류 표시, 범위와 갱신, 인증 회귀']],[76,411])
section(p,'2 참고 자료','RQA TicketGuard_QA구현결과보고_전체.pdf · 32쪽. 구현 결과의 구성과 설명 방식, 실제 예매 결과 27쪽, 발견 사항 28쪽과 후속 조건 29~30쪽을 참고했다. 모의 탐지 수치를 본인 결과로 사용하지 않았다.')
para(p,'RDB ticketguard-mongodb-design-dictionary.pdf · 122쪽 · db c9a8f39. 39~49쪽의 관련 anomaly 명세와 107~110쪽 공개 뷰, 117~118쪽 미확인 사항을 대조했다. 운영 DB 실측·본인 브랜치 적용을 의미하지 않는다.')
para(p,'L01 현재 develop 작업 폴더의 web/poster_catalog.py, web/test_poster_catalog.py, static/images의 새 이미지 5개와 templates/page.html·web/services.py·web/views.py 변경. 기준 커밋 이후 미커밋 자료로 별도 분류했다.')
note(p,'본 보고서 작성에서는 애플리케이션 소스·DB·환경 설정을 변경하지 않았다. 원격 fetch·배포·커밋·푸시 및 애플리케이션 검사 재실행도 수행하지 않았다. PDF는 렌더링해 한글과 표·페이지 배치를 검수했다.')

styles={
 'title':ParagraphStyle('title',fontName='KRB',fontSize=21,leading=29,textColor=NAVY,spaceAfter=13,wordWrap='CJK'),
 'sub':ParagraphStyle('sub',fontName='KR',fontSize=8.5,leading=13,textColor=GRAY,spaceAfter=16,wordWrap='CJK'),
 'h':ParagraphStyle('h',fontName='KRB',fontSize=11,leading=17,textColor=NAVY,spaceBefore=13,spaceAfter=5,keepWithNext=True,wordWrap='CJK'),
 'p':ParagraphStyle('p',fontName='KR',fontSize=9.5,leading=16,textColor=colors.HexColor('#253246'),spaceAfter=10,wordWrap='CJK'),
 'cell':ParagraphStyle('cell',fontName='KR',fontSize=8.2,leading=12.5,wordWrap='CJK',textColor=colors.HexColor('#253246')),
 'th':ParagraphStyle('th',fontName='KRB',fontSize=8.4,leading=12.5,wordWrap='CJK',textColor=colors.white),
 'note':ParagraphStyle('note',fontName='KR',fontSize=8.3,leading=13.4,textColor=GRAY,wordWrap='CJK',spaceBefore=8,spaceAfter=9),
 'caption':ParagraphStyle('caption',fontName='KR',fontSize=8.1,leading=12,textColor=GRAY,spaceAfter=12,wordWrap='CJK'),
 'code':ParagraphStyle('code',fontName='KR',fontSize=8.1,leading=13.5,textColor=NAVY,wordWrap='CJK',backColor=PALE,borderPadding=9,spaceBefore=5,spaceAfter=10),
}
ROMANS=str.maketrans({'Ⅰ':'I','Ⅱ':'II','Ⅲ':'III','Ⅳ':'IV','Ⅴ':'V','Ⅵ':'VI','Ⅶ':'VII','Ⅷ':'VIII','Ⅸ':'IX','Ⅹ':'X','Ⅺ':'XI','Ⅻ':'XII'})
def safe(text): return escape(str(text).translate(ROMANS)).replace('\n','<br/>')
def make_diagram(labels):
    count=len(labels); cols=min(3,count); rows=(count+cols-1)//cols
    width=487; boxw=(width-32*(cols-1))/cols; boxh=48; step=68
    d=Drawing(width,rows*step+4)
    centers=[]
    for i,(title,detail) in enumerate(labels):
        row,col=divmod(i,cols)
        if row%2: col=cols-1-col
        x=col*(boxw+32); y=(rows-1-row)*step+10
        d.add(Rect(x,y,boxw,boxh,rx=6,ry=6,fillColor=PALE,strokeColor=colors.HexColor('#BCD0F0'),strokeWidth=.8))
        d.add(String(x+9,y+29,title,fontName='KRB',fontSize=9.5,fillColor=NAVY))
        d.add(String(x+9,y+12,detail,fontName='KR',fontSize=7.3,fillColor=GRAY))
        centers.append((x,y,row))
    for i in range(count-1):
        x,y,row=centers[i]; nx,ny,nrow=centers[i+1]
        if row==nrow:
            right=nx>x; start=x+boxw+3 if right else x-3; end=nx-5 if right else nx+boxw+5; yy=y+24
            d.add(Line(start,yy,end,yy,strokeColor=BLUE,strokeWidth=1))
            sign=1 if right else -1
            d.add(Polygon([end,yy,end-5*sign,yy+3,end-5*sign,yy-3],fillColor=BLUE,strokeColor=BLUE))
        else:
            xx=x+boxw/2; top=y-2; end=ny+boxh+3
            d.add(Line(xx,top,xx,end,strokeColor=BLUE,strokeWidth=1))
            d.add(Polygon([xx,end,xx-3,end+5,xx+3,end+5],fillColor=BLUE,strokeColor=BLUE))
    return d

story=[]; html_pages=[]
for index,blocks in enumerate(pages):
    if index: story.append(PageBreak())
    parts=[]
    for kind,value in blocks:
        if kind in ('title','sub','h','p','note','code'):
            story.append(Paragraph(safe(value),styles[kind]))
            tag={'title':'h1','sub':'p class="sub"','h':'h2','p':'p','note':'aside','code':'pre'}[kind]
            endtag=tag.split()[0]
            parts.append(f'<{tag}>{safe(value)}</{endtag}>')
        elif kind=='table':
            heads,body,widths=value
            if widths is None: widths=[487/len(heads)]*len(heads)
            data=[[Paragraph(safe(c),styles['th']) for c in heads]]+[[Paragraph(safe(c),styles['cell']) for c in row] for row in body]
            t=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT')
            padding=5 if index==1 else 6
            t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),NAVY),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#F2F6FC')]),('GRID',(0,0),(-1,-1),.45,colors.HexColor('#D9D9D9')),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),padding),('BOTTOMPADDING',(0,0),(-1,-1),padding)]))
            story.extend([Spacer(1,4),t,Spacer(1,8)])
            parts.append('<table><thead><tr>'+''.join('<th>'+safe(c)+'</th>' for c in heads)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+safe(c)+'</td>' for c in row)+'</tr>' for row in body)+'</tbody></table>')
        elif kind=='diagram':
            labels,caption=value
            story.extend([Spacer(1,6),make_diagram(labels),Paragraph(safe(caption),styles['caption'])])
            parts.append('<div class="diagram">'+''.join('<div><b>'+safe(a)+'</b><small>'+safe(b)+'</small></div>' for a,b in labels)+'</div><aside>'+safe(caption)+'</aside>')
        elif kind=='gallery':
            from PIL import Image as PILImage
            thumbs=[]
            for path in value:
                thumb=QA/(path.stem+'-report.jpg')
                with PILImage.open(path) as source_image:
                    source_image.convert('RGB').resize((420,630),PILImage.Resampling.LANCZOS).save(thumb,quality=90,optimize=True)
                thumbs.append(thumb)
            images=[Image(str(path),width=84,height=126) for path in thumbs]
            t=Table([images],colWidths=[97.4]*5,hAlign='LEFT')
            t.setStyle(TableStyle([('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),8)]))
            story.extend([Spacer(1,6),t])
            import base64
            parts.append('<div class="gallery">'+''.join('<img alt="공연 포스터" src="data:image/jpeg;base64,'+base64.b64encode(path.read_bytes()).decode()+'">' for path in thumbs)+'</div>')
    html_pages.append('<section>'+''.join(parts)+'</section>')

pdf=OUT/'TicketGuard_웹및관리자대시보드_구현결과보고서.pdf'
class ReportDoc(SimpleDocTemplate):
    def afterFlowable(self,flowable):
        if isinstance(flowable,Paragraph) and flowable.style.name=='title':
            self.canv.bookmarkPage('section-'+str(self.page))
            self.canv.addOutlineEntry(flowable.getPlainText(),'section-'+str(self.page),0,False)
def paint(canvas,doc):
    canvas.setFont('KR',7.5); canvas.setFillColor(GRAY)
    canvas.drawString(54,A4[1]-26,'TicketGuard  |  예매 웹 및 관리자 대시보드')
    canvas.drawRightString(A4[0]-54,A4[1]-26,'구현 결과 보고서')
    canvas.setStrokeColor(colors.HexColor('#D9E2EE'));canvas.setLineWidth(.4)
    canvas.line(54,A4[1]-34,A4[0]-54,A4[1]-34)
    canvas.drawString(54,27,'류지예  |  2026.11.24  |  develop · admin_dashboard')
    canvas.drawRightString(A4[0]-54,27,str(doc.page))
doc=ReportDoc(str(pdf),pagesize=A4,leftMargin=54,rightMargin=54,topMargin=52,bottomMargin=48,title='TicketGuard 예매 웹 및 관리자 대시보드 구현 결과 보고서',author='류지예')
doc.build(story,onFirstPage=paint,onLaterPages=paint)
css='''*{box-sizing:border-box}body{background:#edf1f6;color:#253246;font:15px/1.85 "Malgun Gothic",sans-serif;margin:0}main{max-width:960px;margin:30px auto}section{background:#fff;padding:54px 60px;margin-bottom:24px;box-shadow:0 2px 12px #16283b12}h1{color:#18344e;font-size:30px;line-height:1.45;margin:0 0 16px}h2{color:#18344e;font-size:19px;margin:26px 0 9px}.sub,aside{font-size:13px;color:#607083}p{margin:0 0 16px}aside{padding:12px;background:#eef4fd;margin:12px 0}table{width:100%;border-collapse:collapse;margin:18px 0;font-size:13px}td,th{padding:10px;border:1px solid #d9d9d9;text-align:left;vertical-align:middle;overflow-wrap:anywhere}th{background:#18344e;color:white}tbody tr:nth-child(even){background:#f2f6fc}pre{font:13px/1.7 "Malgun Gothic",sans-serif;background:#eef4fd;padding:14px;white-space:pre-wrap;overflow-wrap:anywhere}.diagram{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:22px 0}.diagram>div{background:#eef4fd;border:1px solid #bcd0f0;border-radius:8px;padding:14px}.diagram small{display:block;color:#607083}.gallery{display:flex;gap:10px}.gallery img{width:18%;object-fit:contain}@media print{body{background:white}main{max-width:none;margin:0}section{padding:0;box-shadow:none;break-after:page}section:last-child{break-after:auto}h2{break-after:avoid}tr{break-inside:avoid}}@media(max-width:640px){section{padding:24px}main{margin:10px}.diagram{grid-template-columns:1fr}table{font-size:11px}td,th{padding:6px}}'''
(OUT/'TicketGuard_웹및관리자대시보드_구현결과보고서.html').write_text('<!doctype html><html lang="ko"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>TicketGuard 예매 웹 및 관리자 대시보드 구현 결과 보고서</title><style>'+css+'</style><main>'+''.join(html_pages)+'</main></html>',encoding='utf-8')
(QA/'content.json').write_text(json.dumps(pages,ensure_ascii=False,indent=2,default=str),encoding='utf-8')
reader=PdfReader(str(pdf))
manifest=[]
for n,pg in enumerate(reader.pages,1):
    text=pg.extract_text() or ''
    manifest.append({'page':n,'chars':len(text),'start':text[:110]})
print(json.dumps(manifest,ensure_ascii=False,indent=2))
print('TOTAL',len(reader.pages))

