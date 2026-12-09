import csv, hashlib, os
root=r"C:\Users\ArtLi\Desktop\Nouveau dossier\panasonic-tx40ds500e-research"
rows=[]
for base,dirs,files in os.walk(root):
    dirs[:]=[d for d in dirs if d not in ('.git','__pycache__','venv','.venv')]
    for f in files:
        if f in ('manifest.csv',): continue
        p=os.path.join(base,f)
        rel=os.path.relpath(p,root).replace('\\','/')
        if rel.startswith('evidence/') and rel.endswith('manifest.csv'): continue
        h=hashlib.sha256(open(p,'rb').read()).hexdigest().upper()
        rows.append((rel,os.path.getsize(p),h))
rows.sort()
out=os.path.join(root,'evidence','manifest.csv')
with open(out,'w',newline='',encoding='utf-8') as fh:
    w=csv.writer(fh); w.writerow(['relative_path','size_bytes','sha256']); w.writerows(rows)
print('WROTE',out,'ROWS',len(rows))