"""Одноразовий генератор сторінки /experiences/music-colleges/ (музичні коледжі, 30.11.2026).

Бере каркас /experiences/conferences/ і підміняє кожен текст і картинку на свої (кожна заміна має збігтися
рівно один раз, інакше скрипт падає). Сценарії від власника: репетиції кількох груп в одній залі;
прослуховування й розбір записів. Друга версія (власник, 30.11.2026): погляд музиканта, репетиції колективів і хору:
клік, гайд, плейбек відсутніх партій, мікс із пульта, свій канал для кожної секції чи партії хору, коментарі викладача
між дублями. Танцювальних сцен НЕ показуємо. Звук готує колектив чи викладач; SILENT підключає його до передавачів. НЕ обіцяємо: студійної якості, безпеки
слуху, дальності сигналу. Тексти за скілом humanizer.
Фото: inbox/music-colleges/gen → inbox/music-colleges/convert.py → images/music-colleges/.
Запуск: python3 tools/gen_music_colleges_page.py  (далі python3 tools/build_en.py)
УВАГА: запуск ПЕРЕЗАПИСУЄ сторінку; після ручних правок у ній його не запускати.
"""
import base64, io, os, re, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'experiences', 'conferences', 'index.html')
DST = os.path.join(ROOT, 'experiences', 'music-colleges', 'index.html')
IMG = '../../images/music-colleges/'

def lqip(name):
    im = Image.open(os.path.join(ROOT, 'images', 'music-colleges', name)).convert('RGB')
    im.thumbnail((24, 24))
    b = io.BytesIO(); im.save(b, 'WEBP', quality=40)
    return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()

# Фото: згенеровані в ChatGPT власника за референсом навушників; вихідники inbox/music-colleges/gen/.
GROUPS = 'studentskyi-hurt-repetyruie-pid-klik.webp'          # 01 картка 3:2
DANCERS = 'barabanshchyk-hraie-pid-klik.webp'       # 02 «Чому» 2:3
PARTS = 'dzhaz-kombo-hraie-z-pleibekom.webp'             # 03 картка 3:2
LISTEN = 'khor-vchyt-partii-v-navushnykakh.webp'            # 04 картка 3:2
TEACHER = 'vykladachka-komentuie-zapys.webp'                # 05 картка 3:2
PORTRAIT = 'studentka-slukhaie-zapys.webp'                  # 08 квадрат («Чому» s-a)
STUDENT = 'basyst-kyvaie-v-rytm.webp'                      # 09 квадрат («Чому» s-b)
G1 = 'studentky-z-notamy.webp'                         # 10–15 колаж 4:5
G2 = 'skrypalky-hraiut-razom.webp'
G3 = 'saksofonistka-slukhaie-pleibek.webp'
G4 = 'vokalisty-spivaiut-pid-haid.webp'
G5 = 'violonchelistka-hraie.webp'
G6 = 'barabanshchyk-rakhuie-vstup.webp'
HANDOUT = 'vydacha-navushnykiv-u-koledzhi.webp'             # 16 2:3 («Що входить» s-main)
MIC = 'vykladach-z-mikrofonom.webp'                         # 17 квадрат («Що входить» s-a)
TECH = 'tekhnik-pidkliuchaie-pult-do-peredavacha.webp'      # 18 4:5 («Що входить» s-b)
FINAL = 'bih-bend-u-velykii-zali.webp'            # 19 16:9 («Як замовити»)

