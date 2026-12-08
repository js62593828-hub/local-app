import json,sys
def patch(folder, upd, new=None, drop=None):
    p=r"G:\내 드라이브\DataBase\local-app\pipeline\worktools_drafts\승인전\%s\capture_job.json"%folder
    j=json.load(open(p,encoding='utf-8'))
    for s in j['shots']:
        if s['name'] in upd:
            s.update(upd[s['name']])
    for n in (new or []): 
        j['shots']=[x for x in j['shots'] if x['name']!=n['name']]; j['shots'].append(n)
    if drop: j['shots']=[x for x in j['shots'] if x['name'] not in drop]
    json.dump(j,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
