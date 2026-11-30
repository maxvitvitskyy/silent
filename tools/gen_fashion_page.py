"""Одноразовий генератор сторінки /experiences/fashion/ (модні покази, 30.11.2026).

Бере каркас /experiences/conferences/ і підміняє кожен текст і картинку на свої (кожна заміна має збігтися
рівно один раз, інакше скрипт падає). Сценарії від власника: показ у незвичному місці; коментар дизайнера;
окремий канал для команди за лаштунками; вечірка після показу. Шість карток: дах, бутик, галерея, коментар
дизайнера, канал для команди, вечірка. Музику показу дає клієнт (дизайнер, його звукорежисер чи діджей),
SILENT підключає її до передавача; плейлисти SILENT лише для вечірки (рішення власника 30.11.2026). Діджея
запрошує клієнт. НЕ обіцяємо: повної тиші, дозволу майданчика, дальності сигналу, безпеки слуху.
Тексти за скілом humanizer (без тире, без штучних трійок і драматичних уривків).
Фото: inbox/fashion/gen → inbox/fashion/convert.py → images/fashion/.
Запуск: python3 tools/gen_fashion_page.py  (далі python3 tools/build_en.py)
УВАГА: запуск ПЕРЕЗАПИСУЄ сторінку; після ручних правок у ній його не запускати.
"""
import base64, io, os, re, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'experiences', 'conferences', 'index.html')
DST = os.path.join(ROOT, 'experiences', 'fashion', 'index.html')
IMG = '../../images/fashion/'

def lqip(name):
    im = Image.open(os.path.join(ROOT, 'images', 'fashion', name)).convert('RGB')
    im.thumbnail((24, 24))
    b = io.BytesIO(); im.save(b, 'WEBP', quality=40)
    return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()

# Фото: згенеровані в ChatGPT власника за референсом навушників; вихідники inbox/fashion/gen/.
ROOF = 'modnyi-pokaz-na-dakhu.webp'                         # 01 картка 3:2
FRONT = 'pershyi-riad-modnoho-pokazu.webp'                  # 02 «Чому» 2:3
BOUTIQUE = 'modnyi-pokaz-u-butyku.webp'                     # 03 картка 3:2
DESIGNER = 'dyzainer-komentuie-pokaz.webp'                  # 04 картка 3:2
BACKSTAGE = 'komanda-za-lashtunkamy-v-navushnykakh.webp'    # 05 картка 3:2
PARTY = 'vechirka-pislia-pokazu.webp'                       # 06 картка 3:2
GALLERY = 'modnyi-pokaz-u-halerei.webp'                     # 07 картка 3:2
PORTRAIT = 'hostia-v-pershomu-riadu.webp'                   # 08 квадрат («Чому» s-a)
BLOGGER = 'blogerka-fotohrafuie-podium.webp'                # 09 квадрат («Чому» s-b)
G1 = 'podruhy-v-pershomu-riadu.webp'                        # 10–15 колаж 4:5
G2 = 'hist-bilia-stiny-z-napoiem.webp'
G3 = 'elehantna-hostia-dyvytsia-pokaz.webp'
G4 = 'druzi-tantsiuiut-pislia-pokazu.webp'
G5 = 'hostia-z-prohramoiu-pokazu.webp'
G6 = 'hist-aplodue-u-finali.webp'
HANDOUT = 'vydacha-navushnykiv-na-vkhodi.webp'              # 16 2:3 («Що входить» s-main)
MIC = 'veducha-z-mikrofonom-hovoryt-do-hostei.webp'         # 17 квадрат («Що входить» s-a)
TECH = 'tekhnik-pidkliuchaie-muzyku-pokazu.webp'            # 18 4:5 («Що входить» s-b)
FINAL = 'modnyi-pokaz-v-industrialnii-zali.webp'            # 19 16:9 («Як замовити»)

