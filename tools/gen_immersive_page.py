"""Одноразовий генератор сторінки /experiences/immersive-theatre/ (іммерсивні театри, 30.11.2026).

Бере каркас /experiences/conferences/ і підміняє кожен текст і картинку на свої (кожна заміна має збігтися
рівно один раз, інакше скрипт падає). Формат (власник, 30.11.2026, друга версія): іммерсивна
АУДІОвистава. Театр сам записує аудіодоріжку (голоси, музика, звуки), глядачі слухають її в навушниках у справжніх
місцях (центр міста, магазин чи кав'ярня, парк, набережна) і стають свідками й пасивними учасниками подій. Мікрофонів
акторам SILENT НЕ дає (перша версія з мікрофонами відкинута). SILENT підключає доріжку до передавача. Чотири картки, сітка
.scen-cards (як на «Модних показах»). НЕ обіцяємо: дальності сигналу, повної тиші довкола, дозволу на
виставу в місті, безпеки слуху. Тексти за скілом humanizer.
Фото: inbox/immersive-theatre/gen → inbox/immersive-theatre/convert.py → images/immersive-theatre/.
Запуск: python3 tools/gen_immersive_page.py  (далі python3 tools/build_en.py)
УВАГА: запуск ПЕРЕЗАПИСУЄ сторінку; після ручних правок у ній його не запускати.
"""
import base64, io, os, re, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'experiences', 'conferences', 'index.html')
DST = os.path.join(ROOT, 'experiences', 'immersive-theatre', 'index.html')
IMG = '../../images/immersive-theatre/'

def lqip(name):
    im = Image.open(os.path.join(ROOT, 'images', 'immersive-theatre', name)).convert('RGB')
    im.thumbnail((24, 24))
    b = io.BytesIO(); im.save(b, 'WEBP', quality=40)
    return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()

# Фото: згенеровані в ChatGPT власника за референсом навушників; вихідники inbox/immersive-theatre/gen/.
CITY = 'vystava-v-tsentri-mista.webp'                # 01 картка 3:2
STREET = 'hliadachi-na-naberezhnii-vnochi.webp'                 # 02 «Чому» 2:3
WALK = 'vystava-u-mahazyni.webp'                   # 03 картка 3:2
FACTORY = 'vystava-na-naberezhnii.webp'                   # 04 картка 3:2
VOICE = 'hliadachka-vseredyni-podii.webp'             # 05 картка 3:2
PORTRAIT = 'hliadachka-u-dvori.webp'                        # 08 квадрат («Чому» s-a)
VIEWER = 'hliadach-na-vulytsi.webp'                         # 09 квадрат («Чому» s-b)
G1 = 'podruhy-dyvliatsia-vystavu.webp'                      # 10–15 колаж 4:5
G2 = 'molodyi-hliadach-u-parku.webp'
G3 = 'hliadachka-iz-sharfom.webp'
G4 = 'hliadachka-ide-za-aktorom.webp'
G5 = 'para-hliadachiv-u-dvori.webp'
G6 = 'pidlitok-iz-batkom-na-vystavi.webp'
HANDOUT = 'vydacha-navushnykiv-pered-vystavoiu.webp'        # 16 2:3 («Що входить» s-main)
MIC = 'hliadachka-i-stsena-na-lavtsi.webp'                           # 17 квадрат («Що входить» s-a)
TECH = 'tekhnik-pidkliuchaie-dorizhku.webp'               # 18 4:5 («Що входить» s-b)
FINAL = 'vystava-na-ploshchi.webp'                # 19 16:9 («Як замовити»)

