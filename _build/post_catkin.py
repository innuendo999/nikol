"""Article (review): Catkin, Chinese makeup gifted by the brand (video 5gxWe-_F17A).

Interactive parts (readable without JS; site.js / site.css .ck-* plus the shared .tg-* guide):
- packaging vs performance switch over all six products, comedogenicity meter (qualitative, from the ingredient read-out),
  "one palette, six uses" guide on the portfolio photo, discount code with a copy button."""
from post_travel import guide, ZONES as TRAVEL_ZONES, DEFS
from post_blush import ZONES as BLUSH_ZONES

BRANDS = ['Catkin', 'Huda Beauty']
CODE = 'Nikol25'
SITE_URL = 'https://www.catkin.com/'

PRODUCTS = [
    ('Catkin Cushion, 02 Light Beige', 'https://bit.ly/41A81kB'),
    ('Catkin Setting Powder', 'https://bit.ly/481Temo'),
    ('Catkin Blush', 'https://bit.ly/3Oaj2pL'),
    ('Catkin Eyeshadow Palette', 'https://bit.ly/4mAYfrP'),
    ('Catkin Lipstick', 'https://bit.ly/4ci2PIi'),
    ('Catkin Mascara', 'https://bit.ly/3Qtx6v0'),
]

ZONES = {k: TRAVEL_ZONES[k] for k in ('lids', 'outer', 'contour', 'brows', 'lips', 'face', 'under')}
ZONES['cheekbone'] = BLUSH_ZONES['cheekbone']


def code_box(L):
    return f'''<aside class="ck-code">
<div><p class="lbl red">{L['h']}</p><p class="ck-code-v"><span class="ck-code-c">{CODE}</span><button type="button" class="btn btn--outline" data-code="{CODE}" data-done="{L['done']}" hidden>{L['copy']}</button></p></div>
<p class="fs-16">{L['text']}</p></aside>'''


def flip(L, items):
    lis = ''.join(f'<li><h3>{n}</h3><div class="ck-side ck-box"><p class="lbl muted2">{L["box"]}</p><p>{a}</p></div><div class="ck-side ck-in"><p class="lbl red">{L["in"]}</p><p>{b}</p></div></li>' for n, a, b in items)
    return f'''<div class="ck-flip" data-flip data-show="box">
<div class="tg-modes ck-flip-ui" role="group" aria-label="{L['aria']}" hidden><button type="button" data-side="box" aria-pressed="true">{L['box']}</button><button type="button" data-side="in" aria-pressed="false">{L['in']}</button></div>
<ul class="ck-cards">{lis}</ul></div>'''


def meter(L, rows):
    out = ''.join(f'<div class="ck-row"><span class="ck-name">{n}</span><span class="ck-track" aria-hidden="true"><span class="ck-fill lvl-{lvl}"></span></span><span class="ck-val">{v}</span></div>' for n, lvl, v in rows)
    return f'<figure class="ck-meter" data-reveal>{out}<figcaption class="fine-print">{L}</figcaption></figure>'


