"""Одноразовий генератор сторінки /experiences/release/ (презентація релізу, 30.11.2026).

Бере каркас /experiences/conferences/ і підміняє кожен текст і картинку на свої (кожна заміна має збігтися
рівно один раз, інакше скрипт падає). Сценарії від власника: прослуховування альбому; презентація для преси;
реліз-вечірка; фанівська зустріч. Шість карток: прослуховування, показ для преси, артист між треками,
фанівська зустріч, реліз-вечірка, прослуховування на даху. Звук (треки чи мікс) дає артист, лейбл або їхній
звукорежисер, SILENT підключає його до передавача (рішення власника 30.11.2026). Про захист неопублікованої
музики від витоку НІЧОГО не обіцяємо. Діджея запрошує клієнт; портативний передавач із мікрофоном і плейлисти
дає SILENT. НЕ обіцяємо: повної тиші, студійної якості звуку, дальності сигналу, безпеки слуху.
Фото: inbox/release/gen → inbox/release/convert.py → images/release/.
Запуск: python3 tools/gen_release_page.py  (далі python3 tools/build_en.py)
УВАГА: запуск ПЕРЕЗАПИСУЄ сторінку; після ручних правок у ній його не запускати.
"""
import base64, io, os, re, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'experiences', 'conferences', 'index.html')
DST = os.path.join(ROOT, 'experiences', 'release', 'index.html')
IMG = '../../images/release/'

def lqip(name):
    im = Image.open(os.path.join(ROOT, 'images', 'release', name)).convert('RGB')
    im.thumbnail((24, 24))
    b = io.BytesIO(); im.save(b, 'WEBP', quality=40)
    return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()

# Фото: згенеровані в ChatGPT власника за референсом навушників; вихідники inbox/release/gen/.
LISTEN = 'proslukhovuvannia-albomu-v-navushnykakh.webp'        # 01 картка 3:2
STAGE = 'slukhachi-pered-stsenoiu-v-navushnykakh.webp'          # 02 «Чому» 2:3
PRESS = 'pokaz-relizu-dlia-presy.webp'                          # 03 картка 3:2
TALK = 'artyst-rozpovidaie-mizh-trekamy.webp'                   # 04 картка 3:2
PARTY = 'reliz-vechirka-v-navushnykakh.webp'                    # 05 картка 3:2
FANS = 'fanivska-zustrich-z-artystom.webp'                      # 06 картка 3:2
ROOF = 'proslukhovuvannia-na-dakhu.webp'                        # 07 картка 3:2
PORTRAIT = 'slukhachka-z-kelykhom-na-dyvani.webp'          # 08 квадрат («Чому» s-a)
JOURNALIST = 'zhurnalist-robyt-notatky.webp'                    # 09 квадрат («Чому» s-b)
G1 = 'druzi-slukhaiut-album-na-dyvani.webp'                     # 10–15 колаж 4:5
G2 = 'molodyi-slukhach-bilia-baru.webp'
G3 = 'slukhachka-z-chashkoiu-chaiu.webp'
G4 = 'druzi-tantsiuiut-na-reliz-vechirtsi.webp'
G5 = 'slukhachka-z-plativkoiu.webp'
G6 = 'slukhach-vidbyvaie-rytm.webp'
HANDOUT = 'vydacha-navushnykiv-na-vkhodi.webp'                  # 16 2:3 («Що входить» s-main)
MIC = 'artyst-z-mikrofonom-hovoryt-do-hostei.webp'              # 17 квадрат («Що входить» s-a)
TECH = 'tekhnik-pidkliuchaie-zvuk-do-peredavacha.webp'          # 18 4:5 («Що входить» s-b)
FINAL = 'reliz-vechirka-u-lofti.webp'                           # 19 16:9 («Як замовити»)

TITLE = 'Презентація релізу в навушниках: listening party | SILENT'
DESC = 'Презентація альбому чи синглу в бездротових навушниках: прослуховування для гостей і преси, фанівські зустрічі та реліз-вечірка. Київ і по Україні.'
OG_T = 'Презентація релізу в бездротових навушниках | SILENT'
OG_D = 'Гості слухають новий альбом у навушниках зблизька, без колонок і гомону залу. Після прослуховування починається реліз-вечірка.'
OG_ALT = 'Гості в затишному залі слухають новий альбом у бездротових навушниках SILENT'

s = open(SRC, encoding='utf-8').read()

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit('Очікував %d збіг(и), знайшов %d: %r' % (count, n, old[:90]))
    s = s.replace(old, new)

