import fs from 'node:fs/promises';
import {FileBlob,PresentationFile} from 'file:///C:/Users/Playdata/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
import {finalizePresentation} from 'file:///C:/Users/Playdata/.codex/plugins/cache/openai-primary-runtime/presentations/26.1123.11515/skills/presentations/container_tools/artifact_tool_utils.mjs';
const dir='C:/workspace/Ticket_Guard/output/presentation/build/final15/visual';
const p=await PresentationFile.importPptx(await FileBlob.load(dir+'/candidate.pptx'));
for(const n of [6,7,9,11,12,14,18,20]){const blob=await p.export({slide:p.slides.items[n-1],format:'png',scale:1});await fs.writeFile(dir+`/final-${n}.png`,new Uint8Array(await blob.arrayBuffer()));}
const skill='C:/Users/Playdata/.codex/plugins/cache/openai-primary-runtime/presentations/26.1123.11515/skills/presentations';
const r=await finalizePresentation({workspaceDir:'C:/workspace/Ticket_Guard/output/presentation',candidatePath:dir+'/candidate.pptx',finalPath:'C:/workspace/Ticket_Guard/output/presentation/final15_화면수정본/TicketGuard_최종_v5_화면수정_15분발표.pptx',pythonExecutable:'C:/Users/Playdata/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe',integrityValidatorPath:skill+'/container_tools/inspect_presentation_package_integrity.py',layoutValidatorPath:skill+'/container_tools/inspect_presentation_layout_geometry.py',layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-heading-fit','--require-native-table-slide','7','--require-native-table-slide','18'],explicitTotalSlideCount:22,requiredNativeTableOwnerSlides:[7,18],materializeLiteralChartWorkbooks:false,verifyArtifactToolImport:true,receiptPath:dir+'/validation.json'});
console.log(JSON.stringify({file:r.finalPath,integrity:r.packageIntegrity.status,layout:r.presentationLayout.findingCount}));