TITLE = 'Іммерсивний театр у навушниках: вистава в місті | SILENT'
DESC = 'Іммерсивна аудіовистава в бездротових навушниках: глядачі слухають доріжку театру й стають учасниками подій у центрі міста, магазині, парку чи на набережній.'
OG_T = 'Іммерсивний театр у бездротових навушниках | SILENT'
OG_D = 'Театр записує аудіодоріжку, а глядачі в навушниках опиняються всередині вистави просто посеред міста.'
OG_ALT = 'Глядачі в навушниках SILENT стоять на вулиці в центрі міста й дивляться сцену біля кав’ярні'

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
rep('images/conferences/og-conferences.jpg', 'images/immersive-theatre/og-immersive-theatre.jpg', count=2)
rep('Учасники конференції за столами в бездротових навушниках Silent Disco', OG_ALT, count=2)
rep('"name": "Конференції",', '"name": "Іммерсивні театри",')
rep('"name": "Silent Disco для конференцій"', '"name": "Бездротові навушники SILENT для іммерсивних вистав"')
rep('"serviceType": "Silent disco"', '"serviceType": "Аудіодоріжка вистави в навушниках глядачів"')
rep('"name": "Організатори конференцій, форумів і бізнес-подій"', '"name": "Незалежні театри, режисери й продюсери вистав"')
rep_re(r'"dateModified": "[0-9-]+"', '"dateModified": "2026-11-30"')
s = s.replace('https://silent.org.ua/experiences/conferences/', 'https://silent.org.ua/experiences/immersive-theatre/')
s = s.replace('https://silent.org.ua/en/experiences/conferences/', 'https://silent.org.ua/en/experiences/immersive-theatre/')
rep('<a href="/en/experiences/conferences/" hreflang="en" lang="en">EN</a>', '<a href="/en/experiences/immersive-theatre/" hreflang="en" lang="en">EN</a>')

# ---------- HERO ----------
rep('<span class="crumb-now">Конференції</span>', '<span class="crumb-now">Іммерсивні театри</span>')
rep('<h1 class="exp-title exp-title--long"><span class="t-lead">Бездротові навушники</span> <span class="t-sub">для конференцій та бізнес-заходів</span></h1>',
    '<h1 class="exp-title exp-title--long"><span class="t-lead">Іммерсивний<br>театр<br>у навушниках</span> <span class="t-sub">глядач усередині вистави</span></h1>')
rep_re(r'<p class="exp-lead">Доповіді, воркшопи.*?</p>',
    '<p class="exp-lead">Театр записує аудіодоріжку вистави, а глядачі слухають її в бездротових навушниках і опиняються всередині подій: на вулиці в центрі міста, у магазині, в парку чи на набережній. Вони стоять поруч із подіями, як випадкові свідки, і стають частиною історії. SILENT привозить навушники, підключає доріжку й супроводжує виставу.</p>')
rep('data-cta="conferences_hero_order">Обговорити конференцію</a>', 'data-cta="immersive_hero_order">Обговорити виставу</a>')
rep('<span class="f-txt"><b>3 аудіоканали</b> <span>Стандартний формат.</span></span>',
    '<span class="f-txt"><b>Аудіовистава</b> <span>у навушниках кожного.</span></span>')

gal1 = [(G1, '50% 40%'), (G2, '50% 40%'), (G3, '50% 40%')]
gal2 = [(G4, '50% 40%'), (G5, '50% 40%'), (G6, '50% 40%')]
def col(items):
    return '\n'.join('        <img style="object-position:%s" width="640" height="640" src="%s%s" alt="">' % (pos, IMG, n) for n, pos in items * 2)
rep_re(r'(<div class="gallery-col gallery-col-1">\n).*?(\n      </div>\n      <div class="gallery-col gallery-col-2">\n).*?(\n      </div>\n    </div>\n  </div>\n</section>)',
       r'\g<1>' + col(gal1).replace('\\', '\\\\') + r'\g<2>' + col(gal2).replace('\\', '\\\\') + r'\g<3>')

# ---------- Чому навушники ----------
rep('<!-- ТИХИЙ ЗВУК НА КОНФЕРЕНЦІЇ: знімки ліворуч, текст праворуч -->\n<section class="exp-section exp-story" id="conferences">',
    '<!-- ЧОМУ НАВУШНИКИ НА ІММЕРСИВНІЙ ВИСТАВІ: знімки ліворуч, текст праворуч -->\n<section class="exp-section exp-story" id="immersive">')
rep('src="../../images/conferences/konferentsiya-velyka-zala-zi-stsenoyu.webp" alt="Велика конференц-зала зі сценою, учасники слухають доповідь у навушниках Silent Disco"',
    'src="%s%s" alt="Глядачі в навушниках SILENT уночі на набережній дивляться на акторку біля поруччя"' % (IMG, STREET))
