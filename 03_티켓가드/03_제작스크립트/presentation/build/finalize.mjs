import fs from 'node:fs/promises';
import {finalizePresentation} from 'file:///C:/Users/Playdata/.codex/plugins/cache/openai-primary-runtime/presentations/26.1123.11515/skills/presentations/container_tools/artifact_tool_utils.mjs';
const root='C:/workspace/Ticket_Guard/output/presentation';
const skill='C:/Users/Playdata/.codex/plugins/cache/openai-primary-runtime/presentations/26.1123.11515/skills/presentations';
await fs.mkdir(root+'/build/validated',{recursive:true});
const revisionStamp=Date.now();
const r=await finalizePresentation({workspaceDir:root,candidatePath:root+'/build/motion-candidate.pptx',finalPath:root+'/build/validated/TicketGuard_checked_'+revisionStamp+'.pptx',pythonExecutable:'C:/Users/Playdata/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe',integrityValidatorPath:skill+'/container_tools/inspect_presentation_package_integrity.py',layoutValidatorPath:skill+'/container_tools/inspect_presentation_layout_geometry.py',layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-heading-fit'],explicitTotalSlideCount:18,requiredNativeChartOwnerSlides:[16,17],materializeLiteralChartWorkbooks:true,fontPolicy:{basis:'design',families:['Malgun Gothic']},verifyArtifactToolImport:true,receiptPath:root+'/build/final-v2-validation.json'});
await fs.copyFile(r.finalPath,root+'/TicketGuard_발표자료.pptx');
console.log(JSON.stringify({path:root+'/TicketGuard_발표자료.pptx',integrity:r.packageIntegrity.status,layoutFindings:r.presentationLayout.findingCount,import:r.firstPartyImport.passed,charts:r.nativeChartValidation}));