# ================================================================= CZECH
_P = lambda *n: ' · '.join(n)
USES_CS = [
    (['lids'], 'base', 'Stíny na víčko', _P('Neutrální a růžové odstíny'),
     '<p>Dva malé odstíny nanesu menším štětcem, do záhybu dám neutrální odstín. Stíny jdou nanést i hodně tence. Střední, lehce třpytivý odstín naberu prstem a dám doprostřed víčka pro lesk: prstem se přenáší líp než štětcem, ze štětce se sype.</p>'),
    (['outer'], 'base', 'Vnější koutek a spodní víčko', _P('Studený odstín', 'dva tmavší odstíny'),
     '<p>Klasický tvar se světlejším středem. Studený odstín, který v kolekci nemám, dám do koutku jako bázi, dva odstíny na spodní víčko a všechno vytáhnu do strany. Na zvýraznění jsem tmavší odstín namočila ve fixačním spreji. Jde to, ale pořád je to jemné.</p>'),
    (['contour'], 'base', 'Bronzer a kontura', _P('Hnědý a tmavý odstín z palety'),
     '<p>Bronzer mi do balíčku nedali, tak jsem trochu zkusila jeden z hnědých odstínů. Pak jsem ho smíchala s tmavým a na ruce namíchala konturu lícních kostí. Kvůli tomuhle odstínu jsem si paletu upřímně vybrala.</p>'),
    (['brows'], 'base', 'Obočí', _P('Hnědé stíny'),
     '<p>Na obočí jsem neměla nic, tak jsem ho dokreslila hnědými stíny. Jsou na mě trochu teplé, ale protože se nanáší napůl průsvitně, vypadá to ještě líp.</p>'),
    (['lips'], 'base', 'Kontura rtů', _P('Stejný štětec a stíny'),
     '<p>Stejným štětcem a stejnými stíny jsem udělala konturu rtů. Rty vyšly moc hezky. Navrch jsem přidala třpytky z palety.</p>'),
    (['cheekbone'], 'base', 'Rozjasnění', _P('Dva světlé odstíny z palety'),
     '<p>Chtěla jsem paletu použít i jako rozjasňovač, i když tvářenka sama rozjasňuje. Dva odstíny smíchám a trochu dám na vystouplé části obličeje.</p>'),
]