rep('class="s-a" src="../../images/conferences/konferentsiya-uchasnyky-za-stolamy-v-navushnykakh.webp" alt="Учасники конференції за столами слухають доповідь у навушниках Silent Disco"',
    'class="s-a" src="%s%s" alt="Глядачка в навушниках SILENT уважно дивиться аудіовиставу на вулиці"' % (IMG, PORTRAIT))
rep('class="s-b" src="../../images/conferences/konferentsiya-pereklad-v-navushnykakh.webp" alt="Учасниця конференції з бейджем налаштовує бездротові навушники Silent Disco"',
    'class="s-b" src="%s%s" alt="Глядач у навушниках SILENT з усмішкою стежить за подіями вистави на вулиці"' % (IMG, VIEWER))
rep_re(r'<h2 class="exp-h2">Коли звичайного звуку недостатньо</h2>.*?<p class="story-sub story-close">.*?</p>',
    '<h2 class="exp-h2">Коли вистава відбувається просто посеред міста</h2>\n'
    '      <p>В іммерсивній аудіовиставі сценою стає саме місто: вулиця в центрі, магазин, парк, набережна. Театр заздалегідь записує доріжку з голосами, музикою й звуками, а актори грають серед справжнього життя довкола.</p>\n'
    '      <p>Глядачі слухають доріжку в навушниках SILENT і чують те, чого не чують перехожі: думки героїв, діалоги, музику моменту. Звичайна вулиця для них стає місцем подій, а вони самі опиняються всередині історії.</p>\n'
    '      <p>Колонки тут не потрібні, і місто довкола живе своїм життям. Кожен глядач сам обирає гучність, а йти слідом за подіями можна вільно, бо навушники бездротові.</p>\n'
    '      <p class="story-sub story-close">Сценою стає саме місто, а глядач стає свідком і учасником подій.</p>')

# ---------- Сценарії: чотири картки ----------
rep('<h2 class="exp-h2">Як використовувати SILENT на конференції</h2>', '<h2 class="exp-h2">Де відбувається іммерсивна аудіовистава</h2>')
cards = [
    (CITY, '50% 40%', 'Двоє акторів грають сцену біля кав’ярні в центрі міста, глядачі в навушниках SILENT стоять поруч, як перехожі', 'Центр міста',
     'Вулиця, площа чи двір: актори грають серед перехожих, а глядачі в навушниках знають, що відбувається, і стоять поруч, як свідки.'),
    (WALK, '50% 40%', 'Сцена між продавцем і покупцем у маленькому магазині, глядачі в навушниках SILENT стоять між полицями', 'Магазин чи кав’ярня',
     'Глядачі заходять як звичайні відвідувачі, а сцена розгортається між полицями чи за сусіднім столиком.'),
    (FACTORY, '50% 40%', 'Актор повільно йде набережною на заході сонця, група глядачів у навушниках SILENT іде слідом', 'Парк і набережна',
     'Доріжка веде глядачів маршрутом: сцени змінюють одна одну, а місто стає декорацією.'),
    (VOICE, '50% 40%', 'Актор пробігає повз глядачку в навушниках SILENT на вечірній вулиці, вона обертається йому вслід', 'Глядач усередині історії',
     'Голос у навушниках може звертатися до глядача й підказувати, куди дивитися, тож він стає пасивним учасником подій.'),
]
arts = []
for img, pos, alt, h3, p in cards:
    arts.append('      <article class="uc-card scen-card reveal">\n        <div class="uc-media">\n'
                '          <img src="%s%s" style="--lqip:url(%s);object-position:%s" width="640" height="640" alt="%s" loading="lazy" decoding="async">\n'
                '        </div>\n        <div class="uc-body">\n          <h3>%s</h3>\n          <p>%s</p>\n        </div>\n      </article>'
                % (IMG, img, lqip(img), pos, alt, h3, p))
rep_re(r'<div class="scen-cards scen-cards--six">\n.*?(\n    </div>\n  </div>\n</section>\n\n<!-- ЯК ЦЕ ПРАЦЮЄ)',
       '<div class="scen-cards">\n' + '\n'.join(arts).replace('\\', '\\\\') + r'\g<1>')

