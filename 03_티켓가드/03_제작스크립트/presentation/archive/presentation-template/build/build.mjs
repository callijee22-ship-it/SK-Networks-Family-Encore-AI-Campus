import fs from 'node:fs/promises';
import {Presentation,PresentationFile} from 'file:///C:/Users/Playdata/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
import {finalizePresentation} from 'file:///C:/Users/Playdata/.codex/plugins/cache/openai-primary-runtime/presentations/26.1123.11515/skills/presentations/container_tools/artifact_tool_utils.mjs';
const root='C:/workspace/Ticket_Guard/output/presentation-template';
const skill='C:/Users/Playdata/.codex/plugins/cache/openai-primary-runtime/presentations/26.1123.11515/skills/presentations';
await fs.mkdir(root+'/deliverables',{recursive:true});
const p=Presentation.create({slideSize:{width:1280,height:720}});
const data=[
 ['TicketGuard','서론',20,'cover','발표자료 템플릿','[프로젝트를 소개하는 한 문장]','[발표자]  ·  [발표일]'],
 ['프로젝트 시작 배경','서론',45,'split','[문제 상황을 한 문장으로 입력]','기획 이유\n[어떤 문제가 있었는가]','구현 목표\n[무엇을 확인하고자 했는가]'],
 ['구현 범위와 팀 역할','서론',55,'split','[직접 만든 기술과 데이터를 설명]','구현 범위\n[웹 · 수집 · 분석 · 운영 조회]','팀 역할\n[담당자와 구현 영역 입력]'],
 ['전체 파이프라인과 아키텍처','과정',60,'wide','[전체 흐름에서 전달할 핵심 문장]','[전체 아키텍처 삽입]','예매 웹 → Kafka → Spark → DB · 대시보드'],
 ['수집 데이터와 이벤트 연결','과정',45,'split','[어떤 데이터를 왜 수집했는가]','[이벤트 구조 또는 데이터 예시 삽입]','[식별 기준과 연결 방식 입력]'],
 ['Kafka와 원본 수집','과정',45,'split','[원본 보관과 분석 경로의 역할]','[수집 · 소비 흐름도 삽입]','[구현 의도와 확인 결과 입력]'],
 ['Spark 처리와 Delta 구성','과정',60,'wide','[처리 과정에서 만든 기능을 한 문장으로]','[Kafka → Spark → DB · 대시보드 도식 삽입]','[Delta 적용 범위 · 처리 단계는 최신 자료로 입력]'],
 ['DB 구조와 저장 설계','과정',45,'db','DB 자료 추가 예정','[ERD · 컬렉션 관계도 삽입 영역]','[DB 역할 · 저장 기준 · 조회 연결 설명 추가]'],
 ['관리자 대시보드','과정',45,'split','[관리자가 어떤 결과를 확인할 수 있는가]','[관리자 화면 캡처 삽입]','[주요 지표와 조회 기능 입력]'],
 ['이상 탐지와 대응 결과','과정',55,'split','[탐지 기준과 실제 결과를 연결]','[탐지 근거 · 처리 흐름 삽입]','[탐지 결과 · 조치 화면 삽입]'],
 ['QA 봇과 매크로봇의 이동','과정',45,'wide','[같은 예매 경로에서 행동 차이를 설명]','[정상 · 매크로 이동 경로 삽입]','[행동 패턴별 차이와 확인 결과 입력]'],
 ['QA 구조와 검증 기준','과정',45,'split','[결과를 어떤 기준으로 검증했는가]','[QA 구조도 삽입]','[시험 조건 · 판정 기준 · 결과 입력]'],
 ['지연 이벤트 처리','과정',45,'split','[늦게 도착한 이벤트를 다룬 방식]','[도착 순서 · 처리 흐름 삽입]','[처리 전후 결과 또는 근거 입력]'],
 ['장애 복구와 재처리','과정',45,'split','[실패 구간에서 복구한 과정과 결과]','[장애 지점 · 복구 흐름 삽입]','[재처리 전후 확인 결과 입력]'],
 ['Delta 튜닝 전후 비교','과정',50,'split','[비교로 확인할 핵심 변화]','[동일 지표의 전후 그래프 삽입]','[조건 · 단위 · 설정 · 결과 입력]'],
 ['구현 결과와 확인한 가치','과정',45,'split','[무엇을 만들었고 무엇을 확인했는가]','[핵심 결과 그래프 또는 화면 삽입]','[확인 결과 2~3개 입력]'],
 ['한계와 확장 방향','마무리',60,'split','[프로젝트의 가치를 한 문장으로 마무리]','현재 한계\n[검증 범위와 남은 과제]','확장 방향\n[다음에 연결할 기능과 서비스]'],
];
function shape(s,g,x,y,w,h,fill='none',stroke='none',sw=0){return s.shapes.add({geometry:g,position:{left:x,top:y,width:w,height:h},fill,line:{fill:stroke,width:sw},...(g==='roundRect'?{borderRadius:22}:{})});}
function text(s,t,x,y,w,h,size=25,color='#16171E',bold=false,center=false){const q=shape(s,'textbox',x,y,w,h);q.text=t;q.text.insets=0;q.text.style={typeface:'Malgun Gothic',fontSize:size,color,bold,lineSpacing:1.18,alignment:center?'center':'left',verticalAlignment:'middle'};q.text.verticalAlignment='middle';return q;}
function slot(s,t,x,y,w,h){shape(s,'rect',x,y,w,h,'#FAF9FE','#D8D7E5',1);text(s,t,x+22,y+16,w-44,h-32,24,'#777386',false,true);}
for(let i=0;i<data.length;i++){
 const [title,section,sec,layout,lead,a,b]=data[i];const s=p.slides.add();s.background.fill='#B4AFF6';
 shape(s,'roundRect',28,42,1224,650,'#FFFFFF','#16171E',2);
 for(const x of [110,1154]){shape(s,'ellipse',x-5,57,26,26,'#F7F7FB','#16171E',2);shape(s,'roundRect',x,10,16,64,'#16171E');shape(s,'roundRect',x+4,12,8,58,'#DBDCEC');}
 text(s,section,78,92,1000,26,16,'#7162D9',true);text(s,title,78,128,1120,66,36,'#16171E',true);shape(s,'rect',78,205,1120,2,'#D8D7E5');
 text(s,'TicketGuard',78,650,800,22,15,'#5A5C6B');text(s,String(i+1).padStart(2,'0'),1130,646,65,28,20,'#7162D9',true);
 if(layout==='cover'){text(s,lead,82,264,1070,75,46,'#7162D9',true);text(s,a,84,380,1060,80,31,'#777386');text(s,b,84,560,1000,40,25,'#5A5C6B');}
 else {text(s,lead,80,231,1120,55,28,layout==='db'?'#7162D9':'#777386',layout==='db');
 if(layout==='wide'||layout==='db'){slot(s,a,80,316,1120,232);text(s,b,82,573,1115,50,23,'#777386');}
 else {slot(s,a,80,316,536,272);slot(s,b,664,316,536,272);}}
 s.speakerNotes.text=`권장 시간: ${sec}초\n구간: ${section}\n${title}\n\n작성 안내: ${lead}\n${a}\n${b}\n\n템플릿의 대괄호 문구를 최종 자료로 교체하세요. 실제 수치와 결과는 입력하지 않았습니다. DB 설명과 ERD는 추후 추가합니다.\n출처: 2026-11-26 대화 「발표자료 시안 3가지 만들기」에서 사용자가 지정한 서론 → 과정 → 마무리 흐름.\n${i===10||i===11?'README 2.10~2.11 담당자 수정본 확인 후 반영.\n':''}전체: 설명 13분 30초, 전환 여유 1분 30초, 총 15분.`;
 const png=await p.export({slide:s,format:'png',scale:1.5});await fs.writeFile(root+`/build/slide-${String(i+1).padStart(2,'0')}.png`,new Uint8Array(await png.arrayBuffer()));
}
await (await PresentationFile.exportPptx(p)).save(root+'/build/candidate.pptx');
const result=await finalizePresentation({workspaceDir:root,candidatePath:root+'/build/candidate.pptx',finalPath:root+'/deliverables/TicketGuard_template.pptx',pythonExecutable:'C:/Users/Playdata/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe',integrityValidatorPath:skill+'/container_tools/inspect_presentation_package_integrity.py',layoutValidatorPath:skill+'/container_tools/inspect_presentation_layout_geometry.py',layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-heading-fit'],explicitTotalSlideCount:17,fontPolicy:{basis:'design',families:['Malgun Gothic']},verifyArtifactToolImport:true,receiptPath:root+'/build/validation.json'});
await fs.writeFile(root+'/build/slides.json',JSON.stringify(data,null,2));
let md='# TicketGuard 발표 템플릿 사용 안내\n\n2026-11-26에 합의한 흐름을 바탕으로 만든 17장 템플릿입니다. DB 자료와 실제 결과는 추후 입력합니다.\n\n- 서론 1~3장: 2분\n- 과정 4~16장: 10분 30초\n- 마무리 17장: 1분\n- 화면 전환 여유: 1분 30초\n- 합계: 15분\n\n| 장 | 주제 | 권장 시간 |\n|---|---|---|\n';data.forEach((d,i)=>md+=`| ${i+1} | ${d[0]} | ${d[2]}초 |\n`);md+='\n대괄호 안내 문구를 최종 자료로 바꾸세요. 각 장의 발표자 노트에 자료 작성 안내와 권장 시간이 있습니다. 8장은 DB 구조와 저장 설계를 위한 빈 공간입니다. 아키텍처·그래프·화면 영역에는 최신 자료를 삽입하세요. 튜닝 비교에는 측정 조건과 단위를 함께 적으세요. QA 부분은 README 2.10~2.11 담당자 수정본을 확인한 후 채우세요.\n\n기존 발표자료·대본은 덮어쓰지 않았습니다.\n';await fs.writeFile(root+'/deliverables/템플릿_사용안내.md',md,'utf8');
console.log(JSON.stringify({result,totalSeconds:data.reduce((n,d)=>n+d[2],0)}));
