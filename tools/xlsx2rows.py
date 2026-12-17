# ব্যবহার: python3 xlsx2rows.py <Sheet-এর xlsx কপি> <out.json>
# Google Drive থেকে নামানো Sheet-এর "নতুন অ্যাপের তথ্য" পাতা নকল সার্ভারে বসানোর মতো করে দেয়।
# সতর্কতা: এতে আসল শিক্ষার্থীর তথ্য থাকে; এই ফাইল কখনো GitHub-এ তুলবেন না।
import openpyxl,json,sys
wb=openpyxl.load_workbook(sys.argv[1],read_only=True);out=[]
for r in wb['নতুন অ্যাপের তথ্য'].iter_rows(values_only=True):
  r=list(r)
  while r and r[-1] is None: r.pop()
  out.append([("'"+x if isinstance(x,str) and (i==0 or i>=4) and not x.startswith("'") else x) for i,x in enumerate(r)])
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False);print(len(out))