def rep_re(pat, new, count=1):
    global s
    s, n = re.subn(pat, new, s, flags=re.S)
    if n != count:
        sys.exit('Регулярка: очікував %d, знайшов %d: %r' % (count, n, pat[:90]))

# ---------- <head> ----------
old_title = 'Конференції в навушниках — Silent Disco під ключ | SILENT'
rep('<title>%s</title>' % old_title, '<title>%s</title>' % TITLE)
rep('"name": "%s"' % old_title, '"name": "%s"' % TITLE)
old_desc = 'Аудіосупровід конференцій, воркшопів і бізнес-заходів у бездротових навушниках. 3 аудіоканали, технічний супровід, Київ та виїзд по Україні.'
rep(old_desc, DESC, count=3)
rep('Конференції в навушниках — Silent Disco | SILENT', OG_T, count=2)
rep('Аудіосупровід доповідей, воркшопів і бізнес-заходів у бездротових навушниках SILENT. Київ і виїзд по Україні.', OG_D, count=2)
rep('images/conferences/og-conferences.jpg', 'images/release/og-release.jpg', count=2)
rep('Учасники конференції за столами в бездротових навушниках Silent Disco', OG_ALT, count=2)
rep('"name": "Конференції",', '"name": "Презентація релізу",')
rep('"name": "Silent Disco для конференцій"', '"name": "Бездротові навушники SILENT для презентації релізу"')
rep('"serviceType": "Silent disco"', '"serviceType": "Прослуховування альбому та реліз-вечірка в навушниках"')
rep('"name": "Організатори конференцій, форумів і бізнес-подій"', '"name": "Музиканти, лейбли, музичні менеджери та організатори презентацій"')
rep_re(r'"dateModified": "[0-9-]+"', '"dateModified": "2026-11-30"')
s = s.replace('https://silent.org.ua/experiences/conferences/', 'https://silent.org.ua/experiences/release/')
s = s.replace('https://silent.org.ua/en/experiences/conferences/', 'https://silent.org.ua/en/experiences/release/')
rep('<a href="/en/experiences/conferences/" hreflang="en" lang="en">EN</a>', '<a href="/en/experiences/release/" hreflang="en" lang="en">EN</a>')

# ---------- HERO ----------
rep('<span class="crumb-now">Конференції</span>', '<span class="crumb-now">Презентація релізу</span>')
rep('<h1 class="exp-title exp-title--long"><span class="t-lead">Бездротові навушники</span> <span class="t-sub">для конференцій та бізнес-заходів</span></h1>',
    '<h1 class="exp-title exp-title--long"><span class="t-lead">Презентація<br>релізу<br>в навушниках</span> <span class="t-sub">новий альбом звучить зблизька</span></h1>')
rep_re(r'<p class="exp-lead">Доповіді, воркшопи.*?</p>',
    '<p class="exp-lead">Гості слухають новий альбом чи сингл у бездротових навушниках, і музика не губиться в гомоні залу. Між треками артист говорить у мікрофон, а після прослуховування починається вечірка. SILENT привозить навушники, налаштовує канали й супроводжує захід.</p>')
rep('data-cta="conferences_hero_order">Обговорити конференцію</a>', 'data-cta="release_hero_order">Обговорити презентацію</a>')
rep('<span class="f-txt"><b>3 аудіоканали</b> <span>Стандартний формат.</span></span>',
    '<span class="f-txt"><b>Голос артиста</b> <span>у мікрофон між треками.</span></span>')

gal1 = [(G1, '50% 40%'), (G2, '50% 40%'), (G3, '50% 40%')]
gal2 = [(G4, '50% 40%'), (G5, '50% 40%'), (G6, '50% 40%')]
def col(items):
    return '\n'.join('        <img style="object-position:%s" width="640" height="640" src="%s%s" alt="">' % (pos, IMG, n) for n, pos in items * 2)
rep_re(r'(<div class="gallery-col gallery-col-1">\n).*?(\n      </div>\n      <div class="gallery-col gallery-col-2">\n).*?(\n      </div>\n    </div>\n  </div>\n</section>)',
       r'\g<1>' + col(gal1).replace('\\', '\\\\') + r'\g<2>' + col(gal2).replace('\\', '\\\\') + r'\g<3>')

