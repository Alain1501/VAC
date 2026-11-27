#!/usr/bin/env python3
"""Régénère la base de vaccins embarquée dans index.html à partir des fichiers BDPM.
Usage : python3 mettre_a_jour_base.py CIS_bdpm.txt CIS_COMPO_bdpm.txt CIS_CIP_bdpm.txt ../index.html
Les fichiers BDPM sont téléchargeables sur base-donnees-publique.medicaments.gouv.fr (rubrique Téléchargement)."""
import csv,json,re,html,sys
cis_f,compo_f,cip_f,out_f=sys.argv[1:5]
cis={}
for r in csv.reader(open(cis_f,encoding='utf-8'),delimiter='\t'):
    if len(r)<7 or r[4]!='Autorisation active': continue
    n=r[1]
    if re.search(r'VACCINOTOXINUM',n): continue
    if not re.search(r'vaccin|BEYFORTUS|HEXYON|QDENGA',n,re.I): continue
    cis[r[0]]={'n':n,'f':r[2],'v':r[3],'c':r[6],'p':[],'dose':''}
for r in csv.reader(open(compo_f,encoding='utf-8'),delimiter='\t'):
    if len(r)>=6 and r[0] in cis and not cis[r[0]]['dose']: cis[r[0]]['dose']=r[5].strip()
def num(x):
    try: return float(x.replace(',','.').replace(' ',''))
    except: return None
for r in csv.reader(open(cip_f,encoding='utf-8'),delimiter='\t'):
    if len(r)<12 or r[0] not in cis or r[3]!='Présentation active': continue
    ind=''
    if len(r)>12 and r[12]:
        ind=re.sub(r'\s+',' ',html.unescape(re.sub(r'<br\s*/?>',' ',r[12]))).strip()[:420]
    cis[r[0]]['p'].append({'cip':r[6],'l':r[2][:140],'t':r[8].replace(' ','').strip(),'h':num(r[9]),'ttc':num(r[10]),'i':ind})
data=json.dumps(cis,ensure_ascii=False,separators=(',',':'))
src=open(out_f,encoding='utf-8').read()
new,k=re.subn(r'^var VDB=.*?;$',lambda m:'var VDB='+data+';',src,count=1,flags=re.M)
if k!=1: sys.exit("Ligne var VDB introuvable dans "+out_f)
open(out_f,'w',encoding='utf-8').write(new)
print(len(cis),"produits écrits dans",out_f)
