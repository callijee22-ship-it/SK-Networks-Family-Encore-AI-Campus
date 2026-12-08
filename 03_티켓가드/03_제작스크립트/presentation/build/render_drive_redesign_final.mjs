import fs from 'node:fs/promises';
import {FileBlob,PresentationFile} from 'file:///C:/Users/Playdata/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const root='C:/workspace/Ticket_Guard/output/presentation';
const p=await PresentationFile.importPptx(await FileBlob.load(root+'/TicketGuard_발표자료_Drive반영_디자인개선본.pptx'));
for(let i=0;i<p.slides.items.length;i++){const blob=await p.export({slide:p.slides.items[i],format:'png',scale:1});await fs.writeFile(root+`/build/drive-redesign-${String(i+1).padStart(2,'0')}.png`,new Uint8Array(await blob.arrayBuffer()));}
console.log('Rendered '+p.slides.items.length+' attached source slides.');




