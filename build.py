p=open('page.html',encoding='utf-8').read()
for k,f in [('__PROBLEMS__','problems.txt'),('__NOTES__','notes.txt'),('__FULL__','full.txt'),('__SKETCHES__','sketches.txt'),('__QUIZ__','quiz.txt')]:
    p=p.replace(k,open(f,encoding='utf-8').read().strip())
open('cs341-final-prep.html','w',encoding='utf-8').write(p)

# standalone copy that opens directly in a browser
head = ('<!doctype html><html><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<style>body{margin:0;font:14px system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style></head><body>\n')
with open('cs341-final-prep.html', encoding='utf-8') as f:
    body = f.read()
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(head + body + '\n</body></html>\n')