TITLE = 'Модний показ у навушниках: музика без колонок | SILENT'
DESC = 'Модний показ у бездротових навушниках: подіум у незвичному місці, коментар дизайнера, окремий канал для команди й вечірка після показу. Київ і по Україні.'
OG_T = 'Модні покази в бездротових навушниках | SILENT'
OG_D = 'Музика показу звучить у навушниках гостей, тож подіум можна поставити на даху, у бутику чи в галереї. Після показу починається вечірка.'
OG_ALT = 'Модель іде подіумом на даху, гості в першому ряду слухають музику показу в навушниках SILENT'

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
rep('images/conferences/og-conferences.jpg', 'images/fashion/og-fashion.jpg', count=2)
rep('Учасники конференції за столами в бездротових навушниках Silent Disco', OG_ALT, count=2)
rep('"name": "Конференції",', '"name": "Модні покази",')
rep('"name": "Silent Disco для конференцій"', '"name": "Бездротові навушники SILENT для модних показів"')
rep('"serviceType": "Silent disco"', '"serviceType": "Музика показу, коментар дизайнера й вечірка в навушниках"')
rep('"name": "Організатори конференцій, форумів і бізнес-подій"', '"name": "Дизайнери, модні бренди, бутики й організатори показів"')
rep_re(r'"dateModified": "[0-9-]+"', '"dateModified": "2026-11-30"')
s = s.replace('https://silent.org.ua/experiences/conferences/', 'https://silent.org.ua/experiences/fashion/')
s = s.replace('https://silent.org.ua/en/experiences/conferences/', 'https://silent.org.ua/en/experiences/fashion/')
rep('<a href="/en/experiences/conferences/" hreflang="en" lang="en">EN</a>', '<a href="/en/experiences/fashion/" hreflang="en" lang="en">EN</a>')

# ---------- HERO ----------
rep('<span class="crumb-now">Конференції</span>', '<span class="crumb-now">Модні покази</span>')
rep('<h1 class="exp-title exp-title--long"><span class="t-lead">Бездротові навушники</span> <span class="t-sub">для конференцій та бізнес-заходів</span></h1>',
    '<h1 class="exp-title exp-title--long"><span class="t-lead">Модні<br>покази<br>в навушниках</span> <span class="t-sub">музика показу лише для гостей</span></h1>')
rep_re(r'<p class="exp-lead">Доповіді, воркшопи.*?</p>',
    '<p class="exp-lead">Музика показу звучить у навушниках гостей, тому подіум можна поставити на даху, у бутику чи в галереї, де колонки недоречні. Дизайнер може розповідати про образи в мікрофон, а команда за лаштунками отримує окремий канал. SILENT привозить навушники, налаштовує канали й супроводжує показ.</p>')
rep('data-cta="conferences_hero_order">Обговорити конференцію</a>', 'data-cta="fashion_hero_order">Обговорити показ</a>')
rep('<span class="f-txt"><b>3 аудіоканали</b> <span>Стандартний формат.</span></span>',
    '<span class="f-txt"><b>Окремий канал</b> <span>для команди показу.</span></span>')

gal1 = [(G1, '50% 40%'), (G2, '50% 40%'), (G3, '50% 40%')]
gal2 = [(G4, '50% 40%'), (G5, '50% 40%'), (G6, '50% 40%')]
def col(items):
    return '\n'.join('        <img style="object-position:%s" width="640" height="640" src="%s%s" alt="">' % (pos, IMG, n) for n, pos in items * 2)
rep_re(r'(<div class="gallery-col gallery-col-1">\n).*?(\n      </div>\n      <div class="gallery-col gallery-col-2">\n).*?(\n      </div>\n    </div>\n  </div>\n</section>)',
       r'\g<1>' + col(gal1).replace('\\', '\\\\') + r'\g<2>' + col(gal2).replace('\\', '\\\\') + r'\g<3>')

# ---------- Чому навушники ----------
rep('<!-- ТИХИЙ ЗВУК НА КОНФЕРЕНЦІЇ: знімки ліворуч, текст праворуч -->\n<section class="exp-section exp-story" id="conferences">',
    '<!-- ЧОМУ НАВУШНИКИ НА МОДНОМУ ПОКАЗІ: знімки ліворуч, текст праворуч -->\n<section class="exp-section exp-story" id="fashion">')