TITLE = 'Навушники для репетицій колективу: клік і плейбек | SILENT'
DESC = 'Бездротові навушники для музичних коледжів, колективів і хорів: клік, гайд і плейбек у навушниках, свій мікс для кожної секції й коментарі викладача.'
OG_T = 'Навушники для музичних коледжів і колективів | SILENT'
OG_D = 'Клік, гайд і плейбек звучать у навушниках музикантів, а кожна секція може слухати свій мікс.'
OG_ALT = 'Студентський гурт репетирує під клік у навушниках SILENT'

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
rep('images/conferences/og-conferences.jpg', 'images/music-colleges/og-music-colleges.jpg', count=2)
rep('Учасники конференції за столами в бездротових навушниках Silent Disco', OG_ALT, count=2)
rep('"name": "Конференції",', '"name": "Музичні коледжі",')
rep('"name": "Silent Disco для конференцій"', '"name": "Бездротові навушники SILENT для музичних коледжів"')
rep('"serviceType": "Silent disco"', '"serviceType": "Клік, гайд і плейбек у навушниках на репетиціях"')
rep('"name": "Організатори конференцій, форумів і бізнес-подій"', '"name": "Музичні коледжі, училища, мистецькі школи й викладачі"')
rep_re(r'"dateModified": "[0-9-]+"', '"dateModified": "2026-11-30"')
s = s.replace('https://silent.org.ua/experiences/conferences/', 'https://silent.org.ua/experiences/music-colleges/')
s = s.replace('https://silent.org.ua/en/experiences/conferences/', 'https://silent.org.ua/en/experiences/music-colleges/')
rep('<a href="/en/experiences/conferences/" hreflang="en" lang="en">EN</a>', '<a href="/en/experiences/music-colleges/" hreflang="en" lang="en">EN</a>')

# ---------- HERO ----------
rep('<span class="crumb-now">Конференції</span>', '<span class="crumb-now">Музичні коледжі</span>')
rep('<h1 class="exp-title exp-title--long"><span class="t-lead">Бездротові навушники</span> <span class="t-sub">для конференцій та бізнес-заходів</span></h1>',
    '<h1 class="exp-title exp-title--long"><span class="t-lead">Навушники<br>для репетицій<br>колективу</span> <span class="t-sub">клік, гайд і плейбек у музичному коледжі</span></h1>')
rep_re(r'<p class="exp-lead">Доповіді, воркшопи.*?</p>',
    '<p class="exp-lead">На репетиції колективу чи хору в навушниках звучить те, що потрібно музикантам: клік, гайд, плейбек відсутніх партій чи загальний мікс із пульта. Каналів три, тож кожна секція може слухати своє, а викладач коментує в мікрофон між дублями. SILENT привозить навушники, підключає звук і супроводжує репетицію.</p>')
rep('data-cta="conferences_hero_order">Обговорити конференцію</a>', 'data-cta="musiccollege_hero_order">Обговорити репетиції</a>')
rep('<span class="f-txt"><b>3 аудіоканали</b> <span>Стандартний формат.</span></span>',
    '<span class="f-txt"><b>Клік і плейбек</b> <span>у навушниках кожного.</span></span>')

gal1 = [(G1, '50% 40%'), (G2, '50% 40%'), (G3, '50% 40%')]
gal2 = [(G4, '50% 40%'), (G5, '50% 40%'), (G6, '50% 40%')]
def col(items):
    return '\n'.join('        <img style="object-position:%s" width="640" height="640" src="%s%s" alt="">' % (pos, IMG, n) for n, pos in items * 2)
rep_re(r'(<div class="gallery-col gallery-col-1">\n).*?(\n      </div>\n      <div class="gallery-col gallery-col-2">\n).*?(\n      </div>\n    </div>\n  </div>\n</section>)',
       r'\g<1>' + col(gal1).replace('\\', '\\\\') + r'\g<2>' + col(gal2).replace('\\', '\\\\') + r'\g<3>')

# ---------- Чому навушники ----------
rep('<!-- ТИХИЙ ЗВУК НА КОНФЕРЕНЦІЇ: знімки ліворуч, текст праворуч -->\n<section class="exp-section exp-story" id="conferences">',
    '<!-- ЧОМУ НАВУШНИКИ В МУЗИЧНОМУ КОЛЕДЖІ: знімки ліворуч, текст праворуч -->\n<section class="exp-section exp-story" id="music-colleges">')
