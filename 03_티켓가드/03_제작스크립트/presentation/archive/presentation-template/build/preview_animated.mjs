import fs from 'node:fs/promises';
import {FileBlob,PresentationFile} from 'file:///C:/Users/Playdata/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const root='C:/workspace/Ticket_Guard/output/presentation-template';
const p=await PresentationFile.importPptx(await FileBlob.load(root+'/deliverables/TicketGuard_template_animated.pptx'));
const png=await p.export({slide:p.slides.getItem(0),format:'png',scale:1});
await fs.writeFile(root+'/build/animated-cover-preview.png',new Uint8Array(await png.arrayBuffer()));
console.log('Rendered animated cover poster; slide count '+p.slides.items.length);
