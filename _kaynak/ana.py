# Ana sayfa
def ana(l):
 i=L.index(l);R='' if l=='tr' else '../';T=lambda *a:E(a[i]);u=lambda x:E(U[x][i]);h=lambda x:os.path.basename(yol(x,l));I=R+'ida-dosyalar/'
 tur=''.join(f'''<article{' class="on"' if n==1 else ''}><h2><button id="tur{n}" aria-expanded="{'true' if n==1 else 'false'}">{E(ad[i])}</button></h2><div><i lang="la">{la}</i><p>{E(BG[k][i])}</p><p class="git"><a href="{h('yavru-'+k)}">{u('yavrular')}</a><a href="{h('buyuk-'+k)}">{u('buyukler')}</a></p></div></article>''' for k,ad,la,n in SP)
 stg=''.join(f'<a class="stg" href="{h(k)}"><img src="{I}{f}.jpg" alt="" loading="lazy"><h2>{E(b[i])}</h2><p>{E(P[k]["giris"][i])}</p></a>' for k,f,b in(('lab','yumurta',('Yumurta','Eggs','Œufs')),('larva','larva',P['larva']['ad']),('buyutme','buyutme',P['buyutme']['ad']),('toprak','toprak-2',P['toprak']['ad'])))
 g=f'''<style>
.hero{{min-height:100vh;min-height:100svh;display:flex;flex-direction:column;justify-content:flex-end;padding:110px var(--g) 6vh}}
.hero h1{{font-size:clamp(42px,6.6vw,118px);line-height:.94;max-width:11ch}}
.hero div{{display:flex;justify-content:space-between;align-items:end;gap:24px 60px;flex-wrap:wrap;margin-top:28px}}.hero p{{font-size:clamp(18px,1.5vw,22px);max-width:42ch}}
.git{{display:flex;gap:26px;margin-top:12px}}.git a{{font-weight:700;text-underline-offset:6px;padding:4px 0}}
#tesis{{height:170vh;position:relative}}.stick{{position:sticky;top:0;height:100vh;height:100svh;overflow:hidden}}
.oct{{opacity:.999;--q:calc(1 - var(--p,1));--x:calc(26% * var(--q));--y:calc(20% * var(--q));--c:calc(13vmin * var(--q));position:absolute;inset:0;background:linear-gradient(180deg,#0c0a3526 30%,#0c0a35e0 92%),url({I}tesis.jpg) 34% 50%/cover;clip-path:polygon(calc(var(--x) + var(--c)) var(--y),calc(100% - var(--x) - var(--c)) var(--y),calc(100% - var(--x)) calc(var(--y) + var(--c)),calc(100% - var(--x)) calc(100% - var(--y) - var(--c)),calc(100% - var(--x) - var(--c)) calc(100% - var(--y)),calc(var(--x) + var(--c)) calc(100% - var(--y)),var(--x) calc(100% - var(--y) - var(--c)),var(--x) calc(var(--y) + var(--c)))}}
.over{{position:absolute;inset:auto var(--g) 7vh;opacity:var(--o,1);display:flex;flex-wrap:wrap;justify-content:space-between;align-items:end;gap:28px}}.over h2{{font-size:clamp(36px,5.6vw,84px);max-width:13ch}}
#uretim{{position:relative;z-index:1;opacity:.999;background:var(--deep);display:flex;height:100vh;height:100svh;min-height:560px}}
.stg{{position:relative;flex:1;overflow:hidden;display:flex;flex-direction:column;justify-content:flex-end;padding:0 clamp(18px,2vw,34px) 6vh;transition:flex .5s;isolation:isolate;text-decoration:none}}.stg:hover,.stg:focus-visible{{flex:1.7}}
.stg img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2}}.stg::before{{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,#0c0a3540 40%,#0c0a35f2 82%)}}
.stg h2{{font-size:clamp(28px,2.7vw,44px)}}.stg p{{margin-top:12px;font-size:17px;min-height:7.8em;max-width:34ch}}
#sevkiyat{{position:relative;z-index:2;opacity:.999;background:#d8dbe5;color:var(--navy);padding:clamp(60px,7vw,110px) var(--g)}}#sevkiyat h2{{font-size:clamp(36px,5.6vw,84px)}}
.two{{display:grid;grid-template-columns:1.55fr 1fr;gap:26px;margin-top:40px}}.two a{{text-decoration:none}}.two img{{width:100%;height:clamp(230px,33vw,500px);object-fit:cover}}.two h3{{padding:16px 0 4px}}
#iletisim{{padding:58vh var(--g) 60px}}#iletisim h2{{font-size:clamp(26px,3vw,44px)}}
.big{{display:inline-block;font-size:clamp(34px,7.6vw,124px);font-weight:750;font-stretch:112%;letter-spacing:-.03em;line-height:1.05;text-decoration:none;margin:18px 0 40px;white-space:nowrap}}.big:hover{{color:var(--foam)}}#iletisim .ilet{{border-top:1px solid #ffffff80;margin-top:0}}
@media(max-width:900px){{#uretim{{overflow-x:auto;scroll-snap-type:x mandatory;height:78svh}}.stg,.stg:hover{{flex:0 0 82vw;scroll-snap-align:start}}.stg p{{min-height:6.4em}}}}
@media(max-width:800px){{.two{{grid-template-columns:minmax(0,1fr)}}.oct{{background-position:0 0,46% 50%}}}}
</style>
<section class="hero" data-s="0"><h1>{T('Yılda 39 milyon yavru','39 million juveniles a year','39 millions de juvéniles par an')}</h1>
<div><p>{T("1997'den beri Lapseki'de, deniz kıyısında: çipura, levrek, granyöz ve kalkan için yılda 39 milyon yavru lisanslı kapasite.","By the sea in Lapseki since 1997, with a licensed capacity of 39 million sea bream, sea bass, meagre and turbot juveniles a year.","Au bord de la mer à Lapseki depuis 1997 : une capacité autorisée de 39 millions de juvéniles de dorade royale, bar, maigre et turbot par an.")}</p><a class="btn" href="{h('iletisim')}">{u('teklif')}</a></div></section>
<section class="sp" id="urunler" data-s="1">{tur}</section>
<section id="tesis" data-s="5"><div class="stick"><div class="oct"></div><div class="over"><h2>{T('Deniz kıyısında bir kuluçkahane','A hatchery by the sea','Une écloserie au bord de la mer')}</h2><a class="btn" href="{h('sirket')}">{T('Şirketimizi tanıyın','About our company','Découvrir la société')}</a></div></div></section>
<section id="uretim">{stg}</section>
<section id="sevkiyat"><h2>{T('Karadan, denizden, canlı','Live, by land and sea','Vivants, par terre et par mer')}</h2><div class="two">
<a href="{h('gemi')}"><img src="{I}gemi.jpg" alt="{T('Mavi sevkiyat gemisi Fish Fry 7','The blue transport ship Fish Fry 7','Le bateau bleu Fish Fry 7')}" loading="lazy"><h3>{E(P['gemi']['ad'][i])}</h3>{E(P['gemi']['giris'][i])}</a>
<a href="{h('tir')}"><img src="{I}tir.jpg" alt="{T('Balık tanklı kırmızı İda Gıda tırı','Red İda Gıda truck with fish tanks','Camion rouge İda Gıda à cuves')}" loading="lazy" style="object-position:20% 50%"><h3>{E(P['tir']['ad'][i])}</h3>{E(P['tir']['giris'][i])}</a></div></section>
<section id="iletisim" data-s="6"><h2>{T('Yavru siparişi ve teklif için','For juvenile orders and quotes','Pour vos commandes et devis')}</h2><div><a class="big" href="tel:+902865226416">+90 286 522 64 16</a></div>{ILET(l)}</section>'''
 cikti(l,'ana',('İda Gıda | Çipura, levrek, granyöz ve kalkan yavrusu','İda Gıda | Sea bream, sea bass, meagre and turbot juveniles','İda Gıda | Juvéniles de dorade, bar, maigre et turbot')[i],("İda Gıda, 1997'den beri Lapseki, Çanakkale'de çipura, levrek, granyöz ve kalkan yavrusu üretir.",'İda Gıda has produced sea bream, sea bass, meagre and turbot juveniles in Lapseki, Çanakkale since 1997.','İda Gıda produit des juvéniles de dorade royale, bar, maigre et turbot à Lapseki, Çanakkale, depuis 1997.')[i],g,True)
