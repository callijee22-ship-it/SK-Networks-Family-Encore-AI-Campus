from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import json,urllib.request,hashlib
root=Path('C:/workspace/Ticket_Guard/output/presentation')
jobs=json.loads((root/'build/drive-download-jobs.json').read_text(encoding='utf8'))
def download(j):
    path=root/'sources'/('Drive_'+j['title'])
    try:
        data=urllib.request.urlopen(j['url'],timeout=45).read()
        if j.get('size') is not None:assert len(data)==int(j['size'])
        path.write_bytes(data)
        return {'title':j['title'],'drive_url':j['drive_url'],'path':str(path),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'status':'downloaded'}
    except Exception as e:return {'title':j['title'],'drive_url':j['drive_url'],'status':'failed','error_type':type(e).__name__}
with ThreadPoolExecutor(max_workers=6) as pool:results=list(pool.map(download,jobs))
(root/'build/drive-source-manifest.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps({'files':len(results),'downloaded':sum(r['status']=='downloaded' for r in results),'failed':[r['title'] for r in results if r['status']=='failed']},ensure_ascii=False))
