# ব্যবহার: python3 make_test_copy.py <repo folder> <out folder>
# আসল অ্যাপের কপি বানায়: সার্ভার TEST ঠিকানায়, আর পরীক্ষার জন্য window.__x খোলা
import re,shutil,sys
src,dst=sys.argv[1],sys.argv[2]
shutil.rmtree(dst,ignore_errors=True);shutil.copytree(src,dst,ignore=shutil.ignore_patterns('.git','tools'))
p=dst+'/index.html';s=open(p).read()
s=re.sub(r"const API='[^']*'","const API='https://script.google.com/macros/s/TEST/exec'",s,1)
s=s.replace("if(!LIVE&&!DEMO)window.__go","window.__x=s=>eval(s);\nif(!LIVE&&!DEMO)window.__go",1)
open(p,'w').write(s);print('ok',s.count('window.__x'))