# ---------- Як це працює ----------
rep('<h2 class="exp-h2">Що дає формат конференції в навушниках</h2>', '<h2 class="exp-h2">Як працюють навушники на виставі</h2>')
rep_re(r'(<h2 class="exp-h2">Як працюють навушники на виставі</h2>\n      <ol class="gear-steps">\n).*?(\n      </ol>)',
    r'\g<1>'
    '        <li><b>Доріжка від театру</b> <span>Театр записує аудіодоріжку вистави: голоси, музику, звуки. SILENT підключає її до передавача.</span></li>\n'
    '        <li><b>Одна історія для всіх</b> <span>Доріжка звучить у бездротових навушниках усіх глядачів одночасно, тож події довкола вони переживають разом.</span></li>\n'
    '        <li><b>Глядачі вільно рухаються</b> <span>Навушники бездротові, тож глядачі можуть стояти, сидіти чи йти маршрутом слідом за подіями.</span></li>\n'
    '        <li><b>Гучність у кожного своя</b> <span>У навушниках є регулятор гучності. Щоб перекинутися словом, навушники можна зняти.</span></li>'
    r'\g<2>')

# ---------- Що входить ----------
rep('<h2 class="exp-h2">Організацію аудіоформату беремо на себе</h2>', '<h2 class="exp-h2">Звук вистави беремо на себе</h2>')
rep('<p><a href="/">SILENT</a> — це не просто навушники. Ми організовуємо технічну частину аудіоформату, щоб вам не довелося самостійно розбиратися з обладнанням.</p>',
    '<p>Ви створюєте виставу й записуєте доріжку, а <a href="/">SILENT</a> відповідає за те, щоб кожен глядач її почув: навушники, передавач і супровід.</p>')
rep_re(r'(<ul class="gear-steps gear-steps--plain">\n).*?(\n      </ul>)',
    r'\g<1>'
    '        <li><span>бездротові навушники для глядачів із регулятором гучності;</span></li>\n'
    '        <li><span>підключення аудіодоріжки вистави до передавача;</span></li>\n'
    '        <li><span>видача навушників перед виставою й збір після неї;</span></li>\n'
    '        <li><span>технічний супровід протягом вистави.</span></li>'
    r'\g<2>')
rep('class="s-main" src="../../images/conferences/konferentsiya-hala-vecheria-stoly.webp" alt="Накриті столи в залі, на столах бездротові навушники Silent Disco"',
    'class="s-main" src="%s%s" alt="Перед аудіовиставою глядачу видають бездротові навушники SILENT"' % (IMG, HANDOUT))
rep('class="s-a" src="../../images/conferences/konferentsiya-audytoriya-v-synikh-navushnykakh.webp" alt="Повна зала учасників конференції слухає виступ у світних синіх навушниках Silent Disco"',
    'class="s-a" src="%s%s" alt="Глядачка в навушниках SILENT у парку спостерігає сцену з акторкою на лавці"' % (IMG, MIC))
rep('class="s-b" src="../../images/conferences/konferentsiya-velyka-zala-z-navushnykamy-na-stiltsyakh.webp" alt="Велика конференц-зала: на кожному стільці висять сині навушники Silent Disco, на сцені три екрани"',
    'class="s-b" src="%s%s" alt="Технік SILENT підключає аудіодоріжку театру до передавача"' % (IMG, TECH))

# ---------- Як замовити ----------
rep('<h2 class="exp-h2">Від планування до готового аудіорішення</h2>', '<h2 class="exp-h2">Від задуму до першої сцени</h2>')
rep('<p class="process-lead reveal">Починаємо з вашої програми, простору та кількості учасників. На цій основі визначаємо, яка конфігурація SILENT підійде для події.</p>',
    '<p class="process-lead reveal">Починаємо з місця чи маршруту вистави й кількості глядачів. На цій основі підбираємо комплект навушників.</p>')