rep('src="../../images/conferences/konferentsiya-velyka-zala-zi-stsenoyu.webp" alt="Велика конференц-зала зі сценою, учасники слухають доповідь у навушниках Silent Disco"',
    'src="%s%s" alt="Гості в першому ряду модного показу дивляться на подіум і слухають музику в навушниках SILENT"' % (IMG, FRONT))
rep('class="s-a" src="../../images/conferences/konferentsiya-uchasnyky-za-stolamy-v-navushnykakh.webp" alt="Учасники конференції за столами слухають доповідь у навушниках Silent Disco"',
    'class="s-a" src="%s%s" alt="Гостя з келихом у першому ряду усміхається, слухаючи музику показу в навушниках SILENT"' % (IMG, PORTRAIT))
rep('class="s-b" src="../../images/conferences/konferentsiya-pereklad-v-navushnykakh.webp" alt="Учасниця конференції з бейджем налаштовує бездротові навушники Silent Disco"',
    'class="s-b" src="%s%s" alt="Блогерка в навушниках SILENT фотографує подіум на телефон"' % (IMG, BLOGGER))
rep_re(r'<h2 class="exp-h2">Коли звичайного звуку недостатньо</h2>.*?<p class="story-sub story-close">.*?</p>',
    '<h2 class="exp-h2">Коли подіум хочеться поставити там, де колонки недоречні</h2>\n'
    '      <p>Покази часто роблять там, де гучна музика заважає: на даху житлового будинку, у бутику на першому поверсі, у галереї поруч із тихими залами. Колонки в таких місцях або не дозволяють, або вони глушать розмови гостей.</p>\n'
    '      <p>У навушниках SILENT музику показу чують лише гості. Кожен сам обирає гучність, а щоб перекинутися словом із сусідом, досить зняти навушники.</p>\n'
    '      <p>На одному каналі йде музика показу, на іншому дизайнер розповідає про колекцію, а ще один можна віддати команді за лаштунками. Після фіналу ті самі навушники стають танцполом.</p>\n'
    '      <p class="story-sub story-close">Подіум можна поставити будь-де, а музику почують лише гості.</p>')