C = {}
C['cs'] = dict(
    toc=[('verdikt', 'Verdikt v kostce'), ('znacka', 'Značka Catkin'), ('obal', 'Obal, nebo obsah?'), ('cushion', 'Cushion'), ('pudr', 'Fixační pudr'),
         ('tvarenka', 'Tvářenka'), ('paleta', 'Paleta stínů'), ('rasenka', 'Řasenka'), ('rtenka', 'Rtěnka'), ('slozeni', 'Složení a komedogenita'),
         ('vydrz', 'Jak to vydrželo'), ('lekce', 'Co si z toho vzít'), ('produkty', 'Produkty a sleva'), ('faq', 'Časté dotazy')],
    opener='Čínská kosmetika: wow, nebo úplný propadák? Na kanále testuji evropské a americké značky, Asie u mě zatím nebyla. A pak mi přišel box k otestování od čínské značky Catkin. Obaly vypadají hodně luxusně, ceny jsou ale úplně jinde. Tak jsem zkoumala, jestli je to jen krásný obal, nebo produkty opravdu stojí za to: složení, nanášení a celodenní výdrž.',
    pre=DEFS + '''<aside class="note"><p class="lbl red">Spolupráce</p><p>Produkty mi značka Catkin poslala zdarma k otestování; odstíny jsem si vybírala sama. Odkazy v článku obsahují můj slevový kód. Recenze je moje vlastní a nikdo mi ji neschvaloval.</p></aside>''',
    verdict_h='Verdikt v kostce',
    verdict=[('Vyplatí se', 'vtag v-yes', ['Rtěnka: luxus i na rtech', 'Řasenka: smyje se teplou vodou', 'Fixační pudr', 'Cushion: vydržel 4 hodiny']),
             ('Záleží na vás', 'vtag v-dep', ['Paleta stínů: jemná, spíš na den', 'Cushion na suchou pleť: připravte pleť']),
             ('Pozor', 'vtag v-sw', ['Tvářenka při sklonu ke komedonům'])],
    verdict_foot='Celkově: luxusní obal, standardní složení a ceny střední třídy. Luxusní kosmetika to není, rtěnka a řasenka ale působí luxusně.',
    sections=[
        ('znacka', 'Značka Catkin', '''<p>Catkin je čínská značka, podle toho, co jsem si přečetla, založená v roce 2007, takže už žádná novinka. Koupit ji jde přímo na jejich webu, na Sheinu a čínských e-shopech, a dokonce i v Česku. Má hezké recenze a komunikace se značkou byla velmi profesionální: všechno přesně podle domluvených termínů.</p>
''' + code_box(dict(h='Sleva 25 % na catkin.com', copy='Kopírovat kód', done='Zkopírováno', text=f'Kód platí na oficiálním webu <a href="{SITE_URL}" rel="nofollow sponsored">catkin.com</a>. Odkazy na jednotlivé produkty najdete <a href="#produkty">na konci článku</a>.'))),
        ('obal', 'Obal, nebo obsah?', '''<p>Hlavní otázka celé recenze: je za krásným obalem i dobrý produkt? Přepněte si, co vás zajímá:</p>
''' + flip(dict(box='Obal', **{'in': 'Na pleti'}, aria='Zobrazit'), [
            ('Cushion', 'Kvalitní karton, potisk, který není nálepka, zrcátko a silikonový polštářek. Není těžký ani nepůsobí levně. Navíc náhradní náplň s trvanlivostí do roku 2028.', 'Dobře pigmentovaný, ale nehutný. Na pleti ho skoro necítím, pleť jemně září. Glass skin to není. Vydržel 4 hodiny bez srolování.'),
            ('Fixační pudr', 'Lehká plastová dóza, kvalitní pušek. Tři barvy v jednom: růžová, béžová a bílá, s jemným třpytem.', 'Matuje a fixuje, ale nevysušuje, pokud ho nedáte moc. Pod oči kvůli třpytu jen trochu. Hodně se ho vysype.'),
            ('Tvářenka', 'Krásné balení na magnet, příjemná váha: ne lehké, ne těžké.', 'Jemná textura, spíš růžový rozjasňovač. Krásně se nanáší, nezvýrazňuje texturu, nedělá fleky. Složení je ale nejvíc komedogenní z celého boxu.'),
            ('Paleta stínů', 'Vroubkovaný, moc hezký obal. Složení ke každému odstínu je napsané i v angličtině.', 'Jemná pigmentace: hezký denní nebo lehký večerní make-up, na výrazné oči ne. Zvládla jsem s ní ale celý obličej.'),
            ('Řasenka', 'Těžké, krásné pouzdro, kartáček, který se hned chci zkusit.', 'Krásně odděluje řasy a prodlužuje. Smyla se jen teplou vodou, bez pandích kruhů.'),
            ('Rtěnka', 'Na magnet, s ražbou. Tohle je luxus a stojí málo. Krásně se drží v ruce.', 'Krémově saténová, nevoní. Odstín je skvělý. Dá se nanést i přes tvářenku.')])),
        ('cushion', 'Cushion: první v mém životě', '''<p class="vtag v-yes">Vyplatí se</p>
<p>Cushiony jsem nikdy nepoužívala, mám spoustu make-upů. Při převozu trochu vytekl přes okraj, což se v letadle stává. Odstín 02 Light Beige mi na webu připadal světlejší a bála jsem se, že bude do ruda; na fotce působil zvláštně, ale po nošení vypadá opravdu hezky, má dokonce lehce nazelenalý podtón, který západní make-upy většinou nemají.</p>
<p>Složení jsem nechala rozebrat ChatGPT: klasický silikonový cushion s pigmenty a spoustou pečujících extraktů (centella, ganoderma, heřmánek, rozmarýn). Rozmarýn může citlivou pleť dráždit. Silikony vytvoří film, se kterým se make-up hýbe s mimikou a nezapadá do pórů; zároveň pleť později začne lesknout. Jsou tam i komedogenní látky (isoparafin, isododekan), což je u asijských produktů časté. Riziko komedogenity je, ale není vysoké, a nic toxického tam není.</p>
<aside class="note"><p class="lbl red">Tip vizážistky</p><p>Na jednu polovinu obličeje jsem dala víc hydratace, na druhou běžné množství. Když pleť přehydratujete a pak nanesete make-up, je velká šance, že se zanese do pórů, sroluje se nebo nevydrží. Pečujte, ale s mírou.</p></aside>
<p>Kdo nosí cushiony, často ho nanáší čistou houbičkou nebo štětcem, protože je to hygieničtější. Já jsem ho použila i jako korektor pod oči. Mastné pleti bych ho nedoporučila: cushiony mají hydratační složení.</p>'''),
        ('pudr', 'Fixační pudr', '''<p class="vtag v-yes">Vyplatí se</p>
<p>Klasická báze silika a mastek. Mastek fixuje a matuje, slída odráží světlo. Na suché pleti může zvýraznit texturu, ale komedogenita je velmi nízká a nic nebezpečného tam není. Za složení dobrý pudr.</p>
<p>Tři barvy můžete smíchat do univerzálního odstínu, nebo je použít zvlášť: na modřinu pod okem podle jejího tónu růžovou, nebo broskvovou. Pudr nejdřív otřu o ruku, aby nepráškoval, pak ho jen lehce vtisknu tam, kde se lesknu. Cushion je trochu lepivý, takže kdo nemá rád lepivost, bude ho chtít zafixovat.</p>'''),
        ('tvarenka', 'Tvářenka', '''<p class="vtag v-sw">Pozor na složení</p>
<p>Minerální báze, slída, silika, emolienty a silikony: na dotek trochu krémová, třpytivý finiš. Komedogenita je střední až spíš vyšší, nejvyšší ze všech produktů. Toxická není. Pokud nemáte sklon ke komedonům, bude vám sedět. Nanáší se krásně, nic nezvýrazňuje, nedělá fleky. Nanášela jsem ji čínským štětcem z AliExpressu, který používám už roky: za ty peníze šílený produkt.</p>
<p>Jak dostat z tvářenky co nejvíc, ukazuji v návodu na <a href="/blog/transition-blush-jak-na-to/">transition blush</a>.</p>'''),
        ('paleta', 'Paleta stínů: jedna paleta, šest použití', '''<p class="vtag v-dep">Záleží na vás</p>
<p>Nejklasičtější složení stínů, jaké na trhu najdete; mastek se může trochu prášit. Stíny jsou jemné, nevýrazné: vrstvila jsem a vrstvila a pořád něha. Vím, že pro mnohé je to plus, já bych chtěla pigmentu víc. Připomíná mi oblíbenou limitovanou paletu Huda Beauty, jen je to její vzdálená čínská příbuzná a Huda je mnohem pigmentovanější. Na začátečnice, teenagerky a fanynky K-popu je to ale moc hezká paleta. A zvládla jsem s ní celý obličej:</p>
''' + guide(dict(opt='', eve='', anchor='pouziti', prev='Předchozí', next='Další', alt='Foto z mého portfolia', credit='Foto z mého portfolia: kam jsem paletu použila'), USES_CS, ZONES)),
        ('rasenka', 'Řasenka', '''<p class="vtag v-yes">Vyplatí se</p>
<p>U řasenky je pro mě důležité, aby se nedrolila a dobře se smývala. Když se smývá hodně těžko, vyhodím ji a na klientky ji nepoužívám. Složení je běžné: voda, polymery a vosky, základní řasenka, žádný luxus ve složení. Kartáček je ale moc pohodlný, krásně odděluje každou řasu a spíš prodlužuje než dodává objem. Tak jsem začala odličovat a byla to opravdu „trubičková“ řasenka: smyla se jen teplou vodou, bez pandích kruhů. Obrovské plus.</p>'''),
        ('rtenka', 'Rtěnka', '''<p class="vtag v-yes">Vyplatí se</p>
<p>Nechala jsem si ji jako dezert. Klasická krémová vosková rtěnka se saténovým finišem: měkká, ale nelesklá, nevoní. Odstín je úžasný a jde nanést i přes tvářenku. Konturu jsem udělala stíny z palety a navrch třpytky.</p>'''),
        ('slozeni', 'Složení a komedogenita', '''<p>U všech produktů jsem nechala rozebrat složení. Nic toxického, standardní složení jako u kosmetiky střední třídy. Nejvíc mě překvapilo, že nejvíc komedogenní byla tvářenka, ne pudr a make-up:</p>
''' + meter('Odhad podle rozboru složení, ne laboratorní test. Stíny, řasenka a rtěnka mají standardní složení.', [('Fixační pudr', 1, 'velmi nízká'), ('Cushion', 2, 'nízká až střední'), ('Tvářenka', 3, 'střední až vyšší')])),
        ('vydrz', 'Jak to vydrželo', '''<dl class="timeline">
<div><dt>Po chvíli</dt><dd>Pleť nestahuje, make-up necítím jako těžký. V mimických vráskách se trochu začal usazovat, ale dala jsem ho hodně. Když jsem ho prstem rozetřela, znovu se zmatnil.</dd></div>
<div><dt>Po 1,5 hodině</dt><dd>Make-up drží, neslil se, nesroloval se, nezapadl do pórů.</dd></div>
<div><dt>Po 4 hodinách</dt><dd>Pleť pořád skvělá, nic se nesrolovalo. Řasenka se pak smyla jen teplou vodou.</dd></div>
</dl>'''),
    ],
    lessons_h='Co si z toho vzít',
    lessons=[('Luxusní obal neznamená luxusní kosmetiku.', 'Catkin vypadá luxusně, ceny má jako střední třída a složení standardní. Rtěnka a řasenka ale luxusně opravdu působí.'),
             ('Čtěte složení podle své pleti.', 'Při sklonu ke komedonům si dejte pozor hlavně na tvářenku. Cushion se hodí spíš na normální a suchou pleť.'),
             ('Jedna jemná paleta zvládne celý obličej.', 'Stíny, bronzer, kontura, obočí, rty i rozjasnění. Výrazné oči s ní ale neuděláte.')],
    learn_h='Chcete vědět, co z kosmetiky sedí právě vám?',
    cta_note='Na <a href="/kurzy-liceni/">individuálním kurzu líčení</a> projdeme vaši kosmetiku, složení i odstíny a sestavíme set, který opravdu použijete.',
    cta_btn=('Kurzy líčení →', '/kurzy-liceni/'),
    cta_title='Profesionální líčení v Praze',
    cta_text='Testuji kosmetiku napříč cenami a na klientky beru jen to, co se osvědčí: na svatby, focení i večery.',
    cta_links=[('Nude líčení', '/nude-liceni/'), ('Večerní líčení', '/vecerni-liceni/')],
    faq_h='Časté dotazy',
    faq=[('Je Catkin luxusní kosmetika?', 'Ne. Obaly působí luxusně, ale složení je standardní a ceny odpovídají střední třídě. Nejluxusněji působí rtěnka a řasenka.'),
         ('Kde koupit Catkin?', f'Na oficiálním webu catkin.com (se slevovým kódem {CODE} 25 %), na Sheinu a čínských e-shopech; dostupná je i v Česku.'),
         ('Je kosmetika Catkin komedogenní?', 'Podle rozboru složení je nejvíc komedogenní tvářenka (střední až vyšší), cushion má nízké až střední riziko a pudr velmi nízké. Toxické složky jsme nenašli.'),
         ('Hodí se cushion Catkin na mastnou pleť?', 'Spíš ne. Má hydratační, silikonové složení a lepivost, hodí se na normální a suchou pleť. Na velmi mastné pleti se bude lesknout.'),
         ('Jak se smývá řasenka Catkin?', 'Snadno: smyla se jen teplou vodou, bez pandích kruhů. Pak stačí běžná pěna.'),
         ('Jaký je slevový kód na Catkin?', f'{CODE}: 25 % sleva na oficiálním webu catkin.com.')],
    bio='Vizážistka v Praze, kde žiji od roku 2021. Věnuji se svatebnímu, večernímu a komerčnímu líčení a učím individuální kurzy. Na YouTube každý týden ukazuji, jak líčím a které produkty opravdu používám.',
)