# ---------- Чому навушники ----------
rep('<!-- ТИХИЙ ЗВУК НА КОНФЕРЕНЦІЇ: знімки ліворуч, текст праворуч -->\n<section class="exp-section exp-story" id="conferences">',
    '<!-- ЧОМУ НАВУШНИКИ НА ПРЕЗЕНТАЦІЇ РЕЛІЗУ: знімки ліворуч, текст праворуч -->\n<section class="exp-section exp-story" id="release">')
rep('src="../../images/conferences/konferentsiya-velyka-zala-zi-stsenoyu.webp" alt="Велика конференц-зала зі сценою, учасники слухають доповідь у навушниках Silent Disco"',
    'src="%s%s" alt="Слухачі в навушниках SILENT стоять перед невеликою сценою, де виступає музикант"' % (IMG, STAGE))
rep('class="s-a" src="../../images/conferences/konferentsiya-uchasnyky-za-stolamy-v-navushnykakh.webp" alt="Учасники конференції за столами слухають доповідь у навушниках Silent Disco"',
    'class="s-a" src="%s%s" alt="Жінка з келихом на дивані усміхається, слухаючи новий альбом у навушниках SILENT"' % (IMG, PORTRAIT))
rep('class="s-b" src="../../images/conferences/konferentsiya-pereklad-v-navushnykakh.webp" alt="Учасниця конференції з бейджем налаштовує бездротові навушники Silent Disco"',
    'class="s-b" src="%s%s" alt="Журналіст у навушниках SILENT робить нотатки під час прослуховування релізу"' % (IMG, JOURNALIST))
rep_re(r'<h2 class="exp-h2">Коли звичайного звуку недостатньо</h2>.*?<p class="story-sub story-close">.*?</p>',
    '<h2 class="exp-h2">Коли музику хочеться почути, а не перекричати</h2>\n'
    '      <p>На презентацію релізу гості приходять заради музики. Але в барі чи клубі звук із колонок змішується з розмовами й дзвоном келихів, і тихі деталі треку губляться.</p>\n'
    '      <p>У навушниках SILENT кожен гість чує реліз зблизька: голос, аранжування, паузи. Гучність кожен обирає сам, а щоб обговорити трек із сусідом, досить зняти навушники.</p>\n'
    '      <p>Між треками артист може розповісти про пісні в мікрофон, і його почують усі. Коли прослуховування закінчиться, ті самі навушники стануть танцполом: на одному каналі новий реліз, на інших діджей чи плейлисти.</p>\n'
    '      <p class="story-sub story-close">Музика зблизька. Голос артиста. Вечірка після.</p>')

# ---------- Сценарії ----------
rep('<h2 class="exp-h2">Як використовувати SILENT на конференції</h2>', '<h2 class="exp-h2">Як провести презентацію релізу в навушниках</h2>')
cards = [
    (LISTEN, '50% 45%', 'Гості на диванах у затишному залі слухають новий альбом у навушниках SILENT', 'Прослуховування альбому',
     'Гості сідають у затишному залі й слухають новий альбом від першого треку до останнього, без колонок і гомону.'),
    (PRESS, '50% 45%', 'Журналісти за довгим столом слухають реліз у навушниках SILENT і роблять нотатки', 'Показ для преси',
     'Закрите прослуховування для журналістів, блогерів і партнерів: кожен слухає уважно й може робити нотатки.'),
    (TALK, '50% 45%', 'Музикант із мікрофоном-гарнітурою розповідає слухачам у навушниках SILENT про пісні', 'Артист між треками',
     'Артист говорить у мікрофон і розповідає, як народжувалась пісня. Голос звучить у тих самих навушниках, що й музика.'),
    (FANS, '50% 45%', 'Музикант спілкується з фанами в магазині платівок, у фанів навушники SILENT', 'Фанівська зустріч',
     'Камерне прослуховування для фанклубу, а після нього розмова з артистом і спільні фото.'),
    (PARTY, '50% 45%', 'Гості танцюють на реліз-вечірці в лофті у світних навушниках SILENT двох кольорів', 'Реліз-вечірка',
     'Після прослуховування гості танцюють: на одному каналі новий реліз, на інших діджей чи плейлисти SILENT.'),
    (ROOF, '50% 45%', 'Гості на даху на заході сонця слухають альбом у навушниках SILENT', 'Прослуховування на даху',
     'Тераса чи дах на заході сонця: музика звучить лише в навушниках гостей і не розноситься навколо.'),
]
arts = []
for img, pos, alt, h3, p in cards:
    arts.append('      <article class="uc-card scen-card reveal">\n        <div class="uc-media">\n'
                '          <img src="%s%s" style="--lqip:url(%s);object-position:%s" width="640" height="640" alt="%s" loading="lazy" decoding="async">\n'
                '        </div>\n        <div class="uc-body">\n          <h3>%s</h3>\n          <p>%s</p>\n        </div>\n      </article>'
                % (IMG, img, lqip(img), pos, alt, h3, p))