rep('src="../../images/conferences/konferentsiya-velyka-zala-zi-stsenoyu.webp" alt="Велика конференц-зала зі сценою, учасники слухають доповідь у навушниках Silent Disco"',
    'src="%s%s" alt="Студент-барабанщик грає під клік у навушниках SILENT"' % (IMG, DANCERS))
rep('class="s-a" src="../../images/conferences/konferentsiya-uchasnyky-za-stolamy-v-navushnykakh.webp" alt="Учасники конференції за столами слухають доповідь у навушниках Silent Disco"',
    'class="s-a" src="%s%s" alt="Студентка уважно слухає запис у навушниках SILENT у класі з піаніно"' % (IMG, PORTRAIT))
rep('class="s-b" src="../../images/conferences/konferentsiya-pereklad-v-navushnykakh.webp" alt="Учасниця конференції з бейджем налаштовує бездротові навушники Silent Disco"',
    'class="s-b" src="%s%s" alt="Басист у навушниках SILENT грає й киває в ритм"' % (IMG, STUDENT))
rep_re(r'<h2 class="exp-h2">Коли звичайного звуку недостатньо</h2>.*?<p class="story-sub story-close">.*?</p>',
    '<h2 class="exp-h2">Коли на репетиції важко почути себе й колектив</h2>\n'
    '      <p>У репетиційній кімнаті барабани заглушають усе, клік із колонки чути погано, а викладачу доводиться перекрикувати колектив. Музиканти розходяться в темпі й витрачають час на зупинки.</p>\n'
    '      <p>У навушниках SILENT кожен чує клік і гайд просто у вухах: рахунок перед вступом, назви частин, темп. Якщо подати в навушники мікс із пульта, музикант краще чує і свій інструмент, і колектив, а плейбек закриває партії, яких сьогодні немає.</p>\n'
    '      <p>Каналів три: ритм-секція може слухати клік, партії хору свої доріжки, а решта загальний мікс. Кожна секція чує те, що їй потрібно, і репетиція йде без зайвих зупинок.</p>\n'
    '      <p class="story-sub story-close">Кожен музикант чує клік, гайд і свою партію, а колектив грає разом.</p>')

