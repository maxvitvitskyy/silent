"""Одноразовий генератор сторінки /experiences/drive-in/ (драйв-ін формат, 30.11.2026).

Бере каркас /experiences/conferences/ і підміняє кожен текст і картинку на свої (кожна заміна має збігтися
рівно один раз, інакше скрипт падає). Формат (власник): драйв-ін з автомобілями, сценарії автокіно й автовечірка
біля машин; чотири картки: автокіно, музика до сеансу, автовечірка біля машин, кіно, а потім вечірка. Екран,
проєктор, відеосигнал і право на показ фільму забезпечує організатор (як на сторінці «Кіно просто неба»); SILENT
підключає звук до передавача й видає навушники. Не обіцяємо: тиші для сусідів, дозволу на подію, дальності.
Тексти за скілом humanizer.
Фото: inbox/drive-in/gen → inbox/drive-in/convert.py → images/drive-in/.
Запуск: python3 tools/gen_drive_in_page.py  (далі python3 tools/build_en.py)
УВАГА: запуск ПЕРЕЗАПИСУЄ сторінку; після ручних правок у ній його не запускати.
"""
import base64, io, os, re, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'experiences', 'conferences', 'index.html')
DST = os.path.join(ROOT, 'experiences', 'drive-in', 'index.html')
IMG = '../../images/drive-in/'

def lqip(name):
    im = Image.open(os.path.join(ROOT, 'images', 'drive-in', name)).convert('RGB')
    im.thumbnail((24, 24))
    b = io.BytesIO(); im.save(b, 'WEBP', quality=40)
    return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()

# Фото: згенеровані в ChatGPT власника за референсом навушників; вихідники inbox/drive-in/gen/.
GROUPS = 'avtokino-v-navushnykakh.webp'                     # 01 картка 3:2
DANCERS = 'para-u-bahazhnyku-dyvytsia-kino.webp'            # 02 «Чому» 2:3
PARTS = 'muzyka-pered-seansom.webp'                         # 03 картка 3:2
LISTEN = 'avtovechirka-bilia-mashyn.webp'                   # 04 картка 3:2
TEACHER = 'vechirka-pislia-filmu.webp'                      # 05 картка 3:2
PORTRAIT = 'hliadachka-u-vikni-avto.webp'                   # 08 квадрат («Чому» s-a)
STUDENT = 'hliadach-na-rozkladnomu-stiltsi.webp'            # 09 квадрат («Чому» s-b)
G1 = 'druzi-z-popkornom-u-bahazhnyku.webp'                  # 10–15 колаж 4:5
G2 = 'mama-z-dytynoiu-na-pledi.webp'
G3 = 'divchyna-tantsiuie-bilia-avto.webp'
G4 = 'para-na-rozkladnykh-stiltsiakh.webp'
G5 = 'druzi-na-kapoti.webp'
G6 = 'hliadach-nalashtovuie-huchnist.webp'
HANDOUT = 'vydacha-navushnykiv-u-vikno-avto.webp'           # 16 2:3 («Що входить» s-main)
MIC = 'veducha-vitaie-hostei.webp'                          # 17 квадрат («Що входить» s-a)
TECH = 'tekhnik-bilia-proiektora.webp'                      # 18 4:5 («Що входить» s-b)
FINAL = 'avtokino-vnochi-zahalnyi-plan.webp'                # 19 16:9 («Як замовити»)