rep_re(r'(<div class="scen-cards scen-cards--six">\n).*?(\n    </div>\n  </div>\n</section>\n\n<!-- ЯК ЦЕ ПРАЦЮЄ)',
       r'\g<1>' + '\n'.join(arts).replace('\\', '\\\\') + r'\g<2>')

# ---------- Як це працює ----------
rep('<h2 class="exp-h2">Що дає формат конференції в навушниках</h2>', '<h2 class="exp-h2">Як працюють навушники на презентації</h2>')
rep_re(r'(<h2 class="exp-h2">Як працюють навушники на презентації</h2>\n      <ol class="gear-steps">\n).*?(\n      </ol>)',
    r'\g<1>'
    '        <li><b>Звук від артиста</b> <span>Треки чи готовий мікс дає артист або лейбл, а SILENT підключає їх до передавача. Музика йде прямо в бездротові навушники гостей.</span></li>\n'
    '        <li><b>Голос між треками</b> <span>SILENT дає портативний передавач із мікрофоном. Артист чи ведучий говорить, і гості чують його в навушниках.</span></li>\n'
    '        <li><b>Три канали для вечірки</b> <span>Після прослуховування на одному каналі реліз, на інших діджей чи плейлисти. Гість перемикає канал одним дотиком.</span></li>\n'
    '        <li><b>Гучність у кожного своя</b> <span>У навушниках є регулятор гучності. Щоб обговорити трек, навушники можна зняти.</span></li>'
    r'\g<2>')

# ---------- Що входить ----------
rep('<h2 class="exp-h2">Організацію аудіоформату беремо на себе</h2>', '<h2 class="exp-h2">Звук презентації беремо на себе</h2>')
rep('<p><a href="/">SILENT</a> — це не просто навушники. Ми організовуємо технічну частину аудіоформату, щоб вам не довелося самостійно розбиратися з обладнанням.</p>',
    '<p>Ви готуєте реліз і запрошуєте гостей, а <a href="/">SILENT</a> відповідає за те, щоб кожен почув музику: навушники, канали й супровід.</p>')
rep_re(r'(<ul class="gear-steps gear-steps--plain">\n).*?(\n      </ul>)',
    r'\g<1>'
    '        <li><span>бездротові навушники для гостей із регулятором гучності;</span></li>\n'
    '        <li><span>підключення треків артиста чи лейблу до передавача;</span></li>\n'
    '        <li><span>портативний передавач із мікрофоном для артиста чи ведучого;</span></li>\n'
    '        <li><span>до трьох каналів для вечірки: реліз, діджей, плейлисти SILENT;</span></li>\n'
    '        <li><span>видача навушників на вході й збір після заходу;</span></li>\n'
    '        <li><span>технічний супровід протягом заходу.</span></li>'
    r'\g<2>')
rep('class="s-main" src="../../images/conferences/konferentsiya-hala-vecheria-stoly.webp" alt="Накриті столи в залі, на столах бездротові навушники Silent Disco"',
    'class="s-main" src="%s%s" alt="На вході до музичного залу гостю видають бездротові навушники SILENT"' % (IMG, HANDOUT))
rep('class="s-a" src="../../images/conferences/konferentsiya-audytoriya-v-synikh-navushnykakh.webp" alt="Повна зала учасників конференції слухає виступ у світних синіх навушниках Silent Disco"',
    'class="s-a" src="%s%s" alt="Музикант із мікрофоном-гарнітурою говорить до гостей, на поясі портативний передавач"' % (IMG, MIC))
rep('class="s-b" src="../../images/conferences/konferentsiya-velyka-zala-z-navushnykamy-na-stiltsyakh.webp" alt="Велика конференц-зала: на кожному стільці висять сині навушники Silent Disco, на сцені три екрани"',
    'class="s-b" src="%s%s" alt="Технік SILENT підключає звук із ноутбука звукорежисера до передавача"' % (IMG, TECH))

