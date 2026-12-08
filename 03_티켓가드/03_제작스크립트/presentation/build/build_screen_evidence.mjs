import fs from 'node:fs/promises';
import {Presentation,PresentationFile} from 'file:///C:/Users/Playdata/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const root='C:/workspace/Ticket_Guard/output/presentation';
const p=Presentation.create({slideSize:{width:1280,height:720}});const meta={};
function tx(s,v,x,y,w,h,size=25,color='#201D33',bold=false){const sh=s.shapes.add({geometry:'textbox',position:{left:x,top:y,width:w,height:h},fill:'none',line:{fill:'none',width:0}});sh.text=v;sh.text.insets=0;sh.text.style={typeface:'Malgun Gothic',fontSize:size,color,bold,verticalAlignment:'middle'};return sh;}
function rule(s,x,y,w,color='#DCD6E8',h=1){s.shapes.add({geometry:'rect',position:{left:x,top:y,width:w,height:h},fill:color,line:{fill:'none',width:0}});}
function page(n,title,section,note,source){const s=p.slides.add();s.background.fill='#FAF9FC';s.shapes.add({geometry:'rect',position:{left:0,top:0,width:1280,height:720},fill:'#FAF9FC',line:{fill:'none',width:0}});tx(s,'TICKETGUARD',64,35,270,28,19,'#7552D9',true);tx(s,section,380,35,780,28,18,'#655F77');tx(s,String(n),1160,35,56,28,19,'#655F77');rule(s,64,81,1152);tx(s,title,72,112,1136,86,40,'#201D33',true);rule(s,72,683,1136);meta[n]={generatedIndex:p.slides.items.length,title,note,source};return s;}
async function pic(s,name,x,y,w,h){s.images.add({blob:new Uint8Array(await fs.readFile(root+'/'+name)),contentType:'image/png',fit:'contain',position:{left:x,top:y,width:w,height:h},alt:'원본 자료에서 추출: '+name});}
let s=page(6,'원본 배포 구조도: 예매·분석·QA는 이렇게 연결됩니다','과정 · 자료에 수록된 AWS 구조','이것은 QA 인프라 해설서 14쪽의 원본 배포 구조입니다. 사용자는 Nginx 공통 입구로 들어옵니다. 서버 안에 예매 웹, QA 화면, Kafka와 Spark 및 MongoDB가 배치되어 있습니다. QA DB는 시스템 DB와 구분하며 팀원은 별도 연결로 접근합니다. 문서에 기록된 구조이며 현재 AWS 실행 상태를 실시간 조회한 것은 아닙니다.','Drive_TicketGuard_QA인프라해설서.pdf 14쪽 [그림 7-1]');
await pic(s,'build/source-aws-architecture-original.png',78,220,1120,405);tx(s,'원본 문서의 구조도 · 현재 서버 실행 상태를 직접 조회한 화면과 구분',72,640,1136,30,19,'#655F77');
s=page(10,'실제 실행 화면에는, 실패와 건너뛴 이유도 남습니다','과정 · 실제 환경 QA 결과 캡처','이 캡처는 QA 및 매크로 봇 설명서 36쪽의 실제 환경 시험 결과입니다. 최종 FAIL이며 좌석 동시성은 통과했고 부하 시험이 실패했습니다. 당시 연속 요청 30건 중 차단 0건이었습니다. 판정 정확도와 탐지 회귀, 집계 지연은 연결 미충족으로 건너뛰었습니다. 화면 오른쪽에 실패한 합격 기준 없음이라고 나와도 아래 Suite 자체 검증 실패가 전체 FAIL 원인입니다. 이 실행 당시 결과이며 최신 코드 상태와 같다고 단정하지 않습니다.','Drive_TicketGuard_QA 및 매크로 봇.pdf 36쪽 [그림 8-6], run-20261124-003145-f7ac');
await pic(s,'build/source-qa-p36-1.png',64,214,835,465);
tx(s,'FAIL의 실제 원인',928,229,285,42,28,'#7552D9',true);tx(s,'부하 시험 실패\n연속 요청 30건 중\n차단 0건',928,288,285,124,25);
tx(s,'건너뜀도 근거로 표시',928,443,285,60,27,'#087C76',true);tx(s,'당시 연결되지 않은\n판정·집계 항목은\n성공으로 계산하지 않음',928,515,285,110,24);
tx(s,'설명서의 과거 Live 실행 캡처 · 최신 실행 결과와 구분 · 세부 화면은 확대해 확인',72,686,1136,26,17,'#655F77');
s=page(21,'원본 파이프라인 구조도 — 세부 연결 확인용','부록 · 팀 자료 원본','이 그림은 2026-11-24 db/c9a8f39 기준 파이프라인 설계서의 원본 도식입니다. 전체 입력과 Kafka 병렬 소비, 종류별 원본 보관, 정제·흐름·네트워크, 결과 공개와 조회를 보여줍니다. 원본 자료의 flow 원본 대조 설명은 최신 main에서 실시간 경로에서 분리됐습니다. 이 차이를 알리고 세부 연결을 설명할 때 확대합니다. 원본의 설계와 현재 실행 상태를 동일시하지 않습니다.','Drive_kakfa-spark 파이프라인.pdf 6쪽 / Drive_kafka-spark 파이프라인.png; 최신 pipeline/docs/user_flow.md 대조');
await pic(s,'sources/Drive_kafka-spark 파이프라인.png',72,205,1136,410);tx(s,'2026-11-24 원본 설계 · 최신 flow는 실시간 원본 대조를 분리함 · 작은 글씨는 확대 확인',72,635,1136,40,18,'#655F77');
s=page(22,'봇 관리 화면도 구현돼 있습니다','부록 · 설명서에 삽입된 화면 캡처','QA 및 매크로 봇 설명서 38쪽의 봇 프로필 원본 캡처입니다. 왼쪽에서 봇 유형을 선택하고 오른쪽에서 행동과 시험 조건을 확인합니다. 이 화면의 100%, 80% 등의 최근 결과는 실행 환경과 조건을 함께 확인하지 않은 상태에서 실제 운영 탐지 성능으로 인용하지 않습니다. 앞선 36쪽 Live 실패 캡처와도 서로 다른 화면입니다.','Drive_TicketGuard_QA 및 매크로 봇.pdf 38쪽 [그림 8-10]');
await pic(s,'build/source-qa-p38-1.png',74,205,1130,418);tx(s,'원본 UI 캡처 · 화면의 비율을 실제 운영 탐지 성능으로 인용하지 않음 · 실행 환경·조건 확인 필요',72,637,1136,40,18,'#655F77');
await (await PresentationFile.exportPptx(p)).save(root+'/build/screen-evidence-slides.pptx');await fs.writeFile(root+'/build/screen-evidence-meta.json',JSON.stringify(meta,null,2));console.log('Built 4 source-image slides.');