rep('src="../../images/conferences/konferentsiya-afterparty-v-atriumi.webp" alt="Вечірня подія в атріумі: гості слухають музику в навушниках Silent Disco"',
    'src="%s%s" alt="Аудіовистава на площі: глядачі в навушниках SILENT стоять гуртом і дивляться сцену посеред міста"' % (IMG, FINAL))
rep('<p>Дізнаємося дату, локацію, кількість гостей, формат конференції та потреби в аудіосупроводі.</p>',
    '<p>Дізнаємося дату, місце чи маршрут вистави й орієнтовну кількість глядачів.</p>')
rep('<h3>Узгоджуємо конфігурацію</h3>\n        <p>Визначаємо кількість навушників, джерела звуку, канали та технічні умови.</p>',
    '<h3>Узгоджуємо комплект</h3>\n        <p>Визначаємо кількість навушників і те, як ви передасте нам аудіодоріжку вистави.</p>')
rep('<p>Погоджуємо логістику, час монтажу та організацію видачі навушників.</p>',
    '<p>Погоджуємо логістику, час налаштування й порядок видачі навушників глядачам.</p>')
rep('<h3>Супроводжуємо подію</h3>\n        <p>Встановлюємо систему, перевіряємо її роботу, забезпечуємо технічний супровід і збираємо обладнання після завершення відповідно до узгодженого пакета.</p>',
    '<h3>Супроводжуємо виставу</h3>\n        <p>Підключаємо доріжку, перевіряємо звук разом із вашою командою, видаємо навушники й збираємо комплект після вистави відповідно до узгодженого пакета.</p>')
rep('data-cta="conferences_process_order">Обговорити конференцію</a>', 'data-cta="immersive_process_order">Обговорити виставу</a>')

# ---------- Стрічка форматів ----------
rep('id="more" data-default-cat="business"', 'id="more" data-default-cat="culture"')
rep('<!-- UC-STRIP:START exclude="Конференції" -->', '<!-- UC-STRIP:START exclude="Іммерсивні театри" -->')
rep_re(r'<p class="section-lead reveal">SILENT працює не лише для конференцій\..*?</p>',
    '<p class="section-lead reveal">Іммерсивний театр лише один із форматів. У розділі «<a href="/experiences/">Тихі враження</a>» є й інші: <a href="/experiences/museums/">музеї та галереї</a>, <a href="/experiences/tours/">екскурсії з радіогідом</a>, <a href="/experiences/runs-walks/">забіги та прогулянки</a> і <a href="/experiences/chamber-concerts/">камерні концерти</a>. Поради шукайте в <a href="/blog/">блозі</a>: <a href="/blog/radiohid-dlia-ekskursii/">радіогід для екскурсії</a> і <a href="/blog/tantsiuvalna-prohulianka-mistom/">танцювальна прогулянка містом</a>.</p>')