# ---------- Як замовити ----------
rep('<h2 class="exp-h2">Від планування до готового аудіорішення</h2>', '<h2 class="exp-h2">Від дати до першого треку</h2>')
rep('<p class="process-lead reveal">Починаємо з вашої програми, простору та кількості учасників. На цій основі визначаємо, яка конфігурація SILENT підійде для події.</p>',
    '<p class="process-lead reveal">Починаємо з формату презентації, місця й кількості гостей. На цій основі підбираємо комплект і канали.</p>')
rep('src="../../images/conferences/konferentsiya-afterparty-v-atriumi.webp" alt="Вечірня подія в атріумі: гості слухають музику в навушниках Silent Disco"',
    'src="%s%s" alt="Реліз-вечірка в лофті: гості танцюють під гірляндами у світних навушниках SILENT"' % (IMG, FINAL))
rep('<p>Дізнаємося дату, локацію, кількість гостей, формат конференції та потреби в аудіосупроводі.</p>',
    '<p>Дізнаємося дату, місце, формат (прослуховування, показ для преси, вечірка) і орієнтовну кількість гостей.</p>')
rep('<h3>Узгоджуємо конфігурацію</h3>\n        <p>Визначаємо кількість навушників, джерела звуку, канали та технічні умови.</p>',
    '<h3>Узгоджуємо комплект</h3>\n        <p>Визначаємо кількість навушників, канали, мікрофон для артиста й те, як ви передасте нам треки.</p>')
rep('<p>Погоджуємо логістику, час монтажу та організацію видачі навушників.</p>',
    '<p>Погоджуємо логістику, час налаштування й порядок видачі навушників гостям.</p>')
rep('<h3>Супроводжуємо подію</h3>\n        <p>Встановлюємо систему, перевіряємо її роботу, забезпечуємо технічний супровід і збираємо обладнання після завершення відповідно до узгодженого пакета.</p>',
    '<h3>Супроводжуємо захід</h3>\n        <p>Підключаємо звук, перевіряємо його разом із вашою командою, видаємо навушники й збираємо комплект після заходу відповідно до узгодженого пакета.</p>')
rep('data-cta="conferences_process_order">Обговорити конференцію</a>', 'data-cta="release_process_order">Обговорити презентацію</a>')

# ---------- Стрічка форматів ----------
rep('id="more" data-default-cat="business"', 'id="more" data-default-cat="culture"')
rep('<!-- UC-STRIP:START exclude="Конференції" -->', '<!-- UC-STRIP:START exclude="Презентація релізу" -->')
rep_re(r'<p class="section-lead reveal">SILENT працює не лише для конференцій\..*?</p>',
    '<p class="section-lead reveal">Презентація релізу лише один із форматів. У розділі «<a href="/experiences/">Тихі враження</a>» зібрано інші: <a href="/experiences/chamber-concerts/">камерні концерти</a>, <a href="/experiences/dj-set/">діджей-сет наживо</a>, <a href="/experiences/brand-activation/">бренд-активації</a> і <a href="/experiences/festivals/">фестивалі</a>. Поради шукайте в <a href="/blog/">блозі</a>: <a href="/blog/dj-set-u-navushnykakh/">діджей-сет у навушниках</a> і <a href="/blog/afterparty-festyvalyu/">афтерпаті фестивалю</a>.</p>')