# ================================================================= ENGLISH
USES_EN = [
    (['lids'], 'base', 'Eyeshadow on the lid', _P('Neutral and pink shades'),
     "<p>I apply two small shades with a smaller brush and put a neutral shade in the crease. They can be applied very thinly. The mid shade with a little shimmer goes on with a finger in the centre of the lid for shine: it transfers better with a finger than a brush, and from the brush it falls out.</p>"),
    (['outer'], 'base', 'Outer corner and lower lid', _P('Cool shade', 'two deeper shades'),
     "<p>A classic shape with a lighter centre. A cool shade I don't have in my collection goes in the corner as a base, two shades on the lower lid, everything pulled out to the side. For more definition I dipped the deeper shade in setting spray. It works, but it's still soft.</p>"),
    (['contour'], 'base', 'Bronzer and contour', _P('Brown and deep shade from the palette'),
     "<p>There was no bronzer in the box, so I tried one of the brown shades. Then I mixed it with the deep one on my hand for cheekbone contour. Honestly, I picked this palette for that shade.</p>"),
    (['brows'], 'base', 'Brows', _P('Brown eyeshadow'),
     "<p>I had nothing for brows, so I filled them with the brown shadows. A touch warm on me, but because they go on semi-sheer, it looks even better.</p>"),
    (['lips'], 'base', 'Lip contour', _P('Same brush and shadows'),
     '<p>With the same brush and the same shadows I contoured my lips. They came out beautifully. On top I added the glitter from the palette.</p>'),
    (['cheekbone'], 'base', 'Highlight', _P('Two light shades from the palette'),
     '<p>I wanted to use the palette as a highlighter too, even though the blush already glows. I mix two shades and add a touch to the high points of the face.</p>'),
]