TITLE = 'Автокіно в навушниках: драйв-ін без колонок | SILENT'
DESC = 'Драйв-ін у бездротових навушниках: автокіно, де звук фільму чують лише глядачі, і вечірка біля машин на трьох музичних каналах. Київ і по Україні.'
OG_T = 'Драйв-ін і автокіно в бездротових навушниках | SILENT'
OG_D = 'Звук фільму звучить у навушниках глядачів, а після сеансу парковка стає танцполом.'
OG_ALT = 'Глядачі в навушниках SILENT дивляться кіно на великому екрані з відкритих багажників машин'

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
rep('images/conferences/og-conferences.jpg', 'images/drive-in/og-drive-in.jpg', count=2)
rep('Учасники конференції за столами в бездротових навушниках Silent Disco', OG_ALT, count=2)
rep('"name": "Конференції",', '"name": "Драйв-ін формат",')
rep('"name": "Silent Disco для конференцій"', '"name": "Бездротові навушники SILENT для автокіно й драйв-іну"')
rep('"serviceType": "Silent disco"', '"serviceType": "Звук фільму й музика в навушниках на драйв-іні"')
rep('"name": "Організатори конференцій, форумів і бізнес-подій"', '"name": "Організатори автокіно, кінопоказів і подій на майданчиках"')
rep_re(r'"dateModified": "[0-9-]+"', '"dateModified": "2026-11-30"')
s = s.replace('https://silent.org.ua/experiences/conferences/', 'https://silent.org.ua/experiences/drive-in/')
s = s.replace('https://silent.org.ua/en/experiences/conferences/', 'https://silent.org.ua/en/experiences/drive-in/')
rep('<a href="/en/experiences/conferences/" hreflang="en" lang="en">EN</a>', '<a href="/en/experiences/drive-in/" hreflang="en" lang="en">EN</a>')

# ---------- HERO ----------
rep('<span class="crumb-now">Конференції</span>', '<span class="crumb-now">Драйв-ін формат</span>')
rep('<h1 class="exp-title exp-title--long"><span class="t-lead">Бездротові навушники</span> <span class="t-sub">для конференцій та бізнес-заходів</span></h1>',
    '<h1 class="exp-title exp-title--long"><span class="t-lead">Автокіно<br>і драйв-ін<br>у навушниках</span> <span class="t-sub">звук фільму без колонок і магнітол</span></h1>')
rep_re(r'<p class="exp-lead">Доповіді, воркшопи.*?</p>',
    '<p class="exp-lead">На драйв-іні звук фільму звучить у бездротових навушниках глядачів, тож не треба налаштовувати автомагнітоли чи ставити колонки біля екрана. Сидіти можна в машині, у відкритому багажнику чи на розкладному стільці поруч. Після сеансу ті самі навушники перетворюють парковку на танцпол. SILENT привозить навушники, підключає звук і супроводжує вечір.</p>')
rep('data-cta="conferences_hero_order">Обговорити конференцію</a>', 'data-cta="drivein_hero_order">Обговорити драйв-ін</a>')
rep('<span class="f-txt"><b>3 аудіоканали</b> <span>Стандартний формат.</span></span>',
    '<span class="f-txt"><b>Звук фільму</b> <span>у навушниках кожного.</span></span>')

gal1 = [(G1, '50% 40%'), (G2, '50% 40%'), (G3, '50% 40%')]
gal2 = [(G4, '50% 40%'), (G5, '50% 40%'), (G6, '50% 40%')]
def col(items):
    return '\n'.join('        <img style="object-position:%s" width="640" height="640" src="%s%s" alt="">' % (pos, IMG, n) for n, pos in items * 2)
rep_re(r'(<div class="gallery-col gallery-col-1">\n).*?(\n      </div>\n      <div class="gallery-col gallery-col-2">\n).*?(\n      </div>\n    </div>\n  </div>\n</section>)',
       r'\g<1>' + col(gal1).replace('\\', '\\\\') + r'\g<2>' + col(gal2).replace('\\', '\\\\') + r'\g<3>')

# ---------- Чому навушники ----------
rep('<!-- ТИХИЙ ЗВУК НА КОНФЕРЕНЦІЇ: знімки ліворуч, текст праворуч -->\n<section class="exp-section exp-story" id="conferences">',
    '<!-- ЧОМУ НАВУШНИКИ НА ДРАЙВ-ІНІ: знімки ліворуч, текст праворуч -->\n<section class="exp-section exp-story" id="drive-in">')
rep('src="../../images/conferences/konferentsiya-velyka-zala-zi-stsenoyu.webp" alt="Велика конференц-зала зі сценою, учасники слухають доповідь у навушниках Silent Disco"',
    'src="%s%s" alt="Пара в навушниках SILENT дивиться кіно з відкритого багажника позашляховика"' % (IMG, DANCERS))
