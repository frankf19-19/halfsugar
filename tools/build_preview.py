#!/usr/bin/env python3
"""產生新介面預覽頁 /preview/（不影響正式首頁）：python3 tools/build_preview.py"""
import pathlib, re
R = pathlib.Path(__file__).resolve().parent.parent
s = (R/'index.html').read_text(encoding='utf-8')
s = s.replace('<meta name="robots" content="index,follow">', '<meta name="robots" content="noindex,nofollow">', 1)
s = s.replace('</head>', '<link rel="stylesheet" href="/preview/theme.css?v=20">\n</head>', 1)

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
var OPTS=[['a','雜誌精品','白底黑字、大照片，像翻精品雜誌，最乾淨。'],['b','私人會所','深色配香檳金，低調神秘，晚上看最舒服。'],['c','交友 App','淺灰底大卡片，一次看一個人，最好上手。']];
var IMGU='https://images.unsplash.com/photo-1762740960551-653b0a780adc?auto=format&fit=crop&w=200&h=300&q=60';
window.setSkin=function(k){try{localStorage.setItem('yy_skin',k)}catch(e){}d.dataset.skin=k;if(k!=='b'){try{window.applyTheme&&window.applyTheme()}catch(e){}}fix();document.querySelectorAll('.skinsw button,.skopt').forEach(function(b){b.classList.toggle('on',b.dataset.k===k)})};
var CK='<svg viewBox="0 0 24 24"><path d="M6 12.5l4 4 8-9"/></svg>';
function pv(k){var p='<i class="p" style="background-image:url('+IMGU+')"></i>';if(k==='a')return p+'<i class="t1"></i><i class="t2"></i><i class="t3"></i>';if(k==='b')return p+'<i class="t1"></i><i class="t2"></i><i class="t3"></i>';return p+'<i class="p2"></i><i class="p3"></i><i class="t1"></i><i class="t3"></i>'}
window.openSkin=function(first){if(document.querySelector('.skinov'))return;var ov=document.createElement('div');ov.className='skinov';
var h='<div class="skinsheet" role="dialog" aria-modal="true" aria-label="選擇風格"><div class="grab"></div><h3>'+(first?'選一個你喜歡的風格':'切換風格')+'</h3><p class="hint">點一下馬上換，之後隨時可以按右上角的圓形按鈕再換</p>';
OPTS.forEach(function(o){h+='<button type="button" class="skopt'+(d.dataset.skin===o[0]?' on':'')+'" data-k="'+o[0]+'"><span class="pv pv-'+o[0]+'">'+pv(o[0])+'</span><span class="tx"><b>'+o[1]+'</b><small>'+o[2]+'</small></span><span class="ck">'+CK+'</span></button>'});
h+='<button type="button" class="skdone">完成</button></div>';ov.innerHTML=h;document.body.appendChild(ov);
function close(){try{localStorage.setItem('yy_skin_picked','1')}catch(e){}ov.remove()}
ov.addEventListener('click',function(e){var o=e.target.closest('.skopt');if(o){window.setSkin(o.dataset.k);return}if(e.target.closest('.skdone')||e.target===ov)close()});
document.addEventListener('keydown',function k(e){if(e.key==='Escape'){close();document.removeEventListener('keydown',k)}});};
var PAL='<svg viewBox="0 0 24 24"><path d="M12 3a9 9 0 1 0 0 18c1.1 0 1.6-.8 1.6-1.6 0-.9-.7-1.3-.7-2.2 0-1 .8-1.7 1.8-1.7H17a4 4 0 0 0 4-4C21 6.9 17 3 12 3z"/><circle cx="7.5" cy="11" r="1.1"/><circle cx="10.5" cy="7.5" r="1.1"/><circle cx="15" cy="7.5" r="1.1"/></svg>';
function btns(){['mnav','nav'].forEach(function(id){var n=document.getElementById(id);if(!n||n.querySelector('.skinbtn'))return;var b=document.createElement('button');b.type='button';b.className='skinbtn';b.setAttribute('aria-label','切換風格');b.title='切換風格';b.innerHTML=PAL;b.onclick=function(e){e.preventDefault();window.openSkin(false)};n.insertBefore(b,n.firstChild)})}
function inject(){var hs=document.querySelectorAll('#app .card h3');for(var i=0;i<hs.length;i++){var h=hs[i];if(h.textContent.trim()!=='外觀')continue;var c=h.closest('.card');if(!c||c.querySelector('.skinsw'))continue;var l=document.createElement('p');l.className='skinlbl';l.textContent='風格';var w=document.createElement('div');w.className='skinsw';OPTS.forEach(function(x){var b=document.createElement('button');b.type='button';b.dataset.k=x[0];b.className=d.dataset.skin===x[0]?'on':'';b.innerHTML='<i></i>'+x[1];b.onclick=function(){window.setSkin(x[0])};w.appendChild(b)});c.appendChild(l);c.appendChild(w)}}
function first(){var picked;try{picked=localStorage.getItem('yy_skin_picked')}catch(e){picked='1'}if(picked)return;var hh=location.hash||'';if(/^#\\/(browse|likes|matches|me|forum)/.test(hh))setTimeout(function(){if(!document.querySelector('.modal'))window.openSkin(true)},1200)}
document.addEventListener('DOMContentLoaded',function(){var a=document.getElementById('app');if(a)new MutationObserver(inject).observe(a,{childList:true,subtree:true});inject();
['mnav','nav'].forEach(function(id){var n=document.getElementById(id);if(n)new MutationObserver(btns).observe(n,{childList:true})});btns();first();window.addEventListener('hashchange',first)})})()"""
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
