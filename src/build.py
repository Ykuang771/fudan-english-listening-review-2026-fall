"""Rebuild the offline page with Python 3.9+."""
import json
from pathlib import Path
from urllib.parse import unquote

src = Path(__file__).resolve().parent
root = src.parent
items = json.loads((src / 'lessons.json').read_text(encoding='utf-8'))
assert len({row['id'] for row in items}) == len(items) == 34
for row in items:
    path = root / unquote(row['audio'])
    assert path.is_file() and path.stat().st_size > 0, path
    assert len(row['align']) == len(row['pairs']) + 1
    assert len(row.get('quiz', [])) == (5 if row['group'] == '课本' else 0)
    assert all(0 <= q[2] < len(q[1]) == 4 for q in row.get('quiz', []))
    assert all(0 <= c[1] < len(row['pairs']) for c in row['cues'])

template = (src / 'template.html').read_text(encoding='utf-8')
assert template.count('__DATA__') == 1
payload = json.dumps(items, ensure_ascii=False).replace('</', r'<\/')
(root / 'index.html').write_bytes(template.replace('__DATA__', payload).encode('utf-8'))
print('Built index.html with', len(items), 'lessons')
