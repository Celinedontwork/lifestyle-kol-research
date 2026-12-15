import argparse,json
from pathlib import Path
from deduplicate import deduplicate
from validate_data import qualify_record
from export_excel import export_excel
def main():
    p=argparse.ArgumentParser(); p.add_argument('input_json'); p.add_argument('--output-dir',default='output'); a=p.parse_args()
    data=json.loads(Path(a.input_json).read_text(encoding='utf-8')); rows=deduplicate(data.get('creators',[]))
    for r in rows: qualify_record(r)
    out=Path(a.output_dir); out.mkdir(parents=True,exist_ok=True); data['creators']=rows
    (out/'nox-creators.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
    export_excel(rows,out/'lifestyle-kol-research.xlsx',data.get('run',{}).get('run_at'))
    print('Qualified:',sum(r.get('qualification_status')=='Qualified' for r in rows),'Needs Review:',sum(r.get('qualification_status')=='Needs Review' for r in rows),'Rejected:',sum(r.get('qualification_status')=='Rejected' for r in rows))
if __name__=='__main__': main()
