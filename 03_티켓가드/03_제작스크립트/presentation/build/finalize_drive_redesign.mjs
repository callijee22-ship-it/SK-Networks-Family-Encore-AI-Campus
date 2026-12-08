import fs from 'node:fs/promises';
import {finalizePresentation} from 'file:///C:/Users/Playdata/.codex/plugins/cache/openai-primary-runtime/presentations/26.1123.11515/skills/presentations/container_tools/artifact_tool_utils.mjs';
const root='C:/workspace/Ticket_Guard/output/presentation';
const skill='C:/Users/Playdata/.codex/plugins/cache/openai-primary-runtime/presentations/26.1123.11515/skills/presentations';
const result=await finalizePresentation({workspaceDir:root,candidatePath:root+'/build/drive-redesign-candidate.pptx',finalPath:root+'/sources/TicketGuard_drive_redesign_checked_v3.pptx',pythonExecutable:'C:/Users/Playdata/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe',integrityValidatorPath:skill+'/container_tools/inspect_presentation_package_integrity.py',layoutValidatorPath:skill+'/container_tools/inspect_presentation_layout_geometry.py',layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-heading-fit'],explicitTotalSlideCount:20,requiredNativeChartOwnerSlides:[17,20],materializeLiteralChartWorkbooks:true,verifyArtifactToolImport:true,receiptPath:root+'/build/drive-redesign-validation-v3.json'});
console.log(JSON.stringify({path:result.finalPath,integrity:result.packageIntegrity.status,layout:result.presentationLayout.findingCount,import:result.firstPartyImport.passed}));



await fs.copyFile(result.finalPath,root+'/TicketGuard_발표자료_Drive반영_디자인개선본.pptx');






