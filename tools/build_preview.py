#!/usr/bin/env python3
"""產生新介面預覽頁 /preview/（不影響正式首頁）：python3 tools/build_preview.py"""
import pathlib
R = pathlib.Path(__file__).resolve().parent.parent
s = (R/'index.html').read_text(encoding='utf-8')
s = s.replace('<meta name="robots" content="index,follow">', '<meta name="robots" content="noindex,nofollow">', 1)
s = s.replace('</head>', '<link rel="stylesheet" href="/preview/theme.css?v=3">\n</head>', 1)
s = s.replace('#B04A62','#A8686A').replace('#b04a62','#A8686A').replace('#A63F58','#9A5E5E').replace('rgba(176,74,98','rgba(184,147,90')
(R/'preview'/'index.html').write_text(s, encoding='utf-8')
print('ok')