# ---------- FAQ ----------
rep('Поширені запитання про Silent Disco для конференцій', 'Поширені запитання про презентацію релізу в навушниках')
Q = [
 ('Хто дає музику для прослуховування?', 'Треки чи готовий мікс дає артист, лейбл або їхній звукорежисер. SILENT підключає звук до передавача, видає гостям навушники й супроводжує захід.', ''),
 ('Чи може артист говорити між треками?', 'Так. SILENT дає портативний передавач із мікрофоном, і голос артиста звучить у тих самих навушниках, що й музика. Попередьте команду заздалегідь, ми налаштуємо.', ''),
 ('Чи можна після прослуховування влаштувати вечірку?', 'Так. Каналів три: на одному можна лишити новий реліз, на інших діджей чи плейлисти SILENT. Діджея запрошуєте ви, а гості самі перемикають канали одним дотиком.', ''),
 ('Де можна провести презентацію?', 'У барі, клубі, студії, магазині платівок, лофті чи на терасі. Колонки не потрібні, бо музика звучить у навушниках. Чи можна проводити подію в приміщенні, вирішує його власник.', ''),
 ('Скільки коштує презентація релізу в навушниках?', 'Базовий орієнтир: від 12 000 грн за 40 навушників на 4 години. Фінальна вартість залежить від дати, локації, тривалості та кількості навушників.', 'calc'),
 ('Чи працюєте ви за межами Києва?', 'Так, SILENT працює в Києві та виїжджає по Україні. Вартість і можливість виїзду узгоджуємо з урахуванням локації та дати.', 'date'),
 ('Скільки часу потрібно на налаштування?', 'Близько 30 хвилин на місці. Звук перевіряємо разом із вашою командою до приходу гостей.', ''),
 ('Чи можна налаштувати гучність у навушниках?', 'Так. У навушниках є регулятор та обмежувач гучності, а кожен гість налаштовує рівень звуку для себе. Обмежувач допомагає контролювати рівень звуку, але не є гарантією абсолютної безпеки для слуху.', ''),
]
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="m13 6 6 6-6 6"/></svg>'
PLUS = '<div class="faq-icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M5 12h14"/><path d="M12 5v14"/></svg></div>'
def item(i, q, a, cta):
    extra = ''
    if cta == 'calc': extra = '<a href="#price" class="faq-cta" data-cta="release_faq_calculator">Порахувати вартість%s</a>' % ARROW
    if cta == 'date': extra = '<a href="#book" class="faq-cta" data-cta="release_faq_check_date">Перевірити дату%s</a>' % ARROW
    return ('        <div class="faq-item reveal">\n'
            '          <div class="faq-q" role="button" tabindex="0" aria-expanded="false" aria-controls="bq%d"><h3>%s</h3>%s</div>\n'
            '          <div class="faq-a" id="bq%d" role="region"><p>%s</p>%s</div>\n        </div>' % (i, q, PLUS, i, a, extra))
left = '\n'.join(item(i + 1, *Q[i]) for i in range(4)); right = '\n'.join(item(i + 1, *Q[i]) for i in range(4, 8))
rep_re(r'(<div class="faq-list">\n      <div class="faq-col">\n).*?(\n      </div>\n      <div class="faq-col">\n).*?(\n      </div>\n    </div>\n    <div class="faq-more">)',
       r'\g<1>' + left.replace('\\', '\\\\') + r'\g<2>' + right.replace('\\', '\\\\') + r'\g<3>')

# ---------- Калькулятор, заклик, форма ----------
rep('<h2>Скільки коштує SILENT для конференції</h2>', '<h2>Скільки коштує презентація релізу в навушниках</h2>')
rep('<p>Для стандартного формату скористайтеся калькулятором. Якщо потрібні додаткові аудіопотоки, переклад чи особливі технічні вимоги, вартість узгоджуємо індивідуально.</p>',
    '<p>Для стандартного формату скористайтеся калькулятором: база розрахована на 40 навушників і 4 години. Якщо потрібні додаткові передавачі чи особливі умови, вартість узгоджуємо індивідуально.</p>')
rep('<h2>Плануєте конференцію? Обговорімо аудіоформат</h2>', '<h2>Готуєте реліз? Обговорімо презентацію</h2>')
rep('<p>Розкажіть про вашу подію, програму та локацію. Ми допоможемо визначити, чи підійде SILENT для вашого формату, і запропонуємо наступний крок.</p>',
    '<p>Розкажіть про реліз, місце й кількість гостей. Ми підкажемо, як організувати звук і вечірку в навушниках, і запропонуємо наступний крок.</p>')
rep('<p>Дата, локація та приблизна кількість учасників — цього достатньо, щоб почати розмову.</p>',
    '<p>Щоб почати розмову, досить дати, місця, формату презентації й приблизної кількості гостей.</p>')
rep('<h2>Обговорити <span class="em">Silent Disco</span> для конференції</h2>', '<h2>Обговорити <span class="em">навушники</span> для презентації релізу</h2>')
rep('<option selected>Конференція</option>', '<option>Конференція</option>\n                <option selected>Презентація релізу</option>')

# ---------- контроль ----------
a = s.index('<!-- HERO:'); b = s.index('<!-- Список роликів')
left_over = re.findall(r'.{0,40}(?:воркшоп|аудіосупровід|Аудіосупровід|Конференції в навушниках|Silent Disco для конференц|приносите|принесіть).{0,40}', s[a:b])
if left_over:
    sys.exit('Лишилися тексти каркаса:\n' + '\n'.join(left_over))
os.makedirs(os.path.dirname(DST), exist_ok=True)
open(DST, 'w', encoding='utf-8').write(s)
print('OK ->', DST, len(s))