# ---------- Сценарії ----------
rep('<h2 class="exp-h2">Як використовувати SILENT на конференції</h2>', '<h2 class="exp-h2">Як провести модний показ у навушниках</h2>')
cards = [
    # Чотири картки (рішення власника 30.11.2026): дах, бутик і галерею об'єднано в одну «будь-яке місце».
    (ROOF, '50% 40%', 'Модель іде подіумом на даху, гості в першому ряду слухають музику показу в навушниках SILENT', 'Показ у будь-якому місці',
     'Дах, бутик, галерея чи подвір’я: колонки не потрібні, тож подіум можна поставити там, де звичайний звук недоречний. Музику показу чують лише гості.'),
    (DESIGNER, '50% 40%', 'Дизайнерка з мікрофоном-гарнітурою розповідає про образ, гості слухають у навушниках SILENT', 'Коментар дизайнера',
     'Дизайнер говорить у мікрофон і розповідає про кожен образ, поки модель стоїть на подіумі. Гості чують його в навушниках.'),
    (BACKSTAGE, '50% 40%', 'Продюсер показу й костюмери за лаштунками в навушниках SILENT готують модель до виходу', 'Канал для команди',
     'Продюсер показу говорить у мікрофон на окремому каналі, і команда за лаштунками чує його підказки в навушниках.'),
    (PARTY, '50% 40%', 'Гості танцюють на вечірці після показу у світних навушниках SILENT двох кольорів', 'Вечірка після показу',
     'Після фіналу гості танцюють: на одному каналі діджей, на інших плейлисти SILENT.'),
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
rep('<h2 class="exp-h2">Що дає формат конференції в навушниках</h2>', '<h2 class="exp-h2">Як працюють навушники на показі</h2>')
rep_re(r'(<h2 class="exp-h2">Як працюють навушники на показі</h2>\n      <ol class="gear-steps">\n).*?(\n      </ol>)',
    r'\g<1>'
    '        <li><b>Музика від вас</b> <span>Трек показу дає дизайнер, його звукорежисер чи діджей, а SILENT підключає його до передавача. Музика йде прямо в бездротові навушники гостей.</span></li>\n'
    '        <li><b>Голос дизайнера</b> <span>SILENT дає портативний передавач із мікрофоном. Дизайнер чи ведучий говорить, і гості чують його в навушниках.</span></li>\n'
    '        <li><b>Окремий канал для команди</b> <span>Один із трьох каналів можна віддати команді за лаштунками, щоб підказки продюсера не чули гості.</span></li>\n'
    '        <li><b>Гучність у кожного своя</b> <span>У навушниках є регулятор гучності. Щоб поговорити, навушники можна зняти.</span></li>'
    r'\g<2>')

# ---------- Що входить ----------
rep('<h2 class="exp-h2">Організацію аудіоформату беремо на себе</h2>', '<h2 class="exp-h2">Звук показу беремо на себе</h2>')
rep('<p><a href="/">SILENT</a> — це не просто навушники. Ми організовуємо технічну частину аудіоформату, щоб вам не довелося самостійно розбиратися з обладнанням.</p>',
    '<p>Ви готуєте колекцію й запрошуєте гостей, а <a href="/">SILENT</a> відповідає за те, щоб кожен почув музику показу: навушники, канали й супровід.</p>')
rep_re(r'(<ul class="gear-steps gear-steps--plain">\n).*?(\n      </ul>)',
    r'\g<1>'
    '        <li><span>бездротові навушники для гостей із регулятором гучності;</span></li>\n'
    '        <li><span>підключення музики показу до передавача;</span></li>\n'
    '        <li><span>портативний передавач із мікрофоном для дизайнера чи ведучого;</span></li>\n'
    '        <li><span>окремий канал для команди за лаштунками;</span></li>\n'
    '        <li><span>видача навушників на вході й збір після показу;</span></li>\n'
    '        <li><span>технічний супровід протягом заходу.</span></li>'
    r'\g<2>')
rep('class="s-main" src="../../images/conferences/konferentsiya-hala-vecheria-stoly.webp" alt="Накриті столи в залі, на столах бездротові навушники Silent Disco"',
    'class="s-main" src="%s%s" alt="На вході до місця показу гості отримують бездротові навушники SILENT"' % (IMG, HANDOUT))
rep('class="s-a" src="../../images/conferences/konferentsiya-audytoriya-v-synikh-navushnykakh.webp" alt="Повна зала учасників конференції слухає виступ у світних синіх навушниках Silent Disco"',
    'class="s-a" src="%s%s" alt="Ведуча з мікрофоном-гарнітурою говорить до гостей показу, на поясі портативний передавач"' % (IMG, MIC))
rep('class="s-b" src="../../images/conferences/konferentsiya-velyka-zala-z-navushnykamy-na-stiltsyakh.webp" alt="Велика конференц-зала: на кожному стільці висять сині навушники Silent Disco, на сцені три екрани"',
    'class="s-b" src="%s%s" alt="Технік SILENT підключає музику з ноутбука діджея до передавача"' % (IMG, TECH))

# ---------- Як замовити ----------
rep('<h2 class="exp-h2">Від планування до готового аудіорішення</h2>', '<h2 class="exp-h2">Від дати до першого виходу</h2>')
rep('<p class="process-lead reveal">Починаємо з вашої програми, простору та кількості учасників. На цій основі визначаємо, яка конфігурація SILENT підійде для події.</p>',
    '<p class="process-lead reveal">Починаємо з місця показу, програми й кількості гостей. На цій основі підбираємо комплект і канали.</p>')
rep('src="../../images/conferences/konferentsiya-afterparty-v-atriumi.webp" alt="Вечірня подія в атріумі: гості слухають музику в навушниках Silent Disco"',
    'src="%s%s" alt="Модний показ в індустріальній залі: гості обабіч подіуму слухають музику в навушниках SILENT"' % (IMG, FINAL))
rep('<p>Дізнаємося дату, локацію, кількість гостей, формат конференції та потреби в аудіосупроводі.</p>',
    '<p>Дізнаємося дату, місце, програму (показ, коментар дизайнера, вечірка) і орієнтовну кількість гостей.</p>')
rep('<h3>Узгоджуємо конфігурацію</h3>\n        <p>Визначаємо кількість навушників, джерела звуку, канали та технічні умови.</p>',
    '<h3>Узгоджуємо комплект</h3>\n        <p>Визначаємо кількість навушників, канали для гостей і команди, мікрофон для дизайнера й те, як ви передасте нам музику.</p>')
rep('<p>Погоджуємо логістику, час монтажу та організацію видачі навушників.</p>',
    '<p>Погоджуємо логістику, час налаштування й порядок видачі навушників гостям.</p>')
rep('<h3>Супроводжуємо подію</h3>\n        <p>Встановлюємо систему, перевіряємо її роботу, забезпечуємо технічний супровід і збираємо обладнання після завершення відповідно до узгодженого пакета.</p>',
    '<h3>Супроводжуємо показ</h3>\n        <p>Підключаємо звук, перевіряємо його разом із вашою командою, видаємо навушники й збираємо комплект після показу відповідно до узгодженого пакета.</p>')
rep('data-cta="conferences_process_order">Обговорити конференцію</a>', 'data-cta="fashion_process_order">Обговорити показ</a>')

# ---------- Стрічка форматів ----------
rep('id="more" data-default-cat="business"', 'id="more" data-default-cat="culture"')
rep('<!-- UC-STRIP:START exclude="Конференції" -->', '<!-- UC-STRIP:START exclude="Модні покази" -->')
rep_re(r'<p class="section-lead reveal">SILENT працює не лише для конференцій\..*?</p>',
    '<p class="section-lead reveal">Модний показ лише один із форматів. У розділі «<a href="/experiences/">Тихі враження</a>» є й інші: <a href="/experiences/release/">презентація релізу</a>, <a href="/experiences/brand-activation/">бренд-активації</a>, <a href="/experiences/museums/">музеї та галереї</a> і <a href="/experiences/dj-set/">діджей-сет наживо</a>. Поради шукайте в <a href="/blog/">блозі</a>: <a href="/blog/dj-set-u-navushnykakh/">діджей-сет у навушниках</a> і <a href="/blog/afterparty-festyvalyu/">афтерпаті фестивалю</a>.</p>')

# ---------- FAQ ----------
rep('Поширені запитання про Silent Disco для конференцій', 'Поширені запитання про модний показ у навушниках')
Q = [
 ('Хто дає музику для показу?', 'Трек показу дає дизайнер, його звукорежисер чи діджей. SILENT підключає звук до передавача, видає гостям навушники й супроводжує показ.', ''),
 ('Чи може дизайнер коментувати показ?', 'Так. SILENT дає портативний передавач із мікрофоном, і гості чують голос дизайнера в навушниках. Попередьте команду заздалегідь, ми налаштуємо.', ''),
 ('Чи можна дати окремий канал команді за лаштунками?', 'Так. Каналів три, і один із них можна віддати команді: продюсер говорить у мікрофон, а команда чує його в навушниках. Як розподілити канали, домовимося перед показом.', ''),
 ('Де можна провести показ?', 'На даху, у бутику, галереї, лофті, на подвір’ї чи в залі. Колонки не потрібні, бо музика звучить у навушниках. Чи можна проводити подію в приміщенні, вирішує його власник.', ''),
 ('Скільки коштує модний показ у навушниках?', 'Базовий орієнтир: від 12 000 грн за 40 навушників на 4 години. Фінальна вартість залежить від дати, локації, тривалості та кількості навушників.', 'calc'),
 ('Чи працюєте ви за межами Києва?', 'Так, SILENT працює в Києві та виїжджає по Україні. Вартість і можливість виїзду узгоджуємо з урахуванням локації та дати.', 'date'),
 ('Чи можна після показу влаштувати вечірку?', 'Так. Ті самі навушники стають танцполом: на одному каналі діджей, на інших плейлисти SILENT. Діджея запрошуєте ви.', ''),
 ('Чи можна налаштувати гучність у навушниках?', 'Так. У навушниках є регулятор та обмежувач гучності, а кожен гість налаштовує рівень звуку для себе. Обмежувач допомагає контролювати рівень звуку, але не є гарантією абсолютної безпеки для слуху.', ''),
]
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="m13 6 6 6-6 6"/></svg>'
PLUS = '<div class="faq-icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M5 12h14"/><path d="M12 5v14"/></svg></div>'
def item(i, q, a, cta):
    extra = ''
    if cta == 'calc': extra = '<a href="#price" class="faq-cta" data-cta="fashion_faq_calculator">Порахувати вартість%s</a>' % ARROW
    if cta == 'date': extra = '<a href="#book" class="faq-cta" data-cta="fashion_faq_check_date">Перевірити дату%s</a>' % ARROW
    return ('        <div class="faq-item reveal">\n'
            '          <div class="faq-q" role="button" tabindex="0" aria-expanded="false" aria-controls="bq%d"><h3>%s</h3>%s</div>\n'
            '          <div class="faq-a" id="bq%d" role="region"><p>%s</p>%s</div>\n        </div>' % (i, q, PLUS, i, a, extra))
left = '\n'.join(item(i + 1, *Q[i]) for i in range(4)); right = '\n'.join(item(i + 1, *Q[i]) for i in range(4, 8))
rep_re(r'(<div class="faq-list">\n      <div class="faq-col">\n).*?(\n      </div>\n      <div class="faq-col">\n).*?(\n      </div>\n    </div>\n    <div class="faq-more">)',
       r'\g<1>' + left.replace('\\', '\\\\') + r'\g<2>' + right.replace('\\', '\\\\') + r'\g<3>')

# ---------- Калькулятор, заклик, форма ----------
rep('<h2>Скільки коштує SILENT для конференції</h2>', '<h2>Скільки коштує модний показ у навушниках</h2>')
rep('<p>Для стандартного формату скористайтеся калькулятором. Якщо потрібні додаткові аудіопотоки, переклад чи особливі технічні вимоги, вартість узгоджуємо індивідуально.</p>',
    '<p>Для стандартного формату скористайтеся калькулятором: база розрахована на 40 навушників і 4 години. Якщо потрібні додаткові передавачі чи особливі умови, вартість узгоджуємо індивідуально.</p>')
# Заклик над формою: заголовок і ОДНЕ речення (рішення власника 30.11.2026).
rep('<h2>Плануєте конференцію? Обговорімо аудіоформат</h2>', '<h2>Плануєте модний показ? Обговорімо звук</h2>')
rep('<p>Розкажіть про програму, локацію й кількість учасників, і ми підкажемо, як організувати звук конференції в навушниках.</p>',
    '<p>Розкажіть про місце показу й кількість гостей, і ми підкажемо, як розподілити канали між гостями й командою.</p>')
rep('<h2>Обговорити <span class="em">Silent Disco</span> для конференції</h2>', '<h2>Обговорити <span class="em">навушники</span> для модного показу</h2>')
rep('<option selected>Конференція</option>', '<option>Конференція</option>\n                <option selected>Модний показ</option>')

# ---------- контроль ----------
a = s.index('<!-- HERO:'); b = s.index('<!-- Список роликів')
left_over = re.findall(r'.{0,40}(?:воркшоп|аудіосупровід|Аудіосупровід|Конференції в навушниках|Silent Disco для конференц|приносите|принесіть).{0,40}', s[a:b])
if left_over:
    sys.exit('Лишилися тексти каркаса:\n' + '\n'.join(left_over))
os.makedirs(os.path.dirname(DST), exist_ok=True)
open(DST, 'w', encoding='utf-8').write(s)
print('OK ->', DST, len(s))
