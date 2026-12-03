#!/usr/bin/env python3
"""產生新介面預覽頁 /preview/（不影響正式首頁）：python3 tools/build_preview.py"""
import pathlib, re
R = pathlib.Path(__file__).resolve().parent.parent
s = (R/'index.html').read_text(encoding='utf-8')
s = s.replace('<meta name="robots" content="index,follow">', '<meta name="robots" content="noindex,nofollow">', 1)
s = s.replace('</head>', '<link rel="stylesheet" href="/preview/theme.css?v=17">\n</head>', 1)

SH='<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">'
TR=('<div class="trust">'
 +'<span>'+SH+'<path d="M12 3l7 3v5.5c0 4.4-3 7.8-7 9.5-4-1.7-7-5.1-7-9.5V6z"/><path d="M8.8 12l2.2 2.2 4.2-4.4"/></svg>真人審核</span>'
 +'<span>'+SH+'<rect x="5.5" y="11" width="13" height="9" rx="2"/><path d="M8.5 11V8.5a3.5 3.5 0 0 1 7 0V11"/></svg>照片可模糊</span>'
 +'<span>'+SH+'<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/></svg>妳決定節奏</span></div>')
NEWTOP=('<div class="en">微糖・1/3 SUGAR</div><h1 class="mark">剛剛好的甜<span class="vh">｜微糖 1/3 Sugar 台灣甜心交友</span></h1>'
 '<svg class="swash" viewBox="0 0 140 12" aria-hidden="true"><path d="M3 9c34-8 70-8 134-3" fill="none" stroke="#C48B8B" stroke-width="1.2" stroke-linecap="round"/></svg>'
 '<div class="tagline">真人審核・隱私優先的甜心交友</div>')
n1=0

SKIN_JS = """(function(){var d=document.documentElement,s;try{s=localStorage.getItem('yy_skin')}catch(e){}if(!/^[abc]$/.test(s||''))s='a';d.dataset.skin=s;
function fix(){if(d.dataset.skin==='b'&&d.dataset.theme!=='dark'){d.dataset.theme='dark';var m=document.querySelector('meta[name=theme-color]');if(m)m.content='#0B0B0C'}}
fix();new MutationObserver(fix).observe(d,{attributes:true,attributeFilter:['data-theme','data-skin']});
window.setSkin=function(k){try{localStorage.setItem('yy_skin',k)}catch(e){}d.dataset.skin=k;if(k!=='b'){try{window.applyTheme&&window.applyTheme()}catch(e){}}fix();document.querySelectorAll('.skinsw button').forEach(function(b){b.classList.toggle('on',b.dataset.k===k)})};
function inject(){var hs=document.querySelectorAll('#app .card h3');for(var i=0;i<hs.length;i++){var h=hs[i];if(h.textContent.trim()!=='外觀')continue;var c=h.closest('.card');if(!c||c.querySelector('.skinsw'))continue;var l=document.createElement('p');l.className='skinlbl';l.textContent='風格';var w=document.createElement('div');w.className='skinsw';[['a','雜誌精品'],['b','私人會所'],['c','交友 App']].forEach(function(x){var b=document.createElement('button');b.type='button';b.dataset.k=x[0];b.className=d.dataset.skin===x[0]?'on':'';b.innerHTML='<i></i>'+x[1];b.onclick=function(){window.setSkin(x[0])};w.appendChild(b)});c.appendChild(l);c.appendChild(w)}}
document.addEventListener('DOMContentLoaded',function(){var a=document.getElementById('app');if(a)new MutationObserver(inject).observe(a,{childList:true,subtree:true});inject()})})()"""
s = s.replace('</head>', '<script>'+SKIN_JS+'</script>\n</head>', 1)
s, n2 = re.subn(r'(<div class="row flexwrap">\$\{two\(true\)\}</div>)(\s*\$\{me\?\'\':\'<a class="forw")', lambda m: m.group(1)+TR+m.group(2), s, count=1)
s, n3 = re.subn(r'(<div class="row flexwrap"><a class="btn light primary" href="#/auth">申請加入</a><a class="btn light" href="#/auth\?mode=login">登入</a></div>)', lambda m: m.group(1)+TR, s, count=1)
print('hero repl', n1, n2, n3)

(R/'preview'/'index.html').write_text(s, encoding='utf-8')
print('ok')
# 內嵌程式改過，重算預覽頁的 CSP 雜湊
src = (R/'tools'/'build_csp.py').read_text(encoding='utf-8')
src = src.replace("P = pathlib.Path(__file__).resolve().parent.parent / 'index.html'", "P = pathlib.Path(%r)" % str(R/'preview'/'index.html'))
exec(compile(src, 'build_csp_preview', 'exec'), {'__name__':'__main__'})