rep('class="s-a" src="../../images/conferences/konferentsiya-uchasnyky-za-stolamy-v-navushnykakh.webp" alt="Учасники конференції за столами слухають доповідь у навушниках Silent Disco"',
    'class="s-a" src="%s%s" alt="Глядачка в навушниках SILENT дивиться фільм із вікна машини"' % (IMG, PORTRAIT))
rep('class="s-b" src="../../images/conferences/konferentsiya-pereklad-v-navushnykakh.webp" alt="Учасниця конференції з бейджем налаштовує бездротові навушники Silent Disco"',
    'class="s-b" src="%s%s" alt="Глядач у навушниках SILENT на розкладному стільці біля машини дивиться на екран"' % (IMG, STUDENT))
rep_re(r'<h2 class="exp-h2">Коли звичайного звуку недостатньо</h2>.*?<p class="story-sub story-close">.*?</p>',
    '<h2 class="exp-h2">Коли кіно дивляться з машини</h2>\n'
    '      <p>Класичне автокіно передає звук через автомагнітоли: треба налаштувати частоту й весь вечір тримати машину ввімкненою. А колонки біля екрана гучні для перших рядів і тихі для останніх.</p>\n'
    '      <p>У навушниках SILENT кожен глядач чує фільм однаково, де б не стояла машина. Сидіти можна в салоні, у відкритому багажнику чи на стільці поруч, а гучність кожен ставить під себе.</p>\n'
    '      <p>Коли фільм завершиться, ті самі навушники стануть танцполом: на одному каналі діджей, на інших плейлисти SILENT.</p>\n'
    '      <p class="story-sub story-close">Кожна машина чує фільм однаково, а після сеансу парковка стає танцполом.</p>')

# ---------- Сценарії: чотири картки ----------
rep('<h2 class="exp-h2">Як використовувати SILENT на конференції</h2>', '<h2 class="exp-h2">Як провести драйв-ін у навушниках</h2>')
cards = [
    (PARTS, '50% 40%', 'Гості драйв-іну спілкуються біля машин до початку сеансу, на всіх навушники SILENT', 'Музика й оголошення до сеансу',
     'Поки гості з’їжджаються й темніє, у навушниках грають плейлисти SILENT, а між треками можуть звучати оголошення, подяки партнерам чи рекламні ролики.'),
    (GROUPS, '50% 40%', 'Глядачі в навушниках SILENT дивляться кіно на великому екрані з відкритих багажників машин', 'Автокіно',
     'Великий екран, ряди машин і звук фільму в навушниках: дивитися можна з салону, багажника чи розкладного стільця.'),
    (LISTEN, '50% 40%', 'Гості танцюють між рядами машин у навушниках SILENT червоного й зеленого кольору', 'Вечірка після кіно біля машин',
     'Після фінальних титрів ті самі навушники перемикаються на музику: гості танцюють між рядами машин, на одному каналі діджей, на інших плейлисти SILENT.'),
]
arts = []
for img, pos, alt, h3, p in cards:
    arts.append('      <article class="uc-card scen-card reveal">\n        <div class="uc-media">\n'
                '          <img src="%s%s" style="--lqip:url(%s);object-position:%s" width="640" height="640" alt="%s" loading="lazy" decoding="async">\n'
                '        </div>\n        <div class="uc-body">\n          <h3>%s</h3>\n          <p>%s</p>\n        </div>\n      </article>'
                % (IMG, img, lqip(img), pos, alt, h3, p))
rep_re(r'<div class="scen-cards scen-cards--six">\n.*?(\n    </div>\n  </div>\n</section>\n\n<!-- ЯК ЦЕ ПРАЦЮЄ)',
       '<div class="scen-cards scen-cards--three">\n' + '\n'.join(arts).replace('\\', '\\\\') + r'\g<1>')