# ---------- Сценарії: чотири картки ----------
rep('<h2 class="exp-h2">Як використовувати SILENT на конференції</h2>', '<h2 class="exp-h2">Як навушники допомагають колективу на репетиції</h2>')
cards = [
    (GROUPS, '50% 40%', 'Студентський гурт репетирує під клік у навушниках SILENT', 'Клік і гайд для колективу',
     'Метроном, рахунок перед вступом і підказки про частини звучать у навушниках, тож колектив тримає темп разом.'),
    (PARTS, '50% 40%', 'Студентське джаз-комбо грає з плейбеком у навушниках SILENT', 'Плейбек замість відсутніх партій',
     'Коли когось бракує, плейбек закриває його партію, і решта колективу репетирує в повному звучанні.'),
    (LISTEN, '50% 40%', 'Дві секції хору вчать свої партії в навушниках SILENT червоного й зеленого кольору', 'Своя доріжка для кожної партії',
     'До трьох каналів: секції хору чи ансамблю вчать свої партії під окремі доріжки, а потім збираються разом.'),
    (TEACHER, '50% 40%', 'Викладачка з мікрофоном-гарнітурою коментує запис, студенти слухають у навушниках SILENT', 'Розбір із викладачем',
     'Викладач зупиняє запис чи репетицію й пояснює в мікрофон, а всі чують його в тих самих навушниках.'),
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
rep('<h2 class="exp-h2">Що дає формат конференції в навушниках</h2>', '<h2 class="exp-h2">Як це працює на заняттях</h2>')
rep_re(r'(<h2 class="exp-h2">Як це працює на заняттях</h2>\n      <ol class="gear-steps">\n).*?(\n      </ol>)',
    r'\g<1>'
    '        <li><b>Звук від колективу</b> <span>Клік, гайд, плейбек чи мікс із пульта готує колектив або викладач, а SILENT підключає їх до передавачів.</span></li>\n'
    '        <li><b>Три канали</b> <span>Кожна секція чи партія слухає свій канал, а колір підсвітки показує, хто на якому.</span></li>\n'
    '        <li><b>Голос викладача</b> <span>SILENT дає портативний передавач із мікрофоном, тож викладач говорить між дублями, і його чують у навушниках.</span></li>\n'
    '        <li><b>Гучність у кожного своя</b> <span>У навушниках є регулятор гучності, тож кожен музикант налаштовує звук під себе.</span></li>'
    r'\g<2>')

# ---------- Що входить ----------
rep('<h2 class="exp-h2">Організацію аудіоформату беремо на себе</h2>', '<h2 class="exp-h2">Звук репетиції беремо на себе</h2>')
rep('<p><a href="/">SILENT</a> — це не просто навушники. Ми організовуємо технічну частину аудіоформату, щоб вам не довелося самостійно розбиратися з обладнанням.</p>',
    '<p>Ви готуєте програму й партії, а <a href="/">SILENT</a> відповідає за те, щоб кожен музикант чув потрібне: навушники, канали й супровід.</p>')
rep_re(r'(<ul class="gear-steps gear-steps--plain">\n).*?(\n      </ul>)',
    r'\g<1>'
    '        <li><span>бездротові навушники для музикантів із регулятором гучності;</span></li>\n'
    '        <li><span>підключення кліку, гайду, плейбеку чи міксу з пульта до передавачів;</span></li>\n'
    '        <li><span>до трьох каналів для різних секцій чи партій;</span></li>\n'
    '        <li><span>портативний передавач із мікрофоном для викладача;</span></li>\n'
    '        <li><span>технічний супровід протягом репетиції.</span></li>'
    r'\g<2>')
rep('class="s-main" src="../../images/conferences/konferentsiya-hala-vecheria-stoly.webp" alt="Накриті столи в залі, на столах бездротові навушники Silent Disco"',
    'class="s-main" src="%s%s" alt="У коридорі коледжу студентові з гітарним кейсом видають бездротові навушники SILENT"' % (IMG, HANDOUT))
rep('class="s-a" src="../../images/conferences/konferentsiya-audytoriya-v-synikh-navushnykakh.webp" alt="Повна зала учасників конференції слухає виступ у світних синіх навушниках Silent Disco"',
    'class="s-a" src="%s%s" alt="Викладач із мікрофоном-гарнітурою говорить до гурту в навушниках SILENT"' % (IMG, MIC))
rep('class="s-b" src="../../images/conferences/konferentsiya-velyka-zala-z-navushnykamy-na-stiltsyakh.webp" alt="Велика конференц-зала: на кожному стільці висять сині навушники Silent Disco, на сцені три екрани"',
    'class="s-b" src="%s%s" alt="Технік SILENT підключає мікшерний пульт колективу до передавача"' % (IMG, TECH))

# ---------- Як замовити ----------
rep('<h2 class="exp-h2">Від планування до готового аудіорішення</h2>', '<h2 class="exp-h2">Від програми до першого дубля</h2>')
rep('<p class="process-lead reveal">Починаємо з вашої програми, простору та кількості учасників. На цій основі визначаємо, яка конфігурація SILENT підійде для події.</p>',
    '<p class="process-lead reveal">Починаємо зі складу колективу, приміщення й того, що має звучати в навушниках. На цій основі підбираємо комплект і канали.</p>')
rep('src="../../images/conferences/konferentsiya-afterparty-v-atriumi.webp" alt="Вечірня подія в атріумі: гості слухають музику в навушниках Silent Disco"',
    'src="%s%s" alt="Студентський біг-бенд репетирує у великій залі коледжу, музиканти в навушниках SILENT двох кольорів"' % (IMG, FINAL))
rep('<p>Дізнаємося дату, локацію, кількість гостей, формат конференції та потреби в аудіосупроводі.</p>',
    '<p>Дізнаємося дату, приміщення, склад колективу й що подавати в навушники: клік, гайд, плейбек чи мікс.</p>')
rep('<h3>Узгоджуємо конфігурацію</h3>\n        <p>Визначаємо кількість навушників, джерела звуку, канали та технічні умови.</p>',
    '<h3>Узгоджуємо комплект</h3>\n        <p>Визначаємо кількість навушників, канали для секцій і мікрофон для викладача.</p>')
rep('<p>Погоджуємо логістику, час монтажу та організацію видачі навушників.</p>',
    '<p>Погоджуємо логістику, час налаштування й порядок видачі навушників музикантам.</p>')
rep('<h3>Супроводжуємо подію</h3>\n        <p>Встановлюємо систему, перевіряємо її роботу, забезпечуємо технічний супровід і збираємо обладнання після завершення відповідно до узгодженого пакета.</p>',
    '<h3>Супроводжуємо репетицію</h3>\n        <p>Підключаємо звук, перевіряємо його разом із колективом, видаємо навушники й збираємо комплект після репетиції відповідно до узгодженого пакета.</p>')
rep('data-cta="conferences_process_order">Обговорити конференцію</a>', 'data-cta="musiccollege_process_order">Обговорити репетиції</a>')

# ---------- Стрічка форматів ----------
rep('id="more" data-default-cat="business"', 'id="more" data-default-cat="education"')
rep('<!-- UC-STRIP:START exclude="Конференції" -->', '<!-- UC-STRIP:START exclude="Музичні коледжі" -->')
rep_re(r'<p class="section-lead reveal">SILENT працює не лише для конференцій\..*?</p>',
    '<p class="section-lead reveal">Музичні коледжі лише один із форматів. У розділі «<a href="/experiences/">Тихі враження</a>» є й інші: <a href="/experiences/school/">шкільні свята</a>, <a href="/experiences/students/">студентські події</a>, <a href="/experiences/trainings/">тренінги й навчання</a> і <a href="/experiences/workshops/">майстеркласи</a>. Поради шукайте в <a href="/blog/">блозі</a>: <a href="/blog/idei-dlya-studentskoho-zakhodu/">ідеї для студентського заходу</a> і <a href="/blog/yak-orhanizuvaty-studentsku-vechirku/">як організувати студентську вечірку</a>.</p>')

# ---------- FAQ ----------
rep('Поширені запитання про Silent Disco для конференцій', 'Поширені запитання про навушники для репетицій колективу')
Q = [
 ('Що можна подавати в навушники на репетиції?', 'Клік, гайд, плейбек відсутніх партій або загальний мікс із пульта колективу. Звук готує колектив чи викладач, а SILENT підключає його до передавачів.', ''),
 ('Чи можуть різні секції слухати різне?', 'Так, каналів три. Наприклад, ритм-секція слухає клік, партії хору свої доріжки, а решта загальний мікс. Колір підсвітки показує, хто на якому каналі.', ''),
 ('Чи може викладач говорити з колективом через навушники?', 'Так. SILENT дає портативний передавач із мікрофоном, і музиканти чують викладача між дублями. Попередьте команду заздалегідь, ми налаштуємо.', ''),
 ('Чи зручно грати в навушниках?', 'Навушники бездротові, тож не заважають рухатися з інструментом, а гучність кожен музикант налаштовує під себе.', ''),
 ('Скільки коштують навушники для репетицій колективу?', 'Базовий орієнтир: від 12 000 грн за 40 навушників на 4 години. Фінальна вартість залежить від дати, локації, тривалості та кількості навушників.', 'calc'),
 ('Чи працюєте ви за межами Києва?', 'Так, SILENT працює в Києві та виїжджає по Україні. Вартість і можливість виїзду узгоджуємо з урахуванням локації та дати.', 'date'),
 ('Скільки часу потрібно на налаштування?', 'Близько 30 хвилин на місці. Звук перевіряємо разом із колективом до початку репетиції.', ''),
 ('Чи можна налаштувати гучність у навушниках?', 'Так. У навушниках є регулятор та обмежувач гучності, а кожен гість налаштовує рівень звуку для себе. Обмежувач допомагає контролювати рівень звуку, але не є гарантією абсолютної безпеки для слуху.', ''),
]
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="m13 6 6 6-6 6"/></svg>'
PLUS = '<div class="faq-icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M5 12h14"/><path d="M12 5v14"/></svg></div>'
def item(i, q, a, cta):
    extra = ''
    if cta == 'calc': extra = '<a href="#price" class="faq-cta" data-cta="musiccollege_faq_calculator">Порахувати вартість%s</a>' % ARROW
    if cta == 'date': extra = '<a href="#book" class="faq-cta" data-cta="musiccollege_faq_check_date">Перевірити дату%s</a>' % ARROW
    return ('        <div class="faq-item reveal">\n'
            '          <div class="faq-q" role="button" tabindex="0" aria-expanded="false" aria-controls="bq%d"><h3>%s</h3>%s</div>\n'
            '          <div class="faq-a" id="bq%d" role="region"><p>%s</p>%s</div>\n        </div>' % (i, q, PLUS, i, a, extra))
left = '\n'.join(item(i + 1, *Q[i]) for i in range(4)); right = '\n'.join(item(i + 1, *Q[i]) for i in range(4, 8))
rep_re(r'(<div class="faq-list">\n      <div class="faq-col">\n).*?(\n      </div>\n      <div class="faq-col">\n).*?(\n      </div>\n    </div>\n    <div class="faq-more">)',
       r'\g<1>' + left.replace('\\', '\\\\') + r'\g<2>' + right.replace('\\', '\\\\') + r'\g<3>')

# ---------- Калькулятор, заклик, форма ----------
rep('<h2>Скільки коштує SILENT для конференції</h2>', '<h2>Скільки коштують навушники для репетицій колективу</h2>')
rep('<p>Для стандартного формату скористайтеся калькулятором. Якщо потрібні додаткові аудіопотоки, переклад чи особливі технічні вимоги, вартість узгоджуємо індивідуально.</p>',
    '<p>Для стандартного формату скористайтеся калькулятором: база розрахована на 40 навушників і 4 години. Якщо потрібні додаткові передавачі чи особливі умови, вартість узгоджуємо індивідуально.</p>')
# Заклик над формою: заголовок і ОДНЕ речення (рішення власника 30.11.2026).
rep('<h2>Плануєте конференцію? Обговорімо аудіоформат</h2>', '<h2>Плануєте репетиції колективу? Обговорімо звук</h2>')
rep('<p>Розкажіть про програму, локацію й кількість учасників, і ми підкажемо, як організувати звук конференції в навушниках.</p>',
    '<p>Розкажіть про склад колективу чи хору й що має звучати в навушниках, і ми підкажемо, як розподілити канали.</p>')
rep('<h2>Обговорити <span class="em">Silent Disco</span> для конференції</h2>', '<h2>Обговорити <span class="em">навушники</span> для репетицій</h2>')
rep('<option selected>Конференція</option>', '<option>Конференція</option>\n                <option selected>Музичний коледж</option>')

# ---------- контроль ----------
a = s.index('<!-- HERO:'); b = s.index('<!-- Список роликів')
left_over = re.findall(r'.{0,40}(?:воркшоп|аудіосупровід|Аудіосупровід|Конференції в навушниках|Silent Disco для конференц|приносите|принесіть).{0,40}', s[a:b])
if left_over:
    sys.exit('Лишилися тексти каркаса:\n' + '\n'.join(left_over))
os.makedirs(os.path.dirname(DST), exist_ok=True)
open(DST, 'w', encoding='utf-8').write(s)
print('OK ->', DST, len(s))
