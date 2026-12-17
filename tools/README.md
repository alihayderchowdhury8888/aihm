# পরীক্ষার সরঞ্জাম (অ্যাপের অংশ নয়)

অ্যাপ বদলানোর পর পুরো অ্যাপ নিজে পরীক্ষা করার জন্য। আসল Sheet বা আসল সার্ভারে কিছু লেখে না।

1. নকল সার্ভার চালু: `node tools/mock_server.js &` (localhost:8787; AIHM2.gs.txt চালায়; পিন: প্রশাসন 1111, অফিস 2222, গ্রুপ ক 3333, গ্রুপ খ 4444)
2. আসল তথ্যের কপি (ঐচ্ছিক): Drive থেকে "হিফয সফটওয়্যার" Sheet xlsx হিসেবে নামিয়ে `python3 tools/xlsx2rows.py file.xlsx /tmp/rows.json`, তারপর `curl -X POST --data-binary @/tmp/rows.json localhost:8787/__load` (crawl.py নিজেই এটা করে)
3. পরীক্ষার কপি: `python3 tools/make_test_copy.py . /tmp/site`
4. সব পাতা ঘোরা: `python3 tools/crawl.py /tmp/site /tmp/out /tmp/rows.json` → প্রতিটি ভূমিকার প্রতিটি পাতা ও ট্যাবের লেখা /tmp/out.json-এ, ছবি /tmp/out_*.png, আর ত্রুটির তালিকা।

/__reset সব মোছে, /__dump সার্ভারের অবস্থা দেখায়। বিস্তারিত: "সফটওয়্যারের খাতা"।