# ---------- Як це працює ----------
rep('<h2 class="exp-h2">Що дає формат конференції в навушниках</h2>', '<h2 class="exp-h2">Як працюють навушники на драйв-іні</h2>')
rep_re(r'(<h2 class="exp-h2">Як працюють навушники на драйв-іні</h2>\n      <ol class="gear-steps">\n).*?(\n      </ol>)',
    r'\g<1>'
    '        <li><b>Звук фільму</b> <span>Відеосигнал і звук дає організатор показу, а SILENT підключає звук до передавача.</span></li>\n'
    '        <li><b>Однаково для всіх машин</b> <span>Звук іде в бездротові навушники, тож перші й останні ряди чують фільм однаково.</span></li>\n'
    '        <li><b>Три канали для вечірки</b> <span>Після фільму на одному каналі діджей, на інших плейлисти. Гість перемикає канал одним дотиком.</span></li>\n'
    '        <li><b>Гучність у кожного своя</b> <span>У навушниках є регулятор гучності, тож кожен налаштовує звук під себе.</span></li>'
    r'\g<2>')

# ---------- Що входить ----------
rep('<h2 class="exp-h2">Організацію аудіоформату беремо на себе</h2>', '<h2 class="exp-h2">Звук драйв-іну беремо на себе</h2>')
rep('<p><a href="/">SILENT</a> — це не просто навушники. Ми організовуємо технічну частину аудіоформату, щоб вам не довелося самостійно розбиратися з обладнанням.</p>',
    '<p>Ви організовуєте майданчик, екран і показ, а <a href="/">SILENT</a> відповідає за звук: навушники, канали й супровід.</p>')
rep_re(r'(<ul class="gear-steps gear-steps--plain">\n).*?(\n      </ul>)',
    r'\g<1>'
    '        <li><span>бездротові навушники для глядачів із регулятором гучності;</span></li>\n'
    '        <li><span>підключення звуку фільму до передавача;</span></li>\n'
    '        <li><span>до трьох каналів для музики до й після сеансу;</span></li>\n'
    '        <li><span>видача навушників на в’їзді й збір після показу;</span></li>\n'
    '        <li><span>технічний супровід протягом вечора.</span></li>'
    r'\g<2>')
rep('class="s-main" src="../../images/conferences/konferentsiya-hala-vecheria-stoly.webp" alt="Накриті столи в залі, на столах бездротові навушники Silent Disco"',
    'class="s-main" src="%s%s" alt="На в’їзді на драйв-ін водію через вікно видають бездротові навушники SILENT"' % (IMG, HANDOUT))
rep('class="s-a" src="../../images/conferences/konferentsiya-audytoriya-v-synikh-navushnykakh.webp" alt="Повна зала учасників конференції слухає виступ у світних синіх навушниках Silent Disco"',
    'class="s-a" src="%s%s" alt="Ведуча з мікрофоном-гарнітурою вітає гостей драйв-іну перед фільмом"' % (IMG, MIC))
rep('class="s-b" src="../../images/conferences/konferentsiya-velyka-zala-z-navushnykamy-na-stiltsyakh.webp" alt="Велика конференц-зала: на кожному стільці висять сині навушники Silent Disco, на сцені три екрани"',
    'class="s-b" src="%s%s" alt="Технік SILENT підключає звук фільму до передавача біля проєктора"' % (IMG, TECH))

# ---------- Як замовити ----------
rep('<h2 class="exp-h2">Від планування до готового аудіорішення</h2>', '<h2 class="exp-h2">Від дати до першого кадру</h2>')
rep('<p class="process-lead reveal">Починаємо з вашої програми, простору та кількості учасників. На цій основі визначаємо, яка конфігурація SILENT підійде для події.</p>',
    '<p class="process-lead reveal">Починаємо з майданчика, кількості машин і програми вечора. На цій основі підбираємо комплект і канали.</p>')
rep('src="../../images/conferences/konferentsiya-afterparty-v-atriumi.webp" alt="Вечірня подія в атріумі: гості слухають музику в навушниках Silent Disco"',
    'src="%s%s" alt="Драйв-ін уночі: ряди машин перед великим екраном, глядачі в навушниках SILENT"' % (IMG, FINAL))