# ---------- FAQ ----------
rep('Поширені запитання про Silent Disco для конференцій', 'Поширені запитання про іммерсивну аудіовиставу в навушниках')
Q = [
 ('Хто готує аудіодоріжку вистави?', 'Театр: записує голоси, музику й звуки вистави. SILENT підключає доріжку до передавача, видає глядачам навушники й супроводжує виставу.', ''),
 ('Чим аудіовистава відрізняється від звичайної?', 'Глядачі не сидять у залі. Вони стоять чи йдуть поруч із подіями, які розгортаються в місті, і чують у навушниках те, чого не чують перехожі. Так глядач стає свідком і учасником історії.', ''),
 ('Чи можна зіграти виставу-прогулянку?', 'Так. Навушники бездротові, тож глядачі йдуть маршрутом слідом за подіями. Маршрут і темп обговоримо заздалегідь, щоб група трималася разом.', ''),
 ('Де можна зіграти виставу?', 'У центрі міста, у магазині чи кав’ярні, в парку, на набережній. Колонки не потрібні, бо звук іде в навушники. Дозвіл на виставу в місті чи в приміщенні отримує організатор.', ''),
 ('Скільки коштує іммерсивна вистава в навушниках?', 'Базовий орієнтир: від 12 000 грн за 40 навушників на 4 години. Фінальна вартість залежить від дати, локації, тривалості та кількості навушників.', 'calc'),
 ('Чи працюєте ви за межами Києва?', 'Так, SILENT працює в Києві та виїжджає по Україні. Вартість і можливість виїзду узгоджуємо з урахуванням локації та дати.', 'date'),
 ('Скільки часу потрібно на налаштування?', 'Близько 30 хвилин на місці. Доріжку підключаємо й звук перевіряємо разом із вашою командою до приходу глядачів.', ''),
 ('Чи можна налаштувати гучність у навушниках?', 'Так. У навушниках є регулятор та обмежувач гучності, а кожен гість налаштовує рівень звуку для себе. Обмежувач допомагає контролювати рівень звуку, але не є гарантією абсолютної безпеки для слуху.', ''),
]
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="m13 6 6 6-6 6"/></svg>'
PLUS = '<div class="faq-icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M5 12h14"/><path d="M12 5v14"/></svg></div>'
def item(i, q, a, cta):
    extra = ''
    if cta == 'calc': extra = '<a href="#price" class="faq-cta" data-cta="immersive_faq_calculator">Порахувати вартість%s</a>' % ARROW
    if cta == 'date': extra = '<a href="#book" class="faq-cta" data-cta="immersive_faq_check_date">Перевірити дату%s</a>' % ARROW
    return ('        <div class="faq-item reveal">\n'
            '          <div class="faq-q" role="button" tabindex="0" aria-expanded="false" aria-controls="bq%d"><h3>%s</h3>%s</div>\n'
            '          <div class="faq-a" id="bq%d" role="region"><p>%s</p>%s</div>\n        </div>' % (i, q, PLUS, i, a, extra))
left = '\n'.join(item(i + 1, *Q[i]) for i in range(4)); right = '\n'.join(item(i + 1, *Q[i]) for i in range(4, 8))
rep_re(r'(<div class="faq-list">\n      <div class="faq-col">\n).*?(\n      </div>\n      <div class="faq-col">\n).*?(\n      </div>\n    </div>\n    <div class="faq-more">)',
       r'\g<1>' + left.replace('\\', '\\\\') + r'\g<2>' + right.replace('\\', '\\\\') + r'\g<3>')

# ---------- Калькулятор, заклик, форма ----------
rep('<h2>Скільки коштує SILENT для конференції</h2>', '<h2>Скільки коштує іммерсивна вистава в навушниках</h2>')
rep('<p>Для стандартного формату скористайтеся калькулятором. Якщо потрібні додаткові аудіопотоки, переклад чи особливі технічні вимоги, вартість узгоджуємо індивідуально.</p>',
    '<p>Для стандартного формату скористайтеся калькулятором: база розрахована на 40 навушників і 4 години. Якщо потрібні додаткові передавачі чи особливі умови, вартість узгоджуємо індивідуально.</p>')
# Заклик над формою: заголовок і ОДНЕ речення (рішення власника 30.11.2026).
rep('<h2>Плануєте конференцію? Обговорімо аудіоформат</h2>', '<h2>Готуєте іммерсивну виставу? Обговорімо звук</h2>')
rep('<p>Розкажіть про програму, локацію й кількість учасників, і ми підкажемо, як організувати звук конференції в навушниках.</p>',
    '<p>Розкажіть про місце чи маршрут і кількість глядачів, і ми підкажемо, скільки потрібно навушників.</p>')
rep('<h2>Обговорити <span class="em">Silent Disco</span> для конференції</h2>', '<h2>Обговорити <span class="em">навушники</span> для вистави</h2>')
rep('<option selected>Конференція</option>', '<option>Конференція</option>\n                <option selected>Іммерсивна вистава</option>')

# ---------- контроль ----------
a = s.index('<!-- HERO:'); b = s.index('<!-- Список роликів')
left_over = re.findall(r'.{0,40}(?:воркшоп|аудіосупровід|Аудіосупровід|Конференції в навушниках|Silent Disco для конференц|приносите|принесіть).{0,40}', s[a:b])
if left_over:
    sys.exit('Лишилися тексти каркаса:\n' + '\n'.join(left_over))
os.makedirs(os.path.dirname(DST), exist_ok=True)
open(DST, 'w', encoding='utf-8').write(s)
print('OK ->', DST, len(s))