C['en'] = dict(
    toc=[('verdict', 'The verdict at a glance'), ('brand', 'The Catkin brand'), ('packaging', 'Packaging or product?'), ('cushion', 'Cushion'), ('powder', 'Setting powder'),
         ('blush', 'Blush'), ('palette', 'Eyeshadow palette'), ('mascara', 'Mascara'), ('lipstick', 'Lipstick'), ('ingredients', 'Ingredients and comedogenicity'),
         ('wear', 'How it wore'), ('lessons', 'What to take away'), ('products', 'Products and discount'), ('faq', 'FAQ')],
    opener="Chinese makeup: wow or total flop? On my channel I test European and American brands, and Asia hadn't made it there yet. Then a PR box arrived from the Chinese brand Catkin. The packaging looks very luxurious, but the prices are somewhere else entirely. So I checked whether it's just pretty packaging or whether the products are actually worth it: ingredients, application and a full day of wear.",
    pre=DEFS + '''<aside class="note"><p class="lbl red">Collaboration</p><p>Catkin sent me these products for free to test; I chose the shades myself. Links in this article include my discount code. The review is my own and nobody approved it.</p></aside>''',
    verdict_h='The verdict at a glance',
    verdict=[('Worth it', 'vtag v-yes', ['Lipstick: luxury on the lips too', 'Mascara: comes off with warm water', 'Setting powder', 'Cushion: lasted 4 hours']),
             ('Depends on you', 'vtag v-dep', ['Eyeshadow palette: soft, more for day', 'Cushion on dry skin: prep the skin']),
             ('Watch out', 'vtag v-sw', ['Blush if you are prone to comedones'])],
    verdict_foot="Overall: luxury packaging, standard formulas and mid-range prices. It isn't luxury makeup, but the lipstick and mascara do feel luxurious.",
    sections=[
        ('brand', 'The Catkin brand', '''<p>Catkin is a Chinese brand which, from what I read, was founded in 2007, so it's no newcomer. You can buy it on their own website, on Shein and on Chinese marketplaces, and even in the Czech Republic. It has good reviews, and working with the brand was very professional: everything happened exactly on the agreed dates.</p>
''' + code_box(dict(h='25% off at catkin.com', copy='Copy code', done='Copied', text=f'The code works on the official <a href="{SITE_URL}" rel="nofollow sponsored">catkin.com</a> website. Links to each product are <a href="#products">at the end of the article</a>.'))),
        ('packaging', 'Packaging or product?', '''<p>The main question of this review: is there a good product behind the pretty packaging? Switch to what interests you:</p>
''' + flip(dict(box='Packaging', **{'in': 'On the skin'}, aria='Show'), [
            ('Cushion', "Quality cardboard, a print that isn't just a sticker, a mirror and a silicone puff. Not heavy and doesn't feel cheap. Plus a refill good until 2028.", "Well pigmented but not heavy. I can barely feel it, and the skin glows softly. It isn't glass skin. It lasted 4 hours without pilling."),
            ('Setting powder', 'A light plastic jar and a good puff. Three colours in one: pink, beige and white, with a fine shimmer.', "It mattifies and sets without drying, unless you use too much. Only a little under the eyes because of the shimmer. A lot of it spills out."),
            ('Blush', 'Beautiful magnetic packaging with a pleasant weight: not light, not heavy.', "A soft texture, more like a pink highlighter. Applies beautifully, doesn't emphasise texture, doesn't go patchy. But the formula is the most comedogenic in the box."),
            ('Eyeshadow palette', 'Ridged, very pretty packaging. The ingredients for each shade are listed in English too.', "Soft pigment: a nice day or light evening look, not a bold eye. But I did my whole face with it."),
            ('Mascara', 'A heavy, beautiful case and a brush you want to try straight away.', 'Separates and lengthens beautifully. It came off with just warm water, no panda eyes.'),
            ('Lipstick', 'Magnetic, with embossing. This is luxury, and it costs little. Lovely to hold.', 'Creamy satin, unscented. The shade is amazing. It even goes on over blush.')])),
        ('cushion', 'Cushion: the first of my life', '''<p class="vtag v-yes">Worth it</p>
<p>I had never used a cushion; I own plenty of foundations. In transit it leaked slightly over the edge, which happens on planes. Shade 02 Light Beige looked lighter on the website and I worried it would pull orange; on camera it looked odd, but after wearing it, it looks really nice, with a slightly greenish undertone that most Western foundations don't have.</p>
<p>I had ChatGPT break down the ingredients: a classic silicone cushion with pigments and lots of skincare extracts (centella, reishi, chamomile, rosemary). Rosemary can irritate sensitive skin. The silicones form a film so the base moves with your expressions instead of sinking into pores; on the other hand the skin eventually gets shiny. There are comedogenic ingredients too (isoparaffin, isododecane), common in Asian products. There is a comedogenic risk, but not a high one, and nothing toxic.</p>
<aside class="note"><p class="lbl red">Pro tip</p><p>I put more hydration on one half of my face and a normal amount on the other. If you over-moisturise and then apply foundation, there's a big chance it clogs pores, pills or doesn't last. Prep, but in moderation.</p></aside>
<p>Cushion lovers often apply it with a clean sponge or brush because it's more hygienic. I also used it as concealer under my eyes. I wouldn't recommend it for oily skin: cushions have hydrating formulas.</p>'''),
        ('powder', 'Setting powder', '''<p class="vtag v-yes">Worth it</p>
<p>A classic silica and talc base. Talc sets and mattifies, mica reflects light. On dry skin it can emphasise texture, but comedogenicity is very low and there's nothing harmful. A good powder for its formula.</p>
<p>You can mix the three colours into a universal shade or use them separately: on an under-eye bruise, pink or peach depending on its tone. I tap the powder off on my hand so it doesn't get dusty, then press it lightly only where I get shiny. The cushion is a little tacky, so if you dislike that, you'll want to set it.</p>'''),
        ('blush', 'Blush', '''<p class="vtag v-sw">Check the formula</p>
<p>A mineral base with mica, silica, emollients and silicones: slightly creamy to the touch, a radiant finish. Comedogenicity is medium to rather high, the highest of all the products. Not toxic. If you're not prone to comedones, it'll suit you. It applies beautifully, doesn't emphasise anything and doesn't go patchy. I used a Chinese AliExpress brush I've had for years: for the money, an incredible product.</p>
<p>To get the most out of a blush, see my <a href="/en/blog/transition-blush-how-to/">transition blush guide</a>.</p>'''),
        ('palette', 'Eyeshadow palette: one palette, six uses', '''<p class="vtag v-dep">Depends on you</p>
<p>The most classic eyeshadow formula on the market; the talc can kick up a little. The shadows are soft, not bold: I layered and layered and it stayed tender. I know many people see that as a plus; I'd like more pigment. It reminds me of a favourite limited-edition Huda Beauty palette, a distant Chinese relative, with the Huda one far more pigmented. For beginners, teens and K-pop fans, though, it's a lovely palette. And I did my whole face with it:</p>
''' + guide(dict(opt='', eve='', anchor='use', prev='Previous', next='Next', alt='Photo from my portfolio', credit='Photo from my portfolio: where I used the palette'), USES_EN, ZONES)),
        ('mascara', 'Mascara', '''<p class="vtag v-yes">Worth it</p>
<p>With mascara, what matters to me is that it doesn't flake and removes easily. If it's very hard to take off, I throw it out and don't use it on clients. The formula is ordinary: water, polymers and waxes, a basic mascara, nothing luxurious in the formula. But the brush is very comfortable, separates every lash beautifully and lengthens rather than volumises. Then I started removing my makeup and it really was a tubing mascara: it came off with just warm water, no panda eyes. A huge plus.</p>'''),
        ('lipstick', 'Lipstick', '''<p class="vtag v-yes">Worth it</p>
<p>I saved it for dessert. A classic creamy wax lipstick with a satin finish: soft but not shiny, unscented. The shade is amazing and it even goes on over blush. I lined my lips with the palette shadows and added glitter on top.</p>'''),
        ('ingredients', 'Ingredients and comedogenicity', '''<p>I had the ingredients of every product analysed. Nothing toxic, standard formulas like mid-range makeup. What surprised me most: the blush was the most comedogenic, not the powder or the foundation:</p>
''' + meter('An estimate from the ingredient analysis, not a lab test. Eyeshadow, mascara and lipstick have standard formulas.', [('Setting powder', 1, 'very low'), ('Cushion', 2, 'low to medium'), ('Blush', 3, 'medium to higher')])),
        ('wear', 'How it wore', '''<dl class="timeline">
<div><dt>After a while</dt><dd>No tightness, the base doesn't feel heavy. It started settling a little into expression lines, but I used a lot. When I smoothed it with a finger, it mattified again.</dd></div>
<div><dt>After 1.5 hours</dt><dd>The base holds: it hasn't slid, pilled or sunk into pores.</dd></div>
<div><dt>After 4 hours</dt><dd>The skin still looks great and nothing has pilled. The mascara then came off with just warm water.</dd></div>
</dl>'''),
    ],
    lessons_h='What to take away',
    lessons=[("Luxury packaging doesn't mean luxury makeup.", 'Catkin looks luxurious, is priced like mid-range and has standard formulas. The lipstick and mascara really do feel luxurious, though.'),
             ('Read formulas for your skin.', "If you're prone to comedones, watch the blush in particular. The cushion suits normal and dry skin better."),
             ('One soft palette can do the whole face.', "Eyeshadow, bronzer, contour, brows, lips and highlight. You won't get a bold eye from it, though.")],
    learn_h='Want to know which products suit you?',
    cta_note='In a <a href="/en/courses/">one-on-one makeup course</a> we go through your makeup, formulas and shades and build a kit you will actually use.',
    cta_btn=('View courses →', '/en/courses/'),
    cta_title='Professional makeup in Prague',
    cta_text='I test makeup across price points and only use what proves itself on clients: weddings, shoots and evenings.',
    cta_links=[('Nude makeup', '/en/nude-makeup/'), ('Evening makeup', '/en/evening-makeup/')],
    faq_h='Frequently asked questions',
    faq=[('Is Catkin luxury makeup?', 'No. The packaging feels luxurious, but the formulas are standard and prices are mid-range. The lipstick and mascara feel the most luxurious.'),
         ('Where can I buy Catkin?', f'On the official catkin.com website (25% off with the code {CODE}), on Shein and Chinese marketplaces; it is also available in the Czech Republic.'),
         ('Is Catkin makeup comedogenic?', 'According to the ingredient analysis, the blush is the most comedogenic (medium to higher), the cushion has a low to medium risk and the powder a very low one. No toxic ingredients were found.'),
         ('Is the Catkin cushion good for oily skin?', 'Rather not. It has a hydrating, silicone formula and some tackiness, so it suits normal and dry skin. Very oily skin will get shiny.'),
         ('How does the Catkin mascara come off?', 'Easily: it came off with just warm water, no panda eyes. A regular cleanser afterwards is enough.'),
         ('Is there a Catkin discount code?', f'{CODE}: 25% off on the official catkin.com website.')],
    bio='Makeup artist based in Prague since 2021. I do bridal, evening and commercial makeup and teach one-on-one courses. Every week on YouTube I show how I do makeup and which products I genuinely use.',
)

EXTRA = dict(products=PRODUCTS, brands=BRANDS, about=('Recenze Catkin', 'Catkin review'), video_name='Весь TikTok хвалить Catkin. Чи варта вона своїх грошей?')