rep('<p>Дізнаємося дату, локацію, кількість гостей, формат конференції та потреби в аудіосупроводі.</p>',
    '<p>Дізнаємося дату, майданчик, програму (кіно, музика, вечірка) і орієнтовну кількість машин і гостей.</p>')
rep('<h3>Узгоджуємо конфігурацію</h3>\n        <p>Визначаємо кількість навушників, джерела звуку, канали та технічні умови.</p>',
    '<h3>Узгоджуємо комплект</h3>\n        <p>Визначаємо кількість навушників, канали й те, як ви передасте нам звук фільму.</p>')
rep('<p>Погоджуємо логістику, час монтажу та організацію видачі навушників.</p>',
    '<p>Погоджуємо логістику, час налаштування й видачу навушників на в’їзді.</p>')
rep('<h3>Супроводжуємо подію</h3>\n        <p>Встановлюємо систему, перевіряємо її роботу, забезпечуємо технічний супровід і збираємо обладнання після завершення відповідно до узгодженого пакета.</p>',
    '<h3>Супроводжуємо вечір</h3>\n        <p>Підключаємо звук, перевіряємо його разом із вашою командою, видаємо навушники й збираємо комплект після показу відповідно до узгодженого пакета.</p>')
rep('data-cta="conferences_process_order">Обговорити конференцію</a>', 'data-cta="drivein_process_order">Обговорити драйв-ін</a>')

# ---------- Стрічка форматів ----------
rep('id="more" data-default-cat="business"', 'id="more" data-default-cat="culture"')
rep('<!-- UC-STRIP:START exclude="Конференції" -->', '<!-- UC-STRIP:START exclude="Драйв-ін формат" -->')
rep_re(r'<p class="section-lead reveal">SILENT працює не лише для конференцій\..*?</p>',
    '<p class="section-lead reveal">Драйв-ін лише один із форматів. У розділі «<a href="/experiences/">Тихі враження</a>» є й інші: <a href="/experiences/outdoor-cinema/">кіно просто неба</a>, <a href="/experiences/festivals/">фестивалі</a>, <a href="/experiences/public-spaces/">громадські простори</a> і <a href="/experiences/dj-set/">діджей-сет наживо</a>. Поради шукайте в <a href="/blog/">блозі</a>: <a href="/blog/yak-orhanizuvaty-kinopokaz-prosto-neba/">як організувати кінопоказ просто неба</a> і <a href="/blog/kino-prosto-neba-u-dvori-terasi/">кіно просто неба у дворі чи на терасі</a>.</p>')

# ---------- FAQ ----------
rep('Поширені запитання про Silent Disco для конференцій', 'Поширені запитання про драйв-ін і автокіно в навушниках')
Q = [
 ('Навіщо навушники, якщо є автомагнітола?', 'Магнітолу треба налаштувати на частоту й весь вечір тримати машину ввімкненою. У навушниках звук однаковий для всіх, а дивитися можна й поза салоном: у багажнику чи на стільці поруч.', ''),
 ('Хто забезпечує екран і фільм?', 'Організатор: екран, проєктор, відеосигнал і право на публічний показ фільму. SILENT відповідає за навушники, підключення звуку й технічний супровід.', ''),
 ('Чи можна після фільму влаштувати вечірку?', 'Так. Каналів три: на одному діджей, на інших плейлисти SILENT. Діджея запрошуєте ви, а гості самі перемикають канали одним дотиком.', ''),
 ('Де можна провести драйв-ін?', 'На парковці, полі, майданчику біля ТРЦ чи на території бази відпочинку. Дозвіл на подію дає власник території чи місцева влада, його отримує організатор.', ''),
 ('Скільки коштує драйв-ін у навушниках?', 'Базовий орієнтир: від 12 000 грн за 40 навушників на 4 години. Фінальна вартість залежить від дати, локації, тривалості та кількості навушників.', 'calc'),
 ('Чи працюєте ви за межами Києва?', 'Так, SILENT працює в Києві та виїжджає по Україні. Вартість і можливість виїзду узгоджуємо з урахуванням локації та дати.', 'date'),
 ('Скільки часу потрібно на налаштування?', 'Близько 30 хвилин на місці. Звук перевіряємо разом із вашою командою до в’їзду перших машин.', ''),
 ('Чи можна налаштувати гучність у навушниках?', 'Так. У навушниках є регулятор та обмежувач гучності, а кожен гість налаштовує рівень звуку для себе. Обмежувач допомагає контролювати рівень звуку, але не є гарантією абсолютної безпеки для слуху.', ''),
]
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="m13 6 6 6-6 6"/></svg>'
PLUS = '<div class="faq-icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M5 12h14"/><path d="M12 5v14"/></svg></div>'
def item(i, q, a, cta):
    extra = ''
    if cta == 'calc': extra = '<a href="#price" class="faq-cta" data-cta="drivein_faq_calculator">Порахувати вартість%s</a>' % ARROW
    if cta == 'date': extra = '<a href="#book" class="faq-cta" data-cta="drivein_faq_check_date">Перевірити дату%s</a>' % ARROW
    return ('        <div class="faq-item reveal">\n'
            '          <div class="faq-q" role="button" tabindex="0" aria-expanded="false" aria-controls="bq%d"><h3>%s</h3>%s</div>\n'
            '          <div class="faq-a" id="bq%d" role="region"><p>%s</p>%s</div>\n        </div>' % (i, q, PLUS, i, a, extra))
