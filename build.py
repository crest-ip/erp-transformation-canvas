from pathlib import Path
import json
p=Path(__file__).resolve().parent
s=(p/'src/index.html').read_text()
order=['business-domains','contributions','dependencies','transformation-areas','pilots','stakeholders','questions','work-packages']
data={name:json.loads((p/'content'/f'{name}.json').read_text()) for name in order}
s=s.replace('/* CSS */',(p/'src/styles.css').read_text()).replace('/* DATA */','const DATA='+json.dumps(data,ensure_ascii=False)+';').replace('/* JS */',(p/'src/canvas.js').read_text())
(p/'dist').mkdir(exist_ok=True)
(p/'dist/index.html').write_text(s)