left = '\n'.join(item(i + 1, *Q[i]) for i in range(4)); right = '\n'.join(item(i + 1, *Q[i]) for i in range(4, 8))
rep_re(r'(<div class="faq-list">\n      <div class="faq-col">\n).*?(\n      </div>\n      <div class="faq-col">\n).*?(\n      </div>\n    </div>\n    <div class="faq-more">)',
       r'\g<1>' + left.replace('\\', '\\\\') + r'\g<2>' + right.replace('\\', '\\\\') + r'\g<3>')

# ---------- Калькулятор, заклик, форма ----------
rep('<h2>Скільки коштує SILENT для конференції</h2>', '<h2>Скільки коштує драйв-ін у навушниках</h2>')
rep('<p>Для стандартного формату скористайтеся калькулятором. Якщо потрібні додаткові аудіопотоки, переклад чи особливі технічні вимоги, вартість узгоджуємо індивідуально.</p>',
    '<p>Для стандартного формату скористайтеся калькулятором: база розрахована на 40 навушників і 4 години. Якщо потрібні додаткові передавачі чи особливі умови, вартість узгоджуємо індивідуально.</p>')
# Заклик над формою: заголовок і ОДНЕ речення (рішення власника 30.11.2026).
rep('<h2>Плануєте конференцію? Обговорімо аудіоформат</h2>', '<h2>Плануєте автокіно чи драйв-ін? Обговорімо звук</h2>')
rep('<p>Розкажіть про програму, локацію й кількість учасників, і ми підкажемо, як організувати звук конференції в навушниках.</p>',
    '<p>Розкажіть про майданчик і кількість машин, і ми підкажемо, скільки потрібно навушників і каналів.</p>')
rep('<h2>Обговорити <span class="em">Silent Disco</span> для конференції</h2>', '<h2>Обговорити <span class="em">навушники</span> для драйв-іну</h2>')
rep('<option selected>Конференція</option>', '<option>Конференція</option>\n                <option selected>Драйв-ін</option>')

# ---------- контроль ----------
a = s.index('<!-- HERO:'); b = s.index('<!-- Список роликів')
left_over = re.findall(r'.{0,40}(?:воркшоп|аудіосупровід|Аудіосупровід|Конференції в навушниках|Silent Disco для конференц|приносите|принесіть).{0,40}', s[a:b])
if left_over:
    sys.exit('Лишилися тексти каркаса:\n' + '\n'.join(left_over))
os.makedirs(os.path.dirname(DST), exist_ok=True)
open(DST, 'w', encoding='utf-8').write(s)
print('OK ->', DST, len(s))
