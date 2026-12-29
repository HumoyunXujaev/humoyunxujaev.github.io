# ─────────────────────────────────────────────────────────────
#  ALL CONTENT LIVES HERE. Edit this file, then run:
#      python3 build.py
#  Output goes to ./site  (upload that folder anywhere).
# ─────────────────────────────────────────────────────────────

def T(en, ru, uz):
    return {"en": en, "ru": ru, "uz": uz}

LANGS = ["en", "ru", "uz"]
FOLDER = {"en": "", "ru": "ru/", "uz": "uz/"}   # English lives at the root

# Empty strings are skipped automatically, so nothing broken shows up.
PERSON = {
    "name": T("Humoyun Hujaev", "Хумоюн Хужаев", "Humoyun Hujaev"),
    "location": T("Tashkent, Uzbekistan", "Ташкент, Узбекистан", "Toshkent, Oʻzbekiston"),
    "phone": "+998 99 191 11 36",
    "phone_href": "tel:+998991911136",
    "email": "hujaevhumoyun01@gmail.com",
    "linkedin": "https://www.linkedin.com/in/humoyun-hujaev/",
    "telegram": "https://t.me/smthgg001",   # from the Capibara site; confirm it is yours
    "instagram": "https://www.instagram.com/x.x.b.0319/",
    "github": "https://github.com/HumoyunXujaev",
    "website": "",     # e.g. "https://hujaev.dev" (printed on PDF resumes once you have a domain)
    "studio": "https://capibarasolutions.tech",
}

UI = {
    "home": T("Home", "Главная", "Bosh sahifa"),
    "projects": T("Projects", "Проекты", "Loyihalar"),
    "about": T("About", "Обо мне", "Men haqimda"),
    "summary": T("Summary", "О себе", "Qisqacha"),
    "experience": T("Experience", "Опыт работы", "Ish tajribasi"),
    "skills": T("Skills", "Навыки", "Koʻnikmalar"),
    "education": T("Education", "Образование", "Taʼlim"),
    "languages": T("Languages", "Языки", "Tillar"),
    "resumes": T("Resumes", "Резюме", "Rezyumelar"),
    "highlights": T("Highlights", "Ключевые результаты", "Asosiy natijalar"),
    "contacts": T("Contacts", "Контакты", "Aloqa"),
    "phone": T("Phone", "Телефон", "Telefon"),
    "hire": T("Email me", "Написать на почту", "Pochtaga yozish"),
    "chat": T("Chat on Telegram", "Написать в Telegram", "Telegram'da yozish"),
    "mail_subject": T("Job opportunity", "Вакансия", "Ish taklifi"),
    "order": T("Order a project", "Заказать проект", "Loyiha buyurtma qilish"),
    "order_title": T("Websites, apps, bots and backends, built by my team at Capibara Solutions",
                     "Сайты, приложения, боты и backend от моей команды Capibara Solutions",
                     "Saytlar, ilovalar, botlar va backend: Capibara Solutions jamoamdan"),
    "principles": T("Principles I build by", "Принципы, по которым я работаю", "Ishlashdagi tamoyillarim"),
    "txt": T("Plain-text resume", "Резюме в виде простого текста", "Oddiy matnli rezyume"),
    "weight": T("This page weighs {kb} KB", "Эта страница весит {kb} КБ", "Bu sahifa hajmi {kb} KB"),
    "loaded": T(" and loaded in {ms} ms.", " и загрузилась за {ms} мс.", ", {ms} ms da yuklandi."),
    "tech": T("Technologies I know and have worked with", "Технологии, которые я знаю и с которыми работал",
              "Men biladigan va ishlagan texnologiyalar"),
    "open": T("Open to part-time roles, or full-time roles in night hours (Tashkent time)",
               "Открыт к part-time работе или full-time в ночные часы (по Ташкенту)",
               "Part-time yoki tungi soatlarda (Toshkent vaqti) full-time ishga ochiqman"),
    "print": T("Print or save as PDF: Ctrl/Cmd + P.", "Печать или PDF: Ctrl/Cmd + P.",
               "Chop etish yoki PDF: Ctrl/Cmd + P."),
    "resumes_note": T("Every resume prints cleanly to PDF (Ctrl/Cmd + P).",
                      "Каждое резюме аккуратно печатается в PDF (Ctrl/Cmd + P).",
                      "Har bir rezyume PDF'ga toza chop etiladi (Ctrl/Cmd + P)."),
    "other_versions": T("Other versions", "Другие версии", "Boshqa versiyalar"),
    "footer": T(
        'Inspired by <a href="https://motherfuckingwebsite.com">motherfuckingwebsite.com</a>.',
        'Вдохновлено <a href="https://motherfuckingwebsite.com">motherfuckingwebsite.com</a>.',
        '<a href="https://motherfuckingwebsite.com">motherfuckingwebsite.com</a> ilhomida yaratilgan.'),
    "theme": T("Switch theme", "Сменить тему", "Mavzuni almashtirish"),
    "lang": T("Language", "Язык", "Til"),
    "invite": T("Like one of these projects? Want something similar, want to buy one or continue it together, or have an idea of your own? Get in touch, I'm happy to talk.",
                "Понравился какой-то проект? Хотите похожий, хотите купить или продолжить его вместе, или есть своя идея? Без проблем, выходите на связь, всё обсудим.",
                "Biror loyiha yoqdimi? Shunga oʻxshashini xohlaysizmi, sotib olmoqchi yoki birga davom ettirmoqchimisiz, yoki oʻz gʻoyangiz bormi? Bemalol bogʻlaning, gaplashamiz."),
    "invite_subject": T("About a project", "По поводу проекта", "Loyiha haqida"),
}

# Text above the list on the projects page; {n} is counted from PROJECTS automatically.
PROJECT_COUNT = T("projects on this page", None, "ta loyiha shu sahifada")   # Russian: see ru_projects

def ru_projects(n):
    """1 проект, 2 проекта, 17 проектов"""
    if n % 10 == 1 and n % 100 != 11: return "проект на этой странице"
    if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14): return "проекта на этой странице"
    return "проектов на этой странице"

# ── Search titles and descriptions (what Google and Yandex show). Keep descriptions under ~160 characters.
SEO = {
    "index.html": (
        T("Humoyun Hujaev: Go and Python Backend, Full-Stack Developer in Tashkent",
          "Хумоюн Хужаев: backend и full-stack разработчик в Ташкенте (Go, Python)",
          "Humoyun Hujaev: Toshkentdagi backend va full-stack dasturchi (Go, Python)"),
        T("Software engineer in Tashkent with 3+ years in production: Go, Python and Node.js backends, web apps, iOS and Android, Telegram bots, AI. Resumes and projects.",
          "Разработчик из Ташкента, 3+ года в production: backend на Go, Python и Node.js, веб, iOS и Android, Telegram-боты, AI. Проекты, резюме и контакты.",
          "Toshkentlik dasturchi, production'da 3+ yil: Go, Python va Node.js backend, veb, iOS va Android, Telegram-botlar, AI. Loyihalar, rezyume va aloqa.")),
    "projects.html": (
        T("Projects by Humoyun Hujaev: apps, Telegram bots, backends, AI",
          "Проекты Хумоюна Хужаева: приложения, Telegram-боты, backend, AI",
          "Humoyun Hujaev loyihalari: ilovalar, Telegram-botlar, backend, AI"),
        T("{n} projects with role, stack and results: Rozi, Momento, BotirCollect, Sklad, LemonShip, iTV.uz and more. Get in touch to order a similar one.",
          "Проекты ({n}) с ролью, стеком и результатами: Rozi, Momento, BotirCollect, Sklad, LemonShip, iTV.uz и другие. Можно заказать похожий.",
          "{n} ta loyiha: rol, stek va natijalar. Rozi, Momento, BotirCollect, Sklad, LemonShip, iTV.uz va boshqalar. Shunga oʻxshashini buyurtma qilish mumkin.")),
    "about.html": (
        T("About Humoyun Hujaev, software engineer from Tashkent", "О Хумоюне Хужаеве, разработчике из Ташкента", "Humoyun Hujaev haqida, Toshkentlik dasturchi"),
        T("Who Humoyun Hujaev is outside of work: languages, judo and sambo, interests, how he works and learns, photos.",
          "Кто такой Хумоюн Хужаев вне работы: языки, дзюдо и самбо, интересы, как он работает и учится, фото.",
          "Humoyun Hujaev ishdan tashqarida: tillar, dzyudo va sambo, qiziqishlar, qanday ishlashi va oʻrganishi, rasmlar.")),
}

SUMMARY_HOME = T(
    "Software engineer with 3+ years of production experience across backend (Go, Python, Node.js), web frontend (Next.js, React) and mobile (Kotlin, Kotlin Multiplatform for iOS and Android). I build systems end to end, from database design to deployment, and care about clean, maintainable code. Founder of the outsourcing studio Capibara Solutions.",
    "Software engineer с опытом 3+ года в production: backend (Go, Python, Node.js), веб-фронтенд (Next.js, React) и мобильная разработка (Kotlin, Kotlin Multiplatform для iOS и Android). Делаю системы под ключ, от проектирования БД до деплоя, и ценю чистый, поддерживаемый код. Основатель аутсорс-студии Capibara Solutions.",
    "Production'da 3+ yillik tajribaga ega dasturiy taʼminot muhandisi: backend (Go, Python, Node.js), veb-frontend (Next.js, React) va mobil ishlab chiqish (Kotlin, iOS va Android uchun Kotlin Multiplatform). Tizimlarni maʼlumotlar bazasini loyihalashdan deploygacha toʻliq yarataman va toza, qoʻllab-quvvatlanadigan kodni qadrlayman. Capibara Solutions autsorsing studiyasi asoschisi.")

HEADLINE = T("Software Engineer | Backend (Go, Python, Node.js), Full-Stack, Mobile",
             "Software Engineer | Backend (Go, Python, Node.js), Full-Stack, Mobile",
             "Software Engineer | Backend (Go, Python, Node.js), Full-Stack, Mobile")

HIGHLIGHTS = [
    T("Built Rozi end to end, a verified real-estate platform for Tashkent: iOS and Android app from one Kotlin Multiplatform codebase, a NestJS API with ~125 endpoints, a React admin panel with finance analytics, and production infrastructure.",
      "С нуля построил Rozi, платформу проверенной недвижимости для Ташкента: приложение для iOS и Android из одной кодовой базы на Kotlin Multiplatform, API на NestJS (~125 эндпоинтов), админ-панель на React с финансовой аналитикой и production-инфраструктура.",
      "Rozi'ni noldan qurdim, Toshkent uchun tekshirilgan koʻchmas mulk platformasi: Kotlin Multiplatform'dagi bitta kod bazasidan iOS va Android ilova, NestJS API (~125 endpoint), moliyaviy analitikali React admin-panel va production-infratuzilma."),
    T("Built my own ML text classifier (scikit-learn) that screens ~25,000 messages per hour on CPU and cut paid LLM costs several-fold.",
      "Создал собственный ML-классификатор текста (scikit-learn), который отсеивает ~25 000 сообщений в час на CPU и сократил расходы на платную LLM в разы.",
      "Soatiga ~25 000 xabarni CPU'da saralaydigan oʻz ML matn klassifikatorimni (scikit-learn) yaratdim va pullik LLM xarajatlarini bir necha baravar kamaytirdim."),
    T("Founded and solo-built LemonShip, a freight exchange whose LLM pipeline aggregated cargo from ~300 Telegram groups; sped up its analytics ~200x (from 10–15 s to 59 ms).",
      "В одиночку основал и построил LemonShip, биржу грузоперевозок, чей LLM-пайплайн собирал грузы из ~300 Telegram-групп; ускорил её аналитику в ~200 раз (с 10–15 с до 59 мс).",
      "LemonShip yuk birjasini yakka oʻzim asos solib qurdim: uning LLM-pipeline'i ~300 Telegram-guruhdan yuklarni yigʻgan; analitikasini ~200 baravar tezlashtirdim (10–15 s dan 59 ms gacha)."),
    T("Built a warehouse-accounting Telegram Mini App with a voice AI assistant that a real wholesale business runs on daily; covered by 213 automated tests.",
      "Построил складской учёт в Telegram Mini App с голосовым AI-помощником, на котором ежедневно работает реальный оптовый бизнес; покрыт 213 автотестами.",
      "Haqiqiy ulgurji biznes har kuni ishlatadigan, ovozli AI-yordamchili ombor hisobi Telegram Mini App'ini yaratdim; 213 ta avtotest bilan qamralgan."),
    T("Cut a high-load Telegram messaging service's memory use 15x (from ~4.5 GB to ~300 MB) while sustaining ~700–950 messages/min.",
      "Сократил потребление памяти высоконагруженного сервиса Telegram-рассылок в 15 раз (с ~4,5 ГБ до ~300 МБ) при ~700–950 сообщений/мин.",
      "Yuqori yuklamali Telegram xabar servisining xotira sarfini 15 baravar kamaytirdim (~4,5 GB dan ~300 MB gacha), daqiqasiga ~700–950 xabar bilan."),
    T("Migrated IPTV/VOD services of a platform with hundreds of thousands of users from a PHP monolith to Go microservices.",
      "Переводил сервисы IPTV/VOD-платформы с сотнями тысяч пользователей с PHP-монолита на микросервисы на Go.",
      "Yuz minglab foydalanuvchiga ega IPTV/VOD platforma servislarini PHP-monolitdan Go mikroservislariga oʻtkazdim."),
    T("Rewrote the iKIDS Android app from Java to Kotlin and shipped it with zero critical bugs and no downtime.",
      "Переписал Android-приложение iKIDS с Java на Kotlin и выпустил без критических ошибок и простоя.",
      "iKIDS Android-ilovasini Java'dan Kotlin'ga qayta yozdim va jiddiy xatolarsiz, uzilishsiz chiqardim."),
    T("Built RAG pipelines and vector search on PostgreSQL + pgvector for a conversational AI SaaS.",
      "Построил RAG-пайплайны и векторный поиск на PostgreSQL + pgvector для SaaS-платформы разговорного ИИ.",
      "Suhbatdosh AI SaaS uchun PostgreSQL + pgvector'da RAG-pipeline'lar va vektor qidiruvni yaratdim."),
    T("Promoted from intern to full-time engineer in 3 months.",
      "За 3 месяца прошёл путь от стажёра до инженера основного состава.",
      "3 oyda stajyorlikdan shtatdagi muhandis lavozimiga koʻtarildim."),
]

# ─────────────────────────────────────────────────────────────
#  BULLET BANK - every achievement written once (X-Y-Z style:
#  result + how it was measured + what I did). Resumes and the
#  projects page pick bullets from here by id.
# ─────────────────────────────────────────────────────────────
B = {
 # iTV.uz - backend (Go)
 "itv_migration": T(
  "As part of a backend team serving hundreds of thousands of users, migrated core IPTV/VOD platform services from a legacy PHP monolith to Go microservices, designing gRPC contracts and inter-service integrations for content delivery.",
  "В составе backend-команды, обслуживающей сотни тысяч пользователей, переводил ключевые сервисы IPTV/VOD-платформы с legacy PHP-монолита на микросервисы на Go, проектируя gRPC-контракты и межсервисные интеграции для доставки контента.",
  "Yuz minglab foydalanuvchiga xizmat koʻrsatuvchi backend jamoasi tarkibida IPTV/VOD platformasining asosiy servislarini eskirgan PHP-monolitdan Go mikroservislariga oʻtkazdim: kontent yetkazib berish uchun gRPC-kontraktlar va servislararo integratsiyalarni loyihaladim."),
 "itv_notify": T(
  "Replaced the legacy notification system with a Go service built from scratch, reaching full functional parity with complete unit and integration test coverage and a production-ready Docker environment.",
  "Заменил legacy-систему уведомлений сервисом на Go, написанным с нуля: полная функциональная совместимость, полное покрытие unit- и интеграционными тестами, production-ready Docker-окружение.",
  "Eski bildirishnomalar tizimini noldan yozilgan Go-servis bilan almashtirdim: toʻliq funksional moslik, unit va integratsion testlar bilan toʻliq qamrov hamda production uchun tayyor Docker-muhit."),
 "itv_gateway": T(
  "Improved service isolation, testability and maintainability by re-architecting the API Gateway to call downstream services over gRPC instead of accessing the database directly.",
  "Улучшил изоляцию сервисов, тестируемость и поддерживаемость, переработав API Gateway: вместо прямого доступа к базе данных он обращается к сервисам через gRPC.",
  "API Gateway arxitekturasini qayta qurib, servislar izolyatsiyasi, testlanuvchanlik va qoʻllab-quvvatlashni yaxshiladim: endi u maʼlumotlar bazasiga toʻgʻridan-toʻgʻri emas, gRPC orqali servislarga murojaat qiladi."),
 "itv_proxy": T(
  "Reduced latency between mobile clients and backend services by building gRPC/REST proxy routing for traffic dispatch; designed new content APIs for platform features.",
  "Снизил задержки между мобильными клиентами и backend-сервисами, реализовав gRPC/REST прокси-маршрутизацию трафика; спроектировал новые API для работы с контентом.",
  "Trafikni yoʻnaltirish uchun gRPC/REST proksi-marshrutlashni yaratib, mobil mijozlar va backend-servislar orasidagi kechikishni kamaytirdim; platforma funksiyalari uchun yangi kontent API'larini loyihaladim."),
 "itv_stability": T(
  "Cut regressions by setting up CI/CD pipelines with strict code-quality gates, and hardened stability by fixing critical runtime errors and overhauling error handling across services.",
  "Сократил число регрессий, настроив CI/CD-пайплайны со строгими проверками качества кода; повысил стабильность, устранив критические ошибки выполнения и переработав обработку ошибок в сервисах.",
  "Kod sifatini qatʼiy tekshiruvchi CI/CD pipeline'larini sozlab, regressiyalar sonini kamaytirdim; jiddiy runtime-xatolarni bartaraf etib va servislardagi xatolarni qayta ishlashni yangilab, tizim barqarorligini oshirdim."),
 "itv_team": T(
  "Contributed to architecture decisions, code reviews and the platform's ongoing evolution.",
  "Участвовал в принятии архитектурных решений, code review и развитии платформы.",
  "Arxitektura qarorlari, code review va platformani rivojlantirishda ishtirok etdim."),
 "itv_promo": T(
  "Promoted from Software Engineering Intern to full-time engineer within 3 months.",
  "За 3 месяца прошёл путь от стажёра до инженера основного состава.",
  "3 oy ichida stajyorlikdan shtatdagi muhandis lavozimiga koʻtarildim."),
 "itv_promo_android": T(
  "Promoted from Software Engineering Intern to full-time engineer within 3 months, then moved from the Android team to backend (Go).",
  "За 3 месяца прошёл путь от стажёра до инженера основного состава, затем перешёл из Android-команды в backend (Go).",
  "3 oy ichida stajyorlikdan shtatdagi muhandis lavozimiga koʻtarildim, soʻngra Android jamoasidan backend (Go) jamoasiga oʻtdim."),

 # iTV.uz - Android (iKIDS)
 "ikids_rewrite": T(
  "As lead developer, rewrote iKIDS, the platform's Android app for children, from Java to Kotlin from scratch, adopting MVVM and Clean Architecture to make the codebase maintainable.",
  "Как ведущий разработчик переписал с нуля детское Android-приложение iKIDS с Java на Kotlin, внедрив MVVM и Clean Architecture для поддерживаемости кодовой базы.",
  "Yetakchi dasturchi sifatida platformaning bolalar uchun iKIDS Android-ilovasini Java'dan Kotlin'ga noldan qayta yozdim; kod bazasini qoʻllab-quvvatlash oson boʻlishi uchun MVVM va Clean Architecture'ni joriy qildim."),
 "ikids_release": T(
  "Shipped the redesigned app (new UI/UX and business logic) to its active user base with zero critical bugs and no downtime, migrating existing users without regressions and improving performance.",
  "Выпустил переработанное приложение (новые UI/UX и бизнес-логика) для активной аудитории без единой критической ошибки и простоя, перенеся существующих пользователей без регрессий и повысив производительность.",
  "Qayta ishlangan ilovani (yangi UI/UX va biznes-mantiq) faol auditoriyaga birorta ham jiddiy xatosiz va uzilishsiz chiqardim; mavjud foydalanuvchilarni regressiyalarsiz koʻchirdim va unumdorlikni oshirdim."),
 "ikids_tv": T(
  "Solved complex Android TV / Leanback problems, which contributed to an early promotion.",
  "Решил ряд сложных задач Android TV / Leanback, что стало одной из причин быстрого повышения.",
  "Android TV / Leanback boʻyicha murakkab muammolarni hal qildim; bu tez lavozimga koʻtarilishimga sabab boʻlganlardan biri."),

 # Logit
 "logit_mailer_rearch": T(
  "Re-architected a high-load Telegram mass-messaging engine from a synchronous Celery worker pool into an independent asyncio microservice, migrating 100% of live traffic with no interruption to client service.",
  "Перепроектировал высоконагруженный движок массовых Telegram-рассылок из синхронного пула Celery-воркеров в независимый асинхронный микросервис на asyncio, перенеся 100% боевого трафика без прерывания обслуживания клиентов.",
  "Yuqori yuklamali Telegram ommaviy xabar yuborish dvigatelini sinxron Celery-worker pulidan mustaqil asyncio mikroservisiga qayta loyihaladim va jonli trafikning 100% ini mijozlarga xizmat koʻrsatishni toʻxtatmasdan koʻchirdim."),
 "logit_mailer_perf": T(
  "Cut memory use 15x (from ~4.5 GB to ~300 MB) while sustaining ~700–950 messages/min across 150+ concurrent Telegram accounts, by replacing blocking I/O with a single async event loop.",
  "Сократил потребление памяти в 15 раз (с ~4,5 ГБ до ~300 МБ) при стабильных ~700–950 сообщений/мин на 150+ одновременных Telegram-аккаунтах, заменив блокирующий I/O единым асинхронным event loop.",
  "Bloklovchi I/O'ni yagona asinxron event loop bilan almashtirib, xotira sarfini 15 baravar kamaytirdim (~4,5 GB dan ~300 MB gacha); bunda 150+ bir vaqtda ishlovchi Telegram-akkauntda daqiqasiga ~700–950 xabar barqaror yuborildi."),
 "logit_session": T(
  "Brought session losses down to zero by diagnosing a critical session-loss bug and designing deterministic, sticky account-to-proxy binding in Redis.",
  "Свёл число обрывов сессий к нулю: диагностировал критический баг потери сессий и спроектировал детерминированную закреплённую привязку «аккаунт-прокси» в Redis.",
  "Sessiyalar uzilishini nolga tushirdim: jiddiy sessiya yoʻqolishi xatosini aniqladim va Redis'da «akkaunt-proksi» deterministik qatʼiy bogʻlanishini loyihaladim."),
 "logit_antiban": T(
  "Kept accounts alive under sustained load by building an anti-ban layer (rate limiting, message-entropy salting, per-account proxy stickiness) and a Redis-backed dynamic proxy rotation that load-balances 40 proxies in real time.",
  "Сохранил аккаунты активными под постоянной нагрузкой, построив anti-ban слой (rate limiting, энтропийное «соление» сообщений, закрепление прокси за аккаунтом) и динамическую ротацию прокси на Redis с балансировкой 40 прокси в реальном времени.",
  "Doimiy yuklama ostida akkauntlarni faol saqladim: anti-ban qatlami (rate limiting, xabarlarni entropiya bilan «tuzlash», proksini akkauntga biriktirish) va 40 ta proksini real vaqtda muvozanatlovchi Redis asosidagi dinamik proksi rotatsiyasini yaratdim."),
 "logit_saas": T(
  "Built the backend of a B2B cargo-aggregation SaaS that connects cargo owners, carriers, logistics companies and logistics students: multi-role RBAC, a status-driven cargo workflow, subscription and verification scaffolding, radius-based geo-search for cargo along a route, and interactive learning modules.",
  "Разработал backend B2B SaaS для агрегации грузов, объединяющего грузовладельцев, перевозчиков, логистические компании и студентов-логистов: RBAC с несколькими ролями, статусный workflow грузов, каркас подписок и верификации, геопоиск грузов по радиусу маршрута и интерактивные учебные модули.",
  "Yuk egalari, tashuvchilar, logistika kompaniyalari va logistika talabalarini birlashtiruvchi B2B yuk agregatsiyasi SaaS'ining backendini ishlab chiqdim: koʻp rolli RBAC, statusga asoslangan yuk workflow'i, obuna va verifikatsiya karkasi, marshrut radiusi boʻyicha yuklarni geoqidiruv hamda interaktiv oʻquv modullari."),
 "logit_ai": T(
  "Automated cargo-order intake with an AI parsing pipeline (DeepSeek + LangChain) that turns free-text Telegram messages in mixed Russian/Uzbek into structured orders, with fuzzy location matching against a normalized geo-database.",
  "Автоматизировал приём заявок на грузы AI-пайплайном парсинга (DeepSeek + LangChain), который превращает свободный текст Telegram-сообщений на смешанном русском/узбекском в структурированные заявки с нечётким сопоставлением локаций по нормализованной гео-базе.",
  "Yuk buyurtmalarini qabul qilishni AI-parsing pipeline'i (DeepSeek + LangChain) bilan avtomatlashtirdim: u aralash rus/oʻzbek tilidagi erkin matnli Telegram-xabarlarni tuzilgan buyurtmalarga aylantiradi va joylashuvlarni normallashtirilgan geobaza boʻyicha noaniq (fuzzy) moslaydi."),

 # NeuroX AI
 "nx_backend": T(
  "Built the backend of an AI platform that automates customer communication, on FastAPI with JWT authentication and fully asynchronous request handling.",
  "Разработал backend AI-платформы автоматизации клиентских коммуникаций на FastAPI с JWT-аутентификацией и полностью асинхронной обработкой запросов.",
  "Mijozlar bilan muloqotni avtomatlashtiruvchi AI-platformaning backendini FastAPI'da JWT-autentifikatsiya va toʻliq asinxron soʻrovlarni qayta ishlash bilan yaratdim."),
 "nx_rag": T(
  "Enabled semantic search over users' knowledge bases by implementing RAG pipelines and document vector search on PostgreSQL + pgvector.",
  "Обеспечил семантический поиск по базам знаний пользователей, внедрив RAG-пайплайны и векторный поиск по документам на PostgreSQL + pgvector.",
  "PostgreSQL + pgvector'da RAG-pipeline'lar va hujjatlar boʻyicha vektor qidiruvni joriy qilib, foydalanuvchilarning bilim bazalari boʻyicha semantik qidiruvni taʼminladim."),
 "nx_async": T(
  "Made background message processing fault-tolerant with RabbitMQ + Celery + Redis, using retries and idempotent event handling.",
  "Сделал фоновую обработку сообщений отказоустойчивой на RabbitMQ + Celery + Redis с повторными попытками (retry) и идемпотентной обработкой событий.",
  "RabbitMQ + Celery + Redis yordamida, takroriy urinishlar (retry) va idempotent hodisalarni qayta ishlash orqali fon xabarlarini qayta ishlashni nosozliklarga chidamli qildim."),
 "nx_integr": T(
  "Integrated AmoCRM, Instagram and Telegram APIs, built a custom session and chat-history service, deployed MinIO object storage and containerized the stack with Docker.",
  "Интегрировал API AmoCRM, Instagram и Telegram, разработал собственный сервис сессий и истории чатов, развернул объектное хранилище MinIO и контейнеризировал стек в Docker.",
  "AmoCRM, Instagram va Telegram API'larini integratsiya qildim, sessiyalar va chat tarixi uchun maxsus servis yaratdim, MinIO obyekt omborini joriy qildim va stekni Docker'da konteynerlashtirdim."),

 # Telejkam & Samaziz
 "tj_backend": T(
  "Built the Telejkam e-commerce platform from scratch (Next.js, Express, MongoDB): transactional cart and order logic, a custom admin panel, and payment-gateway integration with a focus on transaction safety.",
  "С нуля разработал e-commerce платформу Telejkam (Next.js, Express, MongoDB): транзакционная логика корзины и заказов, собственная админ-панель и интеграция платёжных шлюзов с акцентом на безопасность транзакций.",
  "Telejkam e-commerce platformasini noldan yaratdim (Next.js, Express, MongoDB): savat va buyurtmalarning tranzaksion mantiqi, maxsus admin-panel hamda tranzaksiyalar xavfsizligiga urgʻu berilgan toʻlov shlyuzlari integratsiyasi."),
 "tj_ssr": T(
  "Improved page load speed and search indexing by optimizing server-side rendering (SSR) and SEO.",
  "Ускорил загрузку страниц и улучшил индексацию в поисковиках, оптимизировав SSR и SEO.",
  "SSR va SEO'ni optimallashtirib, sahifalar yuklanishini tezlashtirdim va qidiruv tizimlarida indeksatsiyani yaxshiladim."),
 "sz_api": T(
  "Designed the PostgreSQL schema and REST APIs (Django, FastAPI) for Samaziz's order-management system, including user authentication and a custom admin panel.",
  "Спроектировал схему PostgreSQL и REST API (Django, FastAPI) для системы управления заказами Samaziz, включая аутентификацию пользователей и собственную админ-панель.",
  "Samaziz buyurtmalarni boshqarish tizimi uchun PostgreSQL sxemasi va REST API'larni (Django, FastAPI) loyihaladim, jumladan foydalanuvchilar autentifikatsiyasi va maxsus admin-panelni."),
 "infra": T(
  "Set up deployment infrastructure: Docker, Nginx, Linux VPS and Certbot (TLS).",
  "Настроил инфраструктуру развёртывания: Docker, Nginx, Linux VPS, Certbot (TLS).",
  "Deploy infratuzilmasini sozladim: Docker, Nginx, Linux VPS, Certbot (TLS)."),

 # Freelance - frontend / full-stack
 "mf_arch": T(
  "Built the entire frontend of MyFoyda, a SaaS management-accounting platform for businesses, from scratch on Next.js (App Router), TypeScript, TanStack Query and Tailwind CSS.",
  "С нуля спроектировал и разработал весь фронтенд MyFoyda, SaaS-платформы управленческого учёта для бизнеса, на Next.js (App Router), TypeScript, TanStack Query и Tailwind CSS.",
  "Biznes uchun boshqaruv hisobi SaaS-platformasi MyFoyda'ning butun frontendini Next.js (App Router), TypeScript, TanStack Query va Tailwind CSS'da noldan loyihalab ishlab chiqdim."),
 "mf_reports": T(
  "Gave business owners a complete financial picture with interactive dashboards and reports (Balance Sheet, P&L, Cash Flow, Business Capitalization), including net assets, liabilities and equity calculations, custom periods, multi-level filtering by account and project, and CSV export.",
  "Дал владельцам бизнеса полную финансовую картину: интерактивные дашборды и отчёты (Баланс, P&L, Cash Flow, Капитализация бизнеса) с расчётом чистых активов, обязательств и капитала, выбором периодов, многоуровневой фильтрацией по счетам и проектам и экспортом в CSV.",
  "Biznes egalariga toʻliq moliyaviy manzarani taqdim etdim: interaktiv dashboard va hisobotlar (Balans, P&L, Cash Flow, Biznes kapitallashuvi): sof aktivlar, majburiyatlar va kapital hisob-kitobi, davrlarni tanlash, hisoblar va loyihalar boʻyicha koʻp darajali filtrlash hamda CSV'ga eksport bilan."),
 "mf_ops": T(
  "Implemented CRUD modules, multi-level income/expense category trees, a transaction-approval flow, receipt and contract uploads, inventory (products and stock), and step-by-step guides for the 1C integration extension.",
  "Реализовал CRUD-модули, многоуровневые деревья категорий доходов и расходов, согласование транзакций, загрузку чеков и договоров, складской учёт (товары и остатки) и пошаговые руководства по подключению расширения для 1С.",
  "CRUD-modullar, daromad va xarajatlarning koʻp darajali kategoriya daraxtlari, tranzaksiyalarni tasdiqlash, cheklar va shartnomalarni yuklash, ombor hisobi (tovarlar va qoldiqlar) hamda 1C kengaytmasini ulash boʻyicha bosqichma-bosqich qoʻllanmalarni amalga oshirdim."),
 "mf_auth": T(
  "Shipped secure JWT authentication (cookies, sessions), an isolated Demo Mode for guest users, and full RU/UZ localization.",
  "Внедрил безопасную JWT-авторизацию (cookies, сессии), изолированный демо-режим для гостей и полную локализацию RU/UZ.",
  "Xavfsiz JWT-avtorizatsiya (cookie, sessiyalar), mehmonlar uchun izolyatsiyalangan Demo rejim va toʻliq RU/UZ lokalizatsiyasini joriy qildim."),
 "hufari": T(
  "Built responsive, pixel-perfect interfaces for travel and geo services, Hufari Travel (travel packages, booking flows) and ECO Engineering, with React, Next.js, Tailwind CSS, Sanity.io and Leaflet maps.",
  "Создал адаптивные pixel-perfect интерфейсы для туристических и гео-сервисов Hufari Travel (турпакеты, процессы бронирования) и ECO Engineering на React, Next.js, Tailwind CSS, Sanity.io и картах Leaflet.",
  "Turistik va geo-servislar uchun moslashuvchan, pixel-perfect interfeyslar yaratdim (Hufari Travel (tur-paketlar, bron qilish jarayonlari) va ECO Engineering): React, Next.js, Tailwind CSS, Sanity.io va Leaflet xaritalari yordamida."),
 "bots": T(
  "Delivered dozens of custom Telegram bots (including Telegram Web Apps), web-automation scripts and admin dashboards that automated clients' routine work, covering design, backend, frontend, deployment and optimization.",
  "Разработал десятки Telegram-ботов (включая Telegram Web Apps), скриптов веб-автоматизации и админ-панелей, автоматизировавших рутину клиентов: от дизайна и backend до frontend, деплоя и оптимизации.",
  "Mijozlarning muntazam ishlarini avtomatlashtirgan oʻnlab Telegram-botlar (jumladan Telegram Web Apps), veb-avtomatlashtirish skriptlari va admin-panellarni ishlab chiqdim: dizayn, backend, frontend, deploy va optimallashtirishgacha."),
 "android_concepts": T(
  "Built and tested launcher-style UI concepts and app prototypes for children and smart-device systems.",
  "Создавал и тестировал UI-концепции в стиле лаунчера и прототипы приложений для детей и smart-устройств.",
  "Launcher uslubidagi UI-konsepsiyalar hamda bolalar va smart-qurilmalar uchun ilova prototiplarini yaratdim va sinovdan oʻtkazdim."),

 # LemonShip (own startup, closed)
 "ls_founder": T(
  "Founded and built LemonShip solo: a freight exchange for Uzbekistan and the CIS (Telegram bot + Mini App) connecting cargo owners, carriers and forwarders. Owned architecture, backend, frontend, DevOps, marketing and sales.",
  "В одиночку основал и построил LemonShip, биржу грузоперевозок для Узбекистана и СНГ (Telegram-бот + Mini App), соединявшую грузовладельцев, перевозчиков и экспедиторов: архитектура, backend, frontend, DevOps, маркетинг и продажи.",
  "LemonShip'ni yakka oʻzim asos solib qurdim: Oʻzbekiston va MDH uchun yuk tashish birjasi (Telegram-bot + Mini App), yuk egalari, tashuvchilar va ekspeditorlarni bogʻlagan: arxitektura, backend, frontend, DevOps, marketing va sotuv."),
 "ls_ml": T(
  "Built my own ML classifier (scikit-learn: character 3-5-gram TF-IDF + logistic regression) that screens ~25,000 messages per hour on CPU and drops non-cargo noise before it reaches the paid LLM, cutting LLM costs several-fold; trained on labels distilled from past DeepSeek decisions plus a junk corpus and validated by precision/recall on a stratified 85/15 held-out split.",
  "Создал собственный ML-классификатор (scikit-learn: TF-IDF по символьным 3-5-граммам + логистическая регрессия), который на CPU отсеивает мусор из ~25 000 сообщений в час до отправки в платную LLM и сокращает расходы на LLM в разы; обучил на разметке, полученной из прошлых решений DeepSeek, и корпусе мусора, проверил по precision/recall на стратифицированной отложенной выборке 85/15.",
  "Oʻzimning ML-klassifikatorimni yaratdim (scikit-learn: belgilar boʻyicha 3-5-gramm TF-IDF + logistik regressiya): u CPU'da soatiga ~25 000 xabarni saralaydi va yuk boʻlmagan xabarlarni pullik LLM'ga yetib bormasdan olib tashlaydi, LLM xarajatlarini bir necha baravar kamaytiradi; DeepSeek'ning oldingi qarorlaridan olingan belgilar va keraksiz matnlar korpusida oʻqitdim, stratifikatsiyalangan 85/15 ajratilgan tanlovda precision/recall bilan tekshirdim."),
 "ls_parsing": T(
  "Replaced hours of manual chat monitoring with one clean feed by building an LLM pipeline (Telethon + DeepSeek) that parsed ~300 Telegram groups, extracted 5+ structured fields (route, weight, volume, truck type, price) and removed duplicates.",
  "Заменил часы ручного мониторинга чатов единой чистой лентой: построил LLM-пайплайн (Telethon + DeepSeek), который парсил ~300 Telegram-групп, извлекал 5+ структурированных полей (маршрут, вес, объём, тип машины, цена) и удалял дубли.",
  "Chatlarni soatlab qoʻlda kuzatishni yagona toza lenta bilan almashtirdim: ~300 Telegram-guruhni parsing qilgan, 5+ tuzilgan maydonni (marshrut, ogʻirlik, hajm, mashina turi, narx) ajratib olgan va dublikatlarni olib tashlagan LLM-pipeline (Telethon + DeepSeek) yaratdim."),
 "ls_perf": T(
  "Sped up the market-analytics engine ~200x (from 10–15 s to 59 ms on 2,000 loads) by replacing hundreds of database queries with a single query plus in-memory computation.",
  "Ускорил движок аналитики рынка в ~200 раз (с 10–15 с до 59 мс на 2 000 грузов), заменив сотни запросов к БД одним запросом и вычислениями в памяти.",
  "Yuzlab maʼlumotlar bazasi soʻrovlarini bitta soʻrov va xotiradagi hisob-kitob bilan almashtirib, bozor analitikasi dvigatelini ~200 baravar tezlashtirdim (2 000 yukda 10–15 s dan 59 ms gacha)."),
 "ls_features": T(
  "Shipped route subscriptions with auto-alerts, a fair-rate calculator, price analytics by route, ton, m³ and truck type, one-tap contact reveal with an auto-drafted message, a deal CRM for forwarders (kanban, margin, Telegram reminders), referrals and admin dashboards.",
  "Запустил подписки на маршруты с авто-уведомлениями, калькулятор справедливой ставки, аналитику цен по направлениям, тоннам, м³ и типам машин, открытие контакта в один тап с авто-сообщением, CRM сделок для экспедиторов (канбан, маржа, напоминания в Telegram), реферальную программу и админ-дашборды.",
  "Avto-bildirishnomali marshrut obunalari, adolatli narx kalkulyatori, yoʻnalish, tonna, m³ va mashina turi boʻyicha narx analitikasi, avto-xabar bilan kontaktni bir bosishda ochish, ekspeditorlar uchun bitimlar CRM'i (kanban, marja, Telegram-eslatmalar), referal dastur va admin-dashboardlarni ishga tushirdim."),
 "ls_stack": T(
  "Ran it as a multi-service system (Django/DRF, PostgreSQL, Redis, Celery + Beat, ClickHouse, MinIO, aiogram, Next.js 14 + TypeScript) on Docker Compose behind Nginx and Cloudflare, with passwordless Telegram login (HMAC-verified initData exchanged for a JWT) and 44 passing pytest tests.",
  "Построил мультисервисную систему (Django/DRF, PostgreSQL, Redis, Celery + Beat, ClickHouse, MinIO, aiogram, Next.js 14 + TypeScript) на Docker Compose за Nginx и Cloudflare, со входом через Telegram без пароля (initData с проверкой HMAC и выдачей JWT) и 44 проходящими pytest-тестами.",
  "Koʻp servisli tizim qurdim (Django/DRF, PostgreSQL, Redis, Celery + Beat, ClickHouse, MinIO, aiogram, Next.js 14 + TypeScript): Nginx va Cloudflare ortida Docker Compose'da, parolsiz Telegram orqali kirish (HMAC bilan tekshirilgan initData va JWT) va 44 ta muvaffaqiyatli pytest-test bilan."),
 "ls_money": T(
  "Designed the business model: a 4% commission on exchange deals plus paid analytics subscriptions (3-, 7- and 30-day plans).",
  "Спроектировал бизнес-модель: комиссия 4% со сделок на бирже и платная подписка на аналитику (тарифы на 3, 7 и 30 дней).",
  "Biznes-modelni loyihaladim: birjadagi bitimlardan 4% komissiya va pullik analitika obunasi (3, 7 va 30 kunlik tariflar)."),

 # Sklad - warehouse accounting (freelance client, in production)
 "sk_product": T(
  "Built and launched a warehouse-accounting Telegram Mini App that runs a plumbing wholesaler's daily operations from a phone: products, receipts, sales, payments, customer debts, stock counts and analytics; in production.",
  "Разработал и запустил складской учёт в виде Telegram Mini App, на котором оптовик сантехники ведёт ежедневную работу с телефона: товары, приходы, продажи, оплаты, долги покупателей, сверки и аналитика; работает в production.",
  "Santexnika ulgurji savdogari kundalik ishini telefondan yuritadigan ombor hisobi Telegram Mini App'ini yaratib ishga tushirdim: tovarlar, kirimlar, sotuvlar, toʻlovlar, xaridorlar qarzlari, inventarizatsiya va analitika; production'da ishlamoqda."),
 "sk_ledger": T(
  "Made stock and debt figures impossible to drift by deriving them from documents (a ledger) instead of stored counters, which also gives stock on any past date for reconciliation; any document can be edited or deleted and balances recalculate automatically.",
  "Исключил расхождения остатков и долгов: они вычисляются из документов (журнала), а не хранятся счётчиками, что также даёт остаток на любую прошлую дату для сверок; любой документ можно исправить или удалить, балансы пересчитываются автоматически.",
  "Qoldiq va qarzlarning chalkashishini yoʻq qildim: ular saqlangan hisoblagichlardan emas, hujjatlardan (jurnaldan) hisoblanadi, bu esa inventarizatsiya uchun istalgan oʻtgan sanadagi qoldiqni ham beradi; har qanday hujjatni tuzatish yoki oʻchirish mumkin, balanslar avtomatik qayta hisoblanadi."),
 "sk_fx": T(
  "Implemented multi-currency accounting (USD base, UZS documents at the rate of their date), unit/box packaging conversion, and Excel import/export with a line-by-line before/after preview before anything is saved.",
  "Реализовал мультивалютный учёт (база USD, документы в сумах по курсу на их дату), пересчёт штук и коробок, импорт и экспорт Excel с построчным просмотром «было / стало» перед сохранением.",
  "Koʻp valyutali hisobni (asosiy valyuta USD, soʻmdagi hujjatlar oʻz sanasidagi kurs boʻyicha), dona va qutilarni qayta hisoblashni hamda saqlashdan oldin qatorma-qator «edi / boʻldi» koʻrinishli Excel import va eksportini amalga oshirdim."),
 "sk_ai": T(
  "Built a voice-and-text AI assistant for the elderly, visually impaired owner: Whisper speech-to-text feeds an LLM that acts only through the app's own REST API via 3 generic tools, asks 'Did I get this right?' before any change, and finds names despite typos, voice errors and mixed Cyrillic/Latin (phonetic fuzzy search).",
  "Создал голосового и текстового AI-помощника для пожилого владельца со слабым зрением: речь распознаётся через Whisper, а LLM действует только через REST API самого приложения с помощью 3 универсальных инструментов, спрашивает «Я правильно понял?» перед любым изменением и находит названия несмотря на опечатки, ошибки распознавания и смесь кириллицы и латиницы (фонетический нечёткий поиск).",
  "Koʻzi zaif keksa egasi uchun ovozli va matnli AI-yordamchi yaratdim: Whisper nutqni matnga aylantiradi, LLM esa faqat ilovaning oʻz REST API'si orqali 3 ta universal vosita bilan ishlaydi, har qanday oʻzgarishdan oldin «Toʻgʻri tushundimmi?» deb soʻraydi va nomlarni xatolar, ovoz tanish xatolari va kirill/lotin aralashmasiga qaramay topadi (fonetik fuzzy qidiruv)."),
 "sk_quality": T(
  "Covered the system with 213 automated tests (including scripted-LLM tests for the assistant); built on FastAPI, async SQLAlchemy, PostgreSQL, Alembic and aiogram, with a notification outbox for low-stock and debt alerts, Docker and Caddy with automatic HTTPS.",
  "Покрыл систему 213 автотестами (включая тесты помощника со «сценарной» LLM); стек: FastAPI, async SQLAlchemy, PostgreSQL, Alembic, aiogram, outbox-очередь уведомлений о заканчивающемся товаре и долгах, Docker и Caddy с автоматическим HTTPS.",
  "Tizimni 213 ta avtotest bilan qamradim (jumladan yordamchi uchun «ssenariyli» LLM testlari); stek: FastAPI, async SQLAlchemy, PostgreSQL, Alembic, aiogram, tugayotgan tovar va qarzlar haqida outbox-bildirishnomalar navbati, Docker va avtomatik HTTPS'li Caddy."),

 # Capibara Solutions - own outsourcing studio
 "cb_founder": T(
  "Founded Capibara Solutions, a software outsourcing studio in Tashkent (websites, online stores, Telegram bots and Mini Apps, inventory systems, backend, AI, DevOps); lead engineer and main point of contact for clients.",
  "Основал Capibara Solutions, аутсорс-студию разработки в Ташкенте (сайты, интернет-магазины, Telegram-боты и Mini Apps, складские системы, backend, AI, DevOps); ведущий инженер и основное контактное лицо для клиентов.",
  "Toshkentda Capibara Solutions dasturiy autsorsing studiyasiga asos soldim (saytlar, internet-doʻkonlar, Telegram-botlar va Mini App'lar, ombor tizimlari, backend, AI, DevOps); yetakchi muhandis va mijozlar uchun asosiy aloqa nuqtasiman."),
 "cb_site": T(
  "Built the studio's trilingual (EN/RU/UZ) website on Flask: server-rendered pages with JSON-LD, hreflang and a sitemap for SEO; one CSS and one deferred JS file, WebP images, strict CSP, and a spam-proof lead form (honeypot, timing check, rate limit) that works without JavaScript.",
  "Разработал трёхъязычный (EN/RU/UZ) сайт студии на Flask: серверный рендеринг с JSON-LD, hreflang и sitemap для SEO; один CSS- и один отложенный JS-файл, WebP-изображения, строгая CSP и защищённая от спама форма заявок (honeypot, проверка скорости отправки, rate limit), работающая без JavaScript.",
  "Studiyaning uch tilli (EN/RU/UZ) saytini Flask'da yaratdim: SEO uchun JSON-LD, hreflang va sitemap'li server-rendering; bitta CSS va bitta kechiktirilgan JS fayl, WebP rasmlar, qatʼiy CSP hamda JavaScript'siz ham ishlaydigan spamdan himoyalangan ariza formasi (honeypot, yuborish tezligi tekshiruvi, rate limit)."),
}

# Rozi (client project) is added to the bullet bank below.
B.update({
 "rz_product": T(
  "Designed and built Rozi from scratch, a verified real-estate platform for Tashkent where a moderator checks every listing on site (ownership documents, photos, freshness every 15 days): iOS and Android app, API, admin panel, landing page and production infrastructure.",
  "С нуля спроектировал и разработал Rozi, платформу проверенной недвижимости в Ташкенте, где модератор проверяет каждый объект на месте (документы о собственности, фото, актуальность раз в 15 дней): приложение для iOS и Android, API, админ-панель, лендинг и production-инфраструктура.",
  "Rozi'ni noldan loyihalab yaratdim: Toshkentdagi tekshirilgan koʻchmas mulk platformasi, unda moderator har bir obyektni joyida tekshiradi (mulk hujjatlari, rasmlar, har 15 kunda dolzarblik): iOS va Android ilova, API, admin-panel, lending va production-infratuzilma."),
 "rz_mobile": T(
  "Built the iOS and Android apps from one Kotlin Multiplatform + Compose Multiplatform codebase: 12 main screens including a filtered catalog, Yandex Maps, rent, purchase and viewing requests, roommate search, favorites and payments; Uzbek by default with Russian.",
  "Сделал приложения для iOS и Android из одной кодовой базы на Kotlin Multiplatform + Compose Multiplatform: 12 основных экранов, включая каталог с фильтрами, Яндекс Карты, заявки на аренду, покупку и показ, поиск соседа, избранное и платежи; узбекский по умолчанию и русский.",
  "Kotlin Multiplatform + Compose Multiplatform'dagi bitta kod bazasidan iOS va Android ilovalarini yaratdim: 12 ta asosiy ekran, jumladan filtrli katalog, Yandex Xaritalar, ijara, sotib olish va koʻrishga arizalar, qoʻshni qidirish, sevimlilar va toʻlovlar; standart til oʻzbekcha, ruscha ham bor."),
 "rz_api": T(
  "Built a NestJS + TypeScript API on PostgreSQL (Prisma) with ~125 endpoints and 30 data models: login by Telegram code, catalog search, a CRM for leads and viewings, deals, cash and Payme payments, moderation, finance analytics and an audit log of staff actions.",
  "Разработал API на NestJS + TypeScript и PostgreSQL (Prisma): ~125 эндпоинтов и 30 моделей данных: вход по коду из Telegram, поиск по каталогу, CRM заявок и показов, сделки, оплата наличными и через Payme, модерация, финансовая аналитика и журнал действий сотрудников.",
  "NestJS + TypeScript va PostgreSQL (Prisma) asosida API yaratdim: ~125 endpoint va 30 ta maʼlumot modeli: Telegram kodi orqali kirish, katalog boʻyicha qidiruv, arizalar va koʻrishlar CRM'i, bitimlar, naqd va Payme orqali toʻlov, moderatsiya, moliyaviy analitika va xodimlar harakatlari jurnali."),
 "rz_panel": T(
  "Built a React admin and moderator panel with 19 sections, including a finance dashboard (revenue by income type, debts, funnel, GMV, take rate) with custom interactive SVG charts and translation checks at build time.",
  "Сделал админ-панель и панель модератора на React: 19 разделов, включая финансовый дашборд (выручка по видам дохода, долги, воронка, GMV, take rate) с собственными интерактивными SVG-графиками и проверкой переводов при сборке.",
  "React'da admin va moderator paneli yaratdim: 19 boʻlim, jumladan moliyaviy dashboard (daromad turlari boʻyicha tushum, qarzlar, voronka, GMV, take rate), oʻzim yozgan interaktiv SVG-grafiklar va yigʻishda tarjimalarni tekshirish bilan."),
 "rz_quality": T(
  "Covered the API with 56 end-to-end tests in 15 suites and recorded UI tours of every app screen in both languages; deployed on Docker Compose with Caddy HTTPS, S3 storage (SeaweedFS), backups and a 27-check production smoke script.",
  "Покрыл API 56 e2e-тестами в 15 наборах и записал UI-туры по всем экранам приложения на двух языках; деплой на Docker Compose с HTTPS через Caddy, S3-хранилищем (SeaweedFS), бэкапами и скриптом проверки production из 27 пунктов.",
  "API'ni 15 toʻplamdagi 56 ta e2e-test bilan qamradim va ilovaning barcha ekranlari boʻyicha ikki tilda UI-turlar yozdim; Caddy orqali HTTPS, S3-ombor (SeaweedFS), zaxira nusxalar va 27 bandli production tekshiruv skripti bilan Docker Compose'da deploy qildim."),
 "rz_security": T(
  "Built in security and store compliance: closed database, Redis and S3 ports, signed links to private files, EXIF/GPS removal from photos, staff roles and permissions, two-person confirmation of cash, content reporting and account deletion for App Store and Google Play.",
  "Заложил безопасность и требования сторов: закрытые порты БД, Redis и S3, подписанные ссылки на приватные файлы, удаление EXIF/GPS из фото, роли и права сотрудников, подтверждение наличных двумя людьми, жалобы на контент и удаление аккаунта для App Store и Google Play.",
  "Xavfsizlik va doʻkon talablarini joriy qildim: maʼlumotlar bazasi, Redis va S3 portlari yopiq, maxfiy fayllarga imzolangan havolalar, rasmlardan EXIF/GPS olib tashlash, xodimlar rollari va huquqlari, naqd pulni ikki kishi tasdiqlashi, kontent ustidan shikoyat va App Store hamda Google Play uchun akkauntni oʻchirish."),
})

# Momento (hackathon product, team Flux) and BotirCollect (debt collection) bullets.
B.update({
 "mo_product": T(
  "Built Momento with team Flux at the Zero to One hackathon (Tashkent): an event guest takes one selfie in a Telegram Mini App and within seconds gets every photo they appear in, including group shots and background, plus a personal music video and story cards branded for the event and its sponsors.",
  "Сделал Momento с командой Flux на хакатоне Zero to One (Ташкент): гость ивента делает одно селфи в Telegram Mini App и за секунды получает все фото, где он есть, включая групповые и на дальнем плане, а также личный ролик под музыку и карточки для сторис с брендом ивента и спонсоров.",
  "Momento'ni Flux jamoasi bilan Zero to One hakatonida (Toshkent) yaratdim: ivent mehmoni Telegram Mini App'da bitta selfi qiladi va bir necha soniyada oʻzi bor barcha rasmlarni, jumladan guruh va orqa fondagi rasmlarni, hamda ivent va homiylar brendi tushirilgan shaxsiy musiqali rolik va storis kartochkalarini oladi."),
 "mo_ml": T(
  "Built the face pipeline on CPU: InsightFace (SCRFD detection + ArcFace embeddings) on ONNX Runtime, vector search in PostgreSQL with pgvector (HNSW), arq + Redis workers for recognition, imports from Google Drive and Yandex Disk, and photos that a photographer uploads later reach the guest automatically.",
  "Собрал пайплайн распознавания лиц на CPU: InsightFace (детекция SCRFD + эмбеддинги ArcFace) на ONNX Runtime, векторный поиск в PostgreSQL с pgvector (HNSW), воркеры arq + Redis для распознавания, импорт из Google Drive и Яндекс Диска; фото, которые фотограф догружает позже, приходят гостю сами.",
  "CPU'da yuzni tanish pipeline'ini yigʻdim: ONNX Runtime'da InsightFace (SCRFD detektsiya + ArcFace embedding'lar), pgvector (HNSW) bilan PostgreSQL'da vektor qidiruv, tanish uchun arq + Redis workerlari, Google Drive va Yandex Disk'dan import; fotograf keyinroq yuklagan rasmlar mehmonga oʻzi yetib boradi."),
 "mo_roles": T(
  "Built four roles on one FastAPI backend: guest (Mini App and aiogram bot), organizer web panel (events, branding, sponsors, music, Live screen, sponsor report, mailing), photographer cabinet (own shoots with a QR code, selling photos to guests, watermark, portfolio) and admin; Next.js 15 + TypeScript frontend.",
  "Сделал четыре роли на одном backend на FastAPI: гость (Mini App и бот на aiogram), веб-панель организатора (ивенты, бренд, спонсоры, музыка, Live-экран, отчёт для спонсоров, рассылка), кабинет фотографа (свои съёмки с QR, продажа фото гостям, подпись на кадрах, портфолио) и админ; фронтенд на Next.js 15 + TypeScript.",
  "Bitta FastAPI backend'da toʻrtta rol yaratdim: mehmon (Mini App va aiogram bot), tashkilotchi veb-paneli (iventlar, brend, homiylar, musiqa, Live-ekran, homiylar uchun hisobot, xabarnoma), fotograf kabineti (QR bilan oʻz suratga olishlari, rasmlarni mehmonlarga sotish, kadrlardagi imzo, portfolio) va admin; frontend Next.js 15 + TypeScript'da."),
 "mo_video": T(
  "Generated videos automatically: beat-synced montage with OpenCV and ffmpeg, a personal reel for each guest and a recap, aftermovie and teaser for the organizer on the same night.",
  "Сделал автоматическую генерацию видео: монтаж в бит на OpenCV и ffmpeg, личный ролик для каждого гостя, а для организатора «Итоги дня», aftermovie и тизер в тот же вечер.",
  "Videolarni avtomatik yaratishni qildim: OpenCV va ffmpeg'da bitga mos montaj, har bir mehmon uchun shaxsiy rolik, tashkilotchi uchun esa oʻsha kechaning oʻzida «Kun yakunlari», aftermovie va tizer."),
 "mo_quality": T(
  "Load-tested the guest flow with 700 guests in 2 minutes (QR from the stage); added a shared Telegram rate limit in Redis (up to 22 messages/s), streaming of large files, private photos in SeaweedFS (S3) behind signed links, explicit consent before face search, 297 automated tests, and deployment with Docker and Caddy HTTPS.",
  "Провёл нагрузочный прогон пути гостя: 700 гостей за 2 минуты (QR со сцены); добавил общий лимит Telegram в Redis (до 22 сообщений/с), потоковую отдачу больших файлов, приватные фото в SeaweedFS (S3) по подписанным ссылкам, явное согласие перед поиском по лицу, 297 автотестов и деплой на Docker и Caddy с HTTPS.",
  "Mehmon yoʻlini yuklama bilan sinadim: 2 daqiqada 700 mehmon (sahnadan QR); Redis'da umumiy Telegram limiti (soniyasiga 22 tagacha xabar), katta fayllarni oqim bilan berish, SeaweedFS'da (S3) imzolangan havolali maxfiy rasmlar, yuz boʻyicha qidiruvdan oldin aniq rozilik, 297 ta avtotest va Docker hamda HTTPS'li Caddy'da deploy qoʻshdim."),

 "bc_product": T(
  "Designed and built BotirCollect, a field debt-collection platform (hard collection) for banks and microfinance lenders: nightly import of overdue contracts, routing to curators by territory, assignment to collectors, GPS-tracked shifts, field visits with photo and location proof, curator review, routes, KPIs, Skip Trace, debtor SMS, dashboards and reports.",
  "Спроектировал и разработал BotirCollect, платформу выездного взыскания долгов (hard collection) для банков и МФО: ночной импорт просроченных договоров, распределение кураторам по территориям, назначение коллекторам, смены с GPS-трекингом, выезды с фото- и геоподтверждением, проверка куратором, маршруты, KPI, Skip Trace, SMS должникам, дашборды и отчёты.",
  "BotirCollect'ni loyihalab yaratdim: banklar va MMT'lar uchun qarzni joyida undirish platformasi (hard collection): muddati oʻtgan shartnomalarni tungi import qilish, hududlar boʻyicha kuratorlarga taqsimlash, kollektorlarga biriktirish, GPS-kuzatuvli smenalar, foto va geo-tasdiqli tashriflar, kurator tekshiruvi, marshrutlar, KPI, Skip Trace, qarzdorlarga SMS, dashboardlar va hisobotlar."),
 "bc_backend": T(
  "Built the backend on Django 5.2, DRF, Celery, PostgreSQL 16 and Redis, with Soft, Hard and Legal stages of a case, a call-centre queue, and a creditor API signed with HMAC-SHA256 plus Excel import and status feedback for banks; regions, districts (SOATO) and mahallas with their boundaries are loaded in one command.",
  "Сделал backend на Django 5.2, DRF, Celery, PostgreSQL 16 и Redis: стадии дела Soft, Hard и Legal, очередь колл-центра, API для кредиторов с подписью HMAC-SHA256, импорт из Excel и обратная связь по статусам для банков; регионы, районы (СОАТО) и махалли с границами загружаются одной командой.",
  "Backend'ni Django 5.2, DRF, Celery, PostgreSQL 16 va Redis'da yaratdim: ishning Soft, Hard va Legal bosqichlari, call-markaz navbati, HMAC-SHA256 imzoli kreditorlar API'si, Excel'dan import va banklar uchun statuslar boʻyicha qayta aloqa; viloyatlar, tumanlar (SOATO) va mahallalar chegaralari bilan bitta buyruqda yuklanadi."),
 "bc_apps": T(
  "Built the collector's Android app (Kotlin, Jetpack Compose, Hilt, Room + SQLCipher, WorkManager, OpenStreetMap) with a route map and auto-arrival, offline search and drafts, a bonus simulator and a curator mode; and a React 19 + TypeScript web cabinet for curators, admins, management and security in Russian and Uzbek.",
  "Сделал Android-приложение коллектора (Kotlin, Jetpack Compose, Hilt, Room + SQLCipher, WorkManager, OpenStreetMap) с картой маршрута и автоприбытием, офлайн-поиском и черновиками, симулятором бонусов и режимом куратора; и веб-кабинет на React 19 + TypeScript для кураторов, админов, руководства и службы безопасности на русском и узбекском.",
  "Kollektor uchun Android ilova (Kotlin, Jetpack Compose, Hilt, Room + SQLCipher, WorkManager, OpenStreetMap) yaratdim: avto-yetib kelishli marshrut xaritasi, oflayn qidiruv va qoralamalar, bonus simulyatori va kurator rejimi; hamda kuratorlar, adminlar, rahbariyat va xavfsizlik xizmati uchun rus va oʻzbek tillarida React 19 + TypeScript veb-kabinet."),
 "bc_security": T(
  "Built in protection of personal data: passport data and PINFL encrypted with Fernet with key rotation, an HMAC blind index for search instead of plaintext, login codes stored as hashes with limits, and monitoring of every login and action; covered the backend with 177 automated tests and prepared HTTPS deployment with Caddy and backups.",
  "Заложил защиту персональных данных: паспортные данные и ПИНФЛ шифруются Fernet с ротацией ключей, поиск идёт по HMAC blind index вместо открытого текста, коды входа хранятся хешами с лимитами попыток, каждый вход и действие отслеживаются; покрыл backend 177 автотестами и подготовил деплой с HTTPS через Caddy и бэкапами.",
  "Shaxsiy maʼlumotlar himoyasini joriy qildim: pasport maʼlumotlari va JShShIR kalitlarni almashtirish imkoni bilan Fernet orqali shifrlanadi, qidiruv ochiq matn oʻrniga HMAC blind index orqali ishlaydi, kirish kodlari urinishlar limiti bilan xesh holida saqlanadi, har bir kirish va harakat kuzatiladi; backend'ni 177 ta avtotest bilan qamradim va Caddy orqali HTTPS hamda zaxira nusxalar bilan deploy tayyorladim."),
})

REMOTE = T("Remote", "Удалённо", "Masofaviy")
PRESENT_LOGIT = T("Jun 2023 – Present", "Июнь 2023 – н. в.", "Iyun 2023 – hozirgacha")

# Default job entries (resume variants can override role/stack).
E = {
 "itv": dict(company="iTV.uz",
   about=T("IPTV & VOD streaming platform", "IPTV- и VOD-платформа", "IPTV va VOD striming platformasi"),
   role=T("Backend Engineer (Go)", "Backend-инженер (Go)", "Backend-muhandis (Go)"),
   dates=T("Nov 2025 – Jun 2026", "Нояб. 2025 – июнь 2026", "Noyabr 2025 – iyun 2026"),
   place=PERSON["location"],
   stack="Go · gRPC · PostgreSQL · Redis · Docker · CI/CD · Microservices"),
 "logit": dict(company="Logit",
   about=T("B2B logistics SaaS & Telegram automation", "B2B-логистический SaaS и Telegram-автоматизация",
           "B2B logistika SaaS va Telegram-avtomatlashtirish"),
   role=T("Backend Engineer (Python)", "Backend-инженер (Python)", "Backend-muhandis (Python)"),
   dates=PRESENT_LOGIT, place=REMOTE,
   stack="Python · asyncio · FastAPI · Django · Telethon · PostgreSQL · Redis · RabbitMQ · LangChain · Docker"),
 "neurox": dict(company="NeuroX AI",
   about=T("Conversational AI SaaS platform", "SaaS-платформа разговорного ИИ", "Suhbatdosh AI SaaS-platformasi"),
   role=T("Backend Engineer (Python)", "Backend-инженер (Python)", "Backend-muhandis (Python)"),
   dates=T("2024 – 2025", "2024 – 2025", "2024 – 2025"), place=REMOTE,
   stack="FastAPI · PostgreSQL · pgvector · RabbitMQ · Celery · Redis · MinIO · Docker"),
 "freelance": dict(company=T("Freelance", "Фриланс", "Frilans"),
   about=T("client projects, own products & my studio", "клиентские проекты, свои продукты и моя студия",
           "mijoz loyihalari, oʻz mahsulotlarim va studiyam"),
   role=T("Freelance Software Engineer · Founder of Capibara Solutions",
          "Freelance Software Engineer · основатель Capibara Solutions",
          "Freelance Software Engineer · Capibara Solutions asoschisi"),
   dates=PRESENT_LOGIT, place=T("Remote · Tashkent", "Удалённо · Ташкент", "Masofaviy · Toshkent"), stack=""),
 "myfoyda": dict(company="MyFoyda",
   about=T("SaaS management accounting (FinTech)", "SaaS управленческого учёта (FinTech)", "Boshqaruv hisobi SaaS (FinTech)"),
   role=T("Frontend Engineer", "Frontend-инженер", "Frontend-muhandis"), dates=T("", "", ""), place=REMOTE,
   stack="Next.js · TypeScript · TanStack Query · Tailwind CSS"),
 "telejkam": dict(company="Telejkam",
   about=T("e-commerce platform", "e-commerce платформа", "e-commerce platforma"),
   role=T("Full-Stack Engineer", "Full-Stack-инженер", "Full-Stack muhandis"),
   dates=T("Dec 2023 – Apr 2024", "Дек. 2023 – апр. 2024", "Dekabr 2023 – aprel 2024"), place=REMOTE,
   stack="Next.js · Tailwind CSS · Express.js · MongoDB"),
 "samaziz": dict(company="Samaziz",
   about=T("order-management backend", "backend управления заказами", "buyurtmalarni boshqarish backendi"),
   role=T("Backend Engineer", "Backend-инженер", "Backend-muhandis"),
   dates=T("Sep 2023 – Jan 2024", "Сент. 2023 – янв. 2024", "Sentabr 2023 – yanvar 2024"), place=REMOTE,
   stack="Django · FastAPI · PostgreSQL · Docker · Nginx"),
 "hufari": dict(company="Hufari Travel & ECO Engineering",
   about=T("travel booking & geo-service UIs", "UI бронирования туров и гео-сервиса", "tur bron qilish va geo-servis UI"),
   role=T("Frontend Developer", "Frontend-разработчик", "Frontend-dasturchi"),
   dates=T("Jun – Aug 2023", "Июнь – авг. 2023", "Iyun – avgust 2023"), place=REMOTE,
   stack="React · Next.js · Tailwind CSS · Sanity.io · Leaflet"),
 "bots": dict(company=T("Telegram bots & automation", "Telegram-боты и автоматизация", "Telegram-botlar va avtomatlashtirish"),
   about=T("various clients", "разные клиенты", "turli mijozlar"),
   role=T("Full-Stack Developer", "Full-Stack-разработчик", "Full-Stack dasturchi"), dates=T("", "", ""), place=REMOTE,
   stack="Python · Telegram Bot API · Telegram Web Apps · Node.js"),
 "android_exp": dict(company=T("Android experiments", "Android-эксперименты", "Android tajribalari"),
   about=T("personal projects", "личные проекты", "shaxsiy loyihalar"),
   role=T("Android Developer", "Android-разработчик", "Android-dasturchi"), dates=T("", "", ""), place=REMOTE,
   stack="Kotlin · Android TV / Leanback · Media3 / ExoPlayer · Jetpack Compose"),
 "tjsz": dict(company="Telejkam & Samaziz",
   about=T("E-commerce platform & order-management API", "E-commerce платформа и API управления заказами",
           "E-commerce platforma va buyurtmalarni boshqarish API"),
   role=T("Backend / Full-Stack Engineer", "Backend / Full-Stack-инженер", "Backend / Full-Stack muhandis"),
   dates=T("Sep 2023 – Apr 2024", "Сент. 2023 – апр. 2024", "Sentabr 2023 – aprel 2024"), place=REMOTE,
   stack="Django · FastAPI · PostgreSQL · Express.js · MongoDB · Next.js · Docker · Nginx"),
 "lemonship": dict(company="LemonShip",
   about=T("own startup · freight exchange with an ML + LLM pipeline", "свой стартап · биржа грузоперевозок с ML + LLM пайплайном",
           "oʻz startapim · ML + LLM pipeline'li yuk tashish birjasi"),
   role=T("Founder & Full-Stack Engineer", "Основатель и Full-Stack-инженер", "Asoschi va Full-Stack muhandis"),
   dates=T("2026 · closed", "2026 · закрыт", "2026 · yopilgan"), place=PERSON["location"],
   stack="Python · scikit-learn (ML) · DeepSeek (LLM) · Django/DRF · PostgreSQL · Redis · Celery · ClickHouse · Next.js · TypeScript · Docker"),
 "sklad": dict(company="Sklad",
   about=T("client project · warehouse accounting Telegram Mini App, in production", "клиентский проект · складской учёт в Telegram Mini App, в production",
           "mijoz loyihasi · ombor hisobi Telegram Mini App, production'da"),
   role=T("Full-Stack Engineer (freelance)", "Full-Stack-инженер (фриланс)", "Full-Stack muhandis (frilans)"),
   dates=T("2026", "2026", "2026"), place=REMOTE,
   stack="Python · FastAPI · async SQLAlchemy · PostgreSQL · Alembic · aiogram · LLM · Whisper · Docker · Caddy"),
 "rozi": dict(company="Rozi",
   about=T("client project · verified real-estate platform, web live, apps launching Dec 2026",
           "клиентский проект · платформа проверенной недвижимости, сайт работает, приложения выходят в декабре 2026",
           "mijoz loyihasi · tekshirilgan koʻchmas mulk platformasi, sayt ishlamoqda, ilovalar 2026-yil dekabrida chiqadi"),
   role=T("Full-Stack & Mobile Engineer (freelance)", "Full-Stack и мобильный инженер (фриланс)", "Full-Stack va mobil muhandis (frilans)"),
   dates=T("2026", "2026", "2026"), place=PERSON["location"],
   stack="Kotlin Multiplatform · Compose Multiplatform · Ktor · NestJS · TypeScript · Prisma · PostgreSQL · Redis · React · Docker · Caddy"),
 "momento": dict(company="Momento",
   about=T("hackathon product, team Flux · selfie search of event photos in Telegram",
           "продукт с хакатона, команда Flux · поиск своих фото с ивента по селфи в Telegram",
           "hakaton mahsuloti, Flux jamoasi · Telegram'da selfi orqali ivent rasmlarini qidirish"),
   role=T("Full-Stack & ML Engineer", "Full-Stack и ML-инженер", "Full-Stack va ML muhandis"),
   dates=T("Dec 2026", "Дек. 2026", "Dekabr 2026"), place=PERSON["location"],
   stack="Python · FastAPI · InsightFace · ONNX Runtime · PostgreSQL · pgvector · arq · Redis · SeaweedFS · aiogram · Next.js · ffmpeg · Docker · Caddy"),
 "botircollect": dict(company="BotirCollect",
   about=T("field debt-collection platform for banks and microfinance lenders, preparing a pilot",
           "платформа выездного взыскания долгов для банков и МФО, готовится пилот",
           "banklar va MMT'lar uchun qarzni joyida undirish platformasi, pilotga tayyorlanmoqda"),
   role=T("Full-Stack & Mobile Engineer", "Full-Stack и мобильный инженер", "Full-Stack va mobil muhandis"),
   dates=T("2026", "2026", "2026"), place=PERSON["location"],
   stack="Python · Django 5.2 · DRF · Celery · PostgreSQL 16 · Redis · Kotlin · Jetpack Compose · React 19 · TypeScript · Docker · Caddy"),
 "capibara": dict(company="Capibara Solutions",
   about=T("my software outsourcing studio · founder", "моя аутсорс-студия разработки · основатель", "dasturiy autsorsing studiyam · asoschi"),
   role=T("Founder · Full-Stack Engineer", "Основатель · Full-Stack-инженер", "Asoschi · Full-Stack muhandis"),
   dates=T("2026 – Present", "2026 – н. в.", "2026 – hozirgacha"), place=PERSON["location"],
   stack="Python · Flask · JavaScript · SEO · Docker"),
}

EDUCATION = dict(
    school=T("Inha University in Tashkent", "Университет Инха в Ташкенте", "Toshkent shahridagi Inha universiteti"),
    dates=T("2025 – May 2029 (expected)", "2025 – май 2029 (ожидается)", "2025 – may 2029 (kutilmoqda)"),
    degree=T("B.S. in Computer Science & Software Engineering",
             "Бакалавр: компьютерные науки и программная инженерия",
             "Bakalavr: kompyuter fanlari va dasturiy injiniring"))

RESUME_LANGS = T("English: C1 (IELTS 7.0) · Russian: fluent · Uzbek: native",
                 "Английский: C1 (IELTS 7.0) · Русский: свободно · Узбекский: родной",
                 "Ingliz tili: C1 (IELTS 7.0) · Rus tili: erkin · Oʻzbek tili: ona tili")

# Skill-row labels
L_LANG = T("Languages", "Языки программирования", "Dasturlash tillari")
L_BACK = T("Backend", "Backend", "Backend")
L_ASYNC = T("Async & messaging", "Асинхронность и очереди", "Asinxronlik va navbatlar")
L_DB = T("Databases & storage", "Базы данных и хранилища", "Maʼlumotlar bazalari va omborlar")
L_ARCH = T("Architecture", "Архитектура", "Arxitektura")
L_FRONT = T("Frontend", "Frontend", "Frontend")
L_ANDROID = T("Android", "Android", "Android")
L_AI = T("AI & integrations", "AI и интеграции", "AI va integratsiyalar")
L_OPS = T("DevOps & tools", "DevOps и инструменты", "DevOps va vositalar")
L_UI = T("UI/UX", "UI/UX", "UI/UX")

ARCH = T("Microservices, SOLID, Clean Architecture, REST & gRPC APIs, high-load systems, system design",
         "Микросервисы, SOLID, Clean Architecture, REST и gRPC API, высоконагруженные системы, системный дизайн",
         "Mikroservislar, SOLID, Clean Architecture, REST va gRPC API, yuqori yuklamali tizimlar, tizim dizayni")
OPS = "Docker, Docker Compose, CI/CD, Nginx, Caddy, Cloudflare, Certbot, Linux / WSL, VPS, Git / GitHub, Sentry"
AI = ("ML text classification (scikit-learn), RAG pipelines, vector search, LLM tool calling, LangChain, DeepSeek, Whisper speech-to-text, "
      "AmoCRM / Telegram / Instagram APIs, Telegram bots & Mini Apps (aiogram, Telethon)")
ANDROID = ("Kotlin Multiplatform, Compose Multiplatform (iOS + Android), Ktor, Koin, Coil, Kotlin, Coroutines, StateFlow / LiveData, MVVM, Clean Architecture, Room, SharedPreferences, "
           "Retrofit / OkHttp, RecyclerView, ConstraintLayout, Media3 / ExoPlayer, Android TV / Leanback, Jetpack Compose (basics)")
FRONT = "Next.js (App Router, SSR), React, TypeScript, TanStack Query, Redux, Tailwind CSS, Framer Motion"

# ─────────────────────────────────────────────────────────────
#  RESUME VERSIONS. To tailor for a vacancy: copy a block,
#  change slug/title/summary, reorder entries and bullet ids.
# ─────────────────────────────────────────────────────────────
VARIANTS = [
 dict(slug="general",
  label=T("General (all fields)", "Общее (все направления)", "Umumiy (barcha yoʻnalishlar)"),
  desc=T("Backend, frontend and Android in one resume.", "Backend, frontend и Android в одном резюме.",
         "Backend, frontend va Android bitta rezyumeda."),
  title=T("Software Engineer | Backend, Full-Stack, Android", "Software Engineer | Backend, Full-Stack, Android",
          "Software Engineer | Backend, Full-Stack, Android"),
  summary=T(
   "Software engineer with 3+ years of production experience across backend (Go, Python), web frontend (Next.js, React) and Android (Kotlin). Migrated IPTV/VOD platform services from PHP to Go microservices, cut a high-load service's memory use 15x, rewrote a children's Android app from Java to Kotlin with zero regressions, and built AI and SaaS products end to end, including my own freight-exchange startup and a production warehouse app with a voice AI assistant. Founder of the outsourcing studio Capibara Solutions.",
   "Software engineer с опытом 3+ года в production: backend (Go, Python), веб-фронтенд (Next.js, React) и Android (Kotlin). Переводил сервисы IPTV/VOD-платформы с PHP на микросервисы на Go, сократил потребление памяти высоконагруженного сервиса в 15 раз, переписал детское Android-приложение с Java на Kotlin без регрессий и строил AI- и SaaS-продукты под ключ, включая собственный стартап-биржу грузоперевозок и работающее складское приложение с голосовым AI-помощником. Основатель аутсорс-студии Capibara Solutions.",
   "Production'da 3+ yillik tajribaga ega dasturiy taʼminot muhandisi: backend (Go, Python), veb-frontend (Next.js, React) va Android (Kotlin). IPTV/VOD platforma servislarini PHP'dan Go mikroservislariga oʻtkazdim, yuqori yuklamali servisning xotira sarfini 15 baravar kamaytirdim, bolalar Android-ilovasini Java'dan Kotlin'ga regressiyalarsiz qayta yozdim hamda AI va SaaS mahsulotlarini toʻliq yaratdim, jumladan oʻzimning yuk birjasi startapini va ovozli AI-yordamchili ishlab turgan ombor ilovasini. Capibara Solutions autsorsing studiyasi asoschisi."),
  entries=[
   ("freelance", {}, [
     ("rozi", ["rz_product", "rz_mobile", "rz_api", "rz_panel"]),
     ("momento", ["mo_product", "mo_ml"]),
     ("botircollect", ["bc_product", "bc_backend"]),
     ("capibara", ["cb_founder", "cb_site"]),
     ("lemonship", ["ls_founder", "ls_parsing", "ls_ml", "ls_perf", "ls_features", "ls_stack", "ls_money"]),
     ("sklad", ["sk_product", "sk_ai", "sk_ledger", "sk_fx", "sk_quality"]),
     ("logit", ["logit_mailer_rearch", "logit_mailer_perf", "logit_session", "logit_antiban", "logit_saas", "logit_ai"]),
     ("neurox", ["nx_backend", "nx_rag", "nx_async", "nx_integr"]),
     ("myfoyda", ["mf_arch", "mf_reports", "mf_ops", "mf_auth"]),
     ("telejkam", ["tj_backend", "tj_ssr"]),
     ("samaziz", ["sz_api", "infra"]),
     ("hufari", ["hufari"]),
     ("bots", ["bots"]),
   ]),
   ("itv", dict(role=T("Backend Engineer (Go) · previously Android Engineer", "Backend-инженер (Go) · ранее Android-разработчик",
                       "Backend-muhandis (Go) · avval Android-dasturchi"),
                stack="Go · gRPC · PostgreSQL · Redis · Docker · CI/CD · Kotlin · Android"),
    ["itv_migration", "itv_notify", "itv_gateway", "itv_proxy", "itv_stability", "itv_team",
     "ikids_rewrite", "ikids_release", "ikids_tv", "itv_promo_android"]),
  ],
  skills=[(L_LANG, "Go, Python, Kotlin, Java, TypeScript, JavaScript, SQL, C++, PHP"),
          (L_BACK, "FastAPI, Django, Flask, Gin, Node.js, NestJS, Express.js, Prisma, REST, gRPC, JWT"),
          (L_ASYNC, "asyncio, RabbitMQ, Celery, Redis, background workers"),
          (L_DB, "PostgreSQL (SQLAlchemy, Alembic), ClickHouse, pgvector, MongoDB, Redis, MinIO"),
          (L_FRONT, FRONT),
          (L_ANDROID, "Kotlin, Coroutines, MVVM, Clean Architecture, Room, Retrofit, Media3 / ExoPlayer, Android TV / Leanback"),
          (L_AI, "ML (scikit-learn), RAG, vector search, LLM tool calling, LangChain, DeepSeek, Whisper, Telegram bots & Mini Apps"),
          (L_OPS, "Docker, CI/CD, Nginx, Caddy, Cloudflare, Linux / VPS, Git, Sentry")]),

 dict(slug="backend",
  label=T("Backend: Go & Python", "Backend: Go и Python", "Backend: Go va Python"),
  desc=T("Universal backend resume.", "Универсальное backend-резюме.", "Universal backend rezyume."),
  title=T("Backend Engineer | Go & Python", "Backend-инженер | Go и Python", "Backend-muhandis | Go va Python"),
  summary=T(
   "Backend engineer with 3+ years building microservices, distributed systems and SaaS platforms in Go and Python. Experienced in gRPC services, high-load asynchronous pipelines, legacy migration and production infrastructure, delivering B2B, AI and logistics products from architecture through deployment, including a freight-exchange startup I founded and built solo.",
   "Backend-инженер с опытом 3+ года в разработке микросервисов, распределённых систем и SaaS-платформ на Go и Python. Опыт в gRPC-сервисах, высоконагруженных асинхронных пайплайнах, миграции legacy-систем и построении production-инфраструктуры. Разрабатываю B2B, AI и логистические продукты от архитектуры до внедрения, включая собственный стартап-биржу грузоперевозок, построенный в одиночку.",
   "Go va Python'da mikroservislar, taqsimlangan tizimlar va SaaS-platformalar yaratishda 3+ yillik tajribaga ega backend-muhandis. gRPC-servislar, yuqori yuklamali asinxron pipeline'lar, legacy-tizimlarni migratsiya qilish va production-infratuzilma boʻyicha tajribam bor. B2B, AI va logistika mahsulotlarini arxitekturadan deploygacha yetkazaman, jumladan oʻzim asos solgan va yakka oʻzim qurgan yuk birjasi startapini."),
  entries=[
   ("itv", {}, ["itv_migration", "itv_notify", "itv_gateway", "itv_proxy", "itv_stability", "itv_team", "itv_promo"]),
   ("freelance", {}, [
     ("rozi", ["rz_product", "rz_api", "rz_security", "rz_quality"]),
     ("botircollect", ["bc_product", "bc_backend", "bc_security"]),
     ("momento", ["mo_product", "mo_ml", "mo_quality"]),
     ("capibara", ["cb_founder"]),
     ("lemonship", ["ls_founder", "ls_parsing", "ls_ml", "ls_perf", "ls_stack", "ls_money"]),
     ("sklad", ["sk_product", "sk_ledger", "sk_ai", "sk_fx", "sk_quality"]),
     ("logit", ["logit_mailer_rearch", "logit_mailer_perf", "logit_session", "logit_antiban", "logit_saas", "logit_ai"]),
     ("neurox", ["nx_backend", "nx_rag", "nx_async", "nx_integr"]),
     ("telejkam", ["tj_backend"]),
     ("samaziz", ["sz_api", "infra"]),
     ("bots", ["bots"]),
   ]),
  ],
  skills=[(L_LANG, "Go, Python, SQL, TypeScript, JavaScript, Kotlin, Java, C++, PHP"),
          (L_BACK, "Gin, FastAPI, Django, Flask, Node.js, NestJS, Express.js, Prisma, REST, gRPC, JWT"),
          (L_ASYNC, "gRPC, RabbitMQ, Celery, asyncio, Redis, background workers"),
          (L_DB, "PostgreSQL (SQLAlchemy, Alembic), ClickHouse, Redis, pgvector, MongoDB, MinIO"),
          (L_ARCH, ARCH), (L_OPS, OPS), (L_AI, AI)]),

 dict(slug="go",
  label=T("Go backend", "Go backend", "Go backend"),
  desc=T("Go-first, for Golang vacancies.", "Акцент на Go, для Golang-вакансий.", "Go'ga urgʻu, Golang vakansiyalari uchun."),
  title=T("Go Backend Engineer", "Go backend-инженер", "Go backend-muhandis"),
  summary=T(
   "Go backend engineer with 3+ years of backend experience. At iTV.uz, migrated IPTV/VOD services of a platform with hundreds of thousands of users from a PHP monolith to Go microservices over gRPC, and rebuilt the notification service and API Gateway. Also ship high-load asynchronous systems in Python, with a strong focus on testing, CI/CD and service isolation.",
   "Go backend-инженер с опытом backend-разработки 3+ года. В iTV.uz переводил сервисы IPTV/VOD-платформы с сотнями тысяч пользователей с PHP-монолита на микросервисы на Go с gRPC, переписал сервис уведомлений и API Gateway. Также строю высоконагруженные асинхронные системы на Python; делаю упор на тестирование, CI/CD и изоляцию сервисов.",
   "3+ yillik backend tajribasiga ega Go backend-muhandis. iTV.uz'da yuz minglab foydalanuvchiga ega IPTV/VOD platforma servislarini PHP-monolitdan gRPC asosidagi Go mikroservislariga oʻtkazdim, bildirishnomalar servisi va API Gateway'ni qayta qurdim. Python'da ham yuqori yuklamali asinxron tizimlar yarataman; testlash, CI/CD va servislar izolyatsiyasiga alohida eʼtibor beraman."),
  entries=[
   ("itv", {}, ["itv_migration", "itv_notify", "itv_gateway", "itv_proxy", "itv_stability", "itv_team", "itv_promo"]),
   ("freelance", {}, [
     ("rozi", ["rz_product", "rz_api", "rz_quality"]),
     ("momento", ["mo_product", "mo_ml"]),
     ("capibara", ["cb_founder"]),
     ("lemonship", ["ls_founder", "ls_parsing", "ls_ml", "ls_perf", "ls_stack"]),
     ("sklad", ["sk_product", "sk_ledger", "sk_ai", "sk_quality"]),
     ("logit", ["logit_mailer_rearch", "logit_mailer_perf", "logit_session", "logit_antiban", "logit_saas"]),
     ("neurox", ["nx_backend", "nx_rag", "nx_async", "nx_integr"]),
     ("samaziz", ["sz_api", "infra"]),
   ]),
  ],
  skills=[(L_LANG, T("Go (primary), Python, SQL, TypeScript, Kotlin, C++, PHP", "Go (основной), Python, SQL, TypeScript, Kotlin, C++, PHP",
                     "Go (asosiy), Python, SQL, TypeScript, Kotlin, C++, PHP")),
          (L_BACK, "Gin, gRPC, REST, FastAPI, Django, JWT"),
          (L_ASYNC, "gRPC, RabbitMQ, Redis, asyncio, Celery, background workers"),
          (L_DB, "PostgreSQL, ClickHouse, Redis, pgvector, MongoDB, MinIO"),
          (L_ARCH, ARCH),
          (T("Testing & quality", "Тестирование и качество", "Testlash va sifat"),
           T("Unit & integration tests, CI/CD quality gates, code review, error handling",
             "Unit- и интеграционные тесты, quality gates в CI/CD, code review, обработка ошибок",
             "Unit va integratsion testlar, CI/CD quality gate'lari, code review, xatolarni qayta ishlash")),
          (L_OPS, OPS)]),

 dict(slug="python",
  label=T("Python backend", "Python backend", "Python backend"),
  desc=T("Python-first, for Python/FastAPI/Django vacancies.", "Акцент на Python, для вакансий Python/FastAPI/Django.",
         "Python'ga urgʻu, Python/FastAPI/Django vakansiyalari uchun."),
  title=T("Python Backend Engineer", "Python backend-инженер", "Python backend-muhandis"),
  summary=T(
   "Backend engineer with 3+ years building high-load asynchronous systems in Python. I specialize in advanced asyncio, FastAPI microservices and PostgreSQL/Redis optimization, taking services from clean architecture through Dockerized deployment and production incident response. Also founded and solo-built a freight-exchange startup and a production warehouse app with a voice AI assistant.",
   "Backend-инженер с опытом 3+ года в построении высоконагруженных асинхронных систем на Python. Специализируюсь на продвинутом asyncio, микросервисах на FastAPI и оптимизации PostgreSQL/Redis. Веду сервисы от чистой архитектуры через развёртывание в Docker до сопровождения в production. Также в одиночку основал и построил стартап-биржу грузоперевозок и работающее складское приложение с голосовым AI-помощником.",
   "Python'da yuqori yuklamali asinxron tizimlar yaratishda 3+ yillik tajribaga ega backend-muhandis. Ixtisosligim: ilgʻor asyncio, FastAPI mikroservislari va PostgreSQL/Redis optimallashtirish: servislarni toza arxitekturadan Docker'da deploy va production'dagi nosozliklarni bartaraf etishgacha olib boraman. Shuningdek, yuk birjasi startapiga asos solib uni yakka oʻzim qurdim va ovozli AI-yordamchili ishlab turgan ombor ilovasini yaratdim."),
  entries=[
   ("freelance", {}, [
     ("rozi", ["rz_product", "rz_api"]),
     ("momento", ["mo_product", "mo_ml", "mo_quality"]),
     ("botircollect", ["bc_product", "bc_backend", "bc_security"]),
     ("capibara", ["cb_founder"]),
     ("lemonship", ["ls_founder", "ls_parsing", "ls_ml", "ls_perf", "ls_stack", "ls_money"]),
     ("sklad", ["sk_product", "sk_ai", "sk_ledger", "sk_fx", "sk_quality"]),
     ("logit", ["logit_mailer_rearch", "logit_mailer_perf", "logit_session", "logit_antiban", "logit_saas", "logit_ai"]),
     ("neurox", ["nx_backend", "nx_rag", "nx_async", "nx_integr"]),
     ("samaziz", ["sz_api", "infra"]),
     ("bots", ["bots"]),
   ]),
   ("itv", {}, ["itv_migration", "itv_notify", "itv_gateway", "itv_stability", "itv_team"]),
  ],
  skills=[(L_LANG, T("Python (primary), SQL, Go, TypeScript, JavaScript, C++, PHP", "Python (основной), SQL, Go, TypeScript, JavaScript, C++, PHP",
                     "Python (asosiy), SQL, Go, TypeScript, JavaScript, C++, PHP")),
          (T("Frameworks", "Фреймворки", "Freymvorklar"), "FastAPI, Django, Django REST Framework, Flask, aiogram, Celery"),
          (L_ASYNC, T("asyncio (advanced), RabbitMQ, Celery, gRPC, event-driven processing",
                      "asyncio (продвинутый), RabbitMQ, Celery, gRPC, event-driven обработка",
                      "asyncio (ilgʻor), RabbitMQ, Celery, gRPC, event-driven qayta ishlash")),
          (L_DB, T("PostgreSQL: schema design, complex queries, optimization; SQLAlchemy (async), Alembic; ClickHouse, Redis, pgvector, MongoDB",
                   "PostgreSQL: проектирование схем, сложные запросы, оптимизация; SQLAlchemy (async), Alembic; ClickHouse, Redis, pgvector, MongoDB",
                   "PostgreSQL: sxema loyihalash, murakkab soʻrovlar, optimallashtirish; SQLAlchemy (async), Alembic; ClickHouse, Redis, pgvector, MongoDB")),
          (L_ARCH, ARCH), (L_OPS, OPS), (L_AI, AI)]),

 dict(slug="frontend",
  label=T("Frontend: Next.js / React", "Frontend: Next.js / React", "Frontend: Next.js / React"),
  desc=T("For frontend and full-stack vacancies.", "Для frontend- и full-stack-вакансий.", "Frontend va full-stack vakansiyalari uchun."),
  title=T("Frontend Engineer | Next.js, React, TypeScript", "Frontend-инженер | Next.js, React, TypeScript",
          "Frontend-muhandis | Next.js, React, TypeScript"),
  summary=T(
   "Frontend engineer with 3+ years of experience building production web apps with Next.js, React and TypeScript. Built the entire frontend of a SaaS accounting platform (financial reports, dashboards, approvals, RU/UZ localization) and an e-commerce store with SSR/SEO. Backend experience in Go and Python means I design interfaces around real APIs and data.",
   "Frontend-инженер с опытом 3+ года в разработке production веб-приложений на Next.js, React и TypeScript. С нуля построил весь фронтенд SaaS-платформы учёта (финансовые отчёты, дашборды, согласования, локализация RU/UZ) и интернет-магазин с SSR/SEO. Опыт backend на Go и Python помогает проектировать интерфейсы вокруг реальных API и данных.",
   "Next.js, React va TypeScript'da production veb-ilovalar yaratishda 3+ yillik tajribaga ega frontend-muhandis. Hisob-kitob SaaS-platformasining butun frontendini (moliyaviy hisobotlar, dashboardlar, tasdiqlashlar, RU/UZ lokalizatsiya) va SSR/SEO'li internet-doʻkonni noldan yaratdim. Go va Python'dagi backend tajribam interfeyslarni real API va maʼlumotlar atrofida loyihalashga yordam beradi."),
  entries=[
   ("freelance", {}, [
     ("rozi", ["rz_product", "rz_panel", "rz_mobile"], dict(stack="React · TypeScript · Vite · Compose Multiplatform · NestJS · PostgreSQL")),
     ("momento", ["mo_product", "mo_roles"]),
     ("botircollect", ["bc_product", "bc_apps"]),
     ("capibara", ["cb_founder", "cb_site"]),
     ("lemonship", ["ls_founder", "ls_ml", "ls_features", "ls_stack"],
      dict(stack="Next.js 14 · React · TypeScript · Tailwind CSS · Telegram Mini App · Django/DRF")),
     ("sklad", ["sk_product", "sk_fx"], dict(stack="Telegram Mini App · JavaScript · FastAPI · PostgreSQL")),
     ("myfoyda", ["mf_arch", "mf_reports", "mf_ops", "mf_auth"]),
     ("telejkam", ["tj_backend", "tj_ssr"]),
     ("hufari", ["hufari"]),
     ("neurox", ["nx_backend"]),
     ("bots", ["bots"]),
   ]),
   ("itv", dict(role=T("Android Engineer, then Backend Engineer (Go)", "Android-разработчик, затем Backend-инженер (Go)",
                       "Android-dasturchi, keyin Backend-muhandis (Go)"),
                stack="Kotlin · Android · Go · gRPC"), ["ikids_rewrite", "ikids_release", "itv_migration"]),
  ],
  skills=[(L_LANG, "TypeScript, JavaScript, HTML, CSS, SQL, Python, Go, PHP, C++"),
          (L_FRONT, FRONT + ", Vite, Telegram Mini Apps, Sanity.io, Leaflet"),
          (L_UI, T("Figma, component-level design, pixel-perfect responsive layouts, i18n (EN/RU/UZ), dashboards and data reports, SEO (JSON-LD, hreflang), accessibility",
                   "Figma, компонентный дизайн, адаптивная pixel-perfect вёрстка, i18n (EN/RU/UZ), дашборды и отчёты, SEO (JSON-LD, hreflang), доступность",
                   "Figma, komponentli dizayn, moslashuvchan pixel-perfect sahifalash, i18n (EN/RU/UZ), dashboard va hisobotlar, SEO (JSON-LD, hreflang), qulaylik (accessibility)")),
          (L_BACK, "Node.js, NestJS, Express.js, Prisma, FastAPI, Django, Flask, REST, JWT"),
          (L_DB, "PostgreSQL, MongoDB, Redis"),
          (L_OPS, "Docker, Nginx, Linux / VPS, Git / GitHub, CI/CD")]),

 dict(slug="android",
  label=T("Mobile: Kotlin, iOS + Android", "Мобильная: Kotlin, iOS + Android", "Mobil: Kotlin, iOS + Android"),
  desc=T("For Android / mobile vacancies.", "Для Android- и мобильных вакансий.", "Android va mobil vakansiyalar uchun."),
  title=T("Mobile Engineer | Kotlin, Kotlin Multiplatform", "Мобильный инженер | Kotlin, Kotlin Multiplatform", "Mobil muhandis | Kotlin, Kotlin Multiplatform"),
  summary=T(
   "Android engineer (Kotlin) who led a from-scratch Java-to-Kotlin rewrite of iKIDS, the children's app of the iTV.uz streaming platform, and shipped it to an active audience with zero critical bugs and no downtime. Also built the iOS and Android apps of the Rozi real-estate platform from one Kotlin Multiplatform codebase. Comfortable with MVVM, Clean Architecture and Android TV / Leanback, with backend experience in Go, Python and Node.js.",
   "Android-инженер (Kotlin), который руководил переписыванием с нуля детского приложения iKIDS стриминговой платформы iTV.uz с Java на Kotlin и выпустил его для активной аудитории без критических ошибок и простоя. Также сделал приложения для iOS и Android платформы недвижимости Rozi из одной кодовой базы на Kotlin Multiplatform. Уверенно работаю с MVVM, Clean Architecture и Android TV / Leanback; есть опыт backend на Go, Python и Node.js.",
   "iTV.uz striming platformasining bolalar uchun iKIDS ilovasini Java'dan Kotlin'ga noldan qayta yozishga rahbarlik qilgan va uni faol auditoriyaga jiddiy xatolar va uzilishlarsiz chiqargan Android-muhandis (Kotlin). Shuningdek, Rozi koʻchmas mulk platformasining iOS va Android ilovalarini Kotlin Multiplatform'dagi bitta kod bazasidan yaratdim. MVVM, Clean Architecture va Android TV / Leanback bilan erkin ishlayman; Go, Python va Node.js'da backend tajribam bor."),
  entries=[
   ("itv", dict(role=T("Android Engineer, then Backend Engineer (Go)", "Android-разработчик, затем Backend-инженер (Go)",
                       "Android-dasturchi, keyin Backend-muhandis (Go)"),
                stack="Kotlin · Java · Android SDK · MVVM · Clean Architecture · Android TV / Leanback · Go"),
    ["ikids_rewrite", "ikids_release", "ikids_tv", "itv_promo_android", "itv_migration"]),
   ("freelance", {}, [
     ("rozi", ["rz_mobile", "rz_product", "rz_security"], dict(stack="Kotlin Multiplatform · Compose Multiplatform · Ktor · Koin · Coil · Yandex Maps · iOS + Android")),
     ("botircollect", ["bc_apps", "bc_security"], dict(stack="Kotlin · Jetpack Compose · Hilt · Room + SQLCipher · WorkManager · OpenStreetMap")),
     ("android_exp", ["android_concepts"]),
     ("capibara", ["cb_founder"]),
     ("sklad", ["sk_product", "sk_ai"]),
     ("lemonship", ["ls_founder", "ls_parsing", "ls_ml"]),
     ("logit", ["logit_mailer_rearch", "logit_mailer_perf"]),
     ("neurox", ["nx_backend", "nx_rag"]),
     ("myfoyda", ["mf_arch"]),
     ("bots", ["bots"]),
   ]),
  ],
  skills=[(L_LANG, "Kotlin, Java, Go, Python, TypeScript, SQL, C++"),
          (L_ANDROID, ANDROID),
          (L_ARCH, T("MVVM, Clean Architecture, SOLID", "MVVM, Clean Architecture, SOLID", "MVVM, Clean Architecture, SOLID")),
          (L_BACK, "Go, gRPC, NestJS, REST, FastAPI, PostgreSQL, Redis"),
          (L_OPS, "Git / GitHub, Docker, CI/CD, Linux")]),
]

# ─────────────────────────────────────────────────────────────
#  PROJECTS PAGE
# ─────────────────────────────────────────────────────────────
FREELANCE = T("Freelance", "Фриланс", "Frilans")
PROJECTS = [
 dict(id="itv", name="iTV.uz platform services",
  what=T("Backend services of an IPTV & VOD streaming platform with hundreds of thousands of users.",
         "Backend-сервисы IPTV- и VOD-платформы с сотнями тысяч пользователей.",
         "Yuz minglab foydalanuvchiga ega IPTV va VOD striming platformasining backend-servislari."),
  role=E["itv"]["role"], dates=E["itv"]["dates"], stack=E["itv"]["stack"],
  bullets=["itv_migration", "itv_notify", "itv_gateway", "itv_proxy", "itv_stability"]),
 dict(id="ikids", name="iKIDS",
  what=T("Android app for children on the iTV.uz platform.", "Детское Android-приложение платформы iTV.uz.",
         "iTV.uz platformasining bolalar uchun Android-ilovasi."),
  role=T("Lead Android developer", "Ведущий Android-разработчик", "Yetakchi Android-dasturchi"),
  dates=E["itv"]["dates"], stack="Kotlin · Java · MVVM · Clean Architecture · Android TV / Leanback",
  bullets=["ikids_rewrite", "ikids_release", "ikids_tv"]),
 dict(id="rozi", name="Rozi",
  what=T("Platform for renting and buying verified homes and commercial property in Tashkent, plus roommate search. A moderator checks every listing on site, and the agency's operators handle the deals. iOS and Android apps, website and admin panel, all built by me for a client.",
         "Платформа аренды и покупки проверенного жилья и коммерческой недвижимости в Ташкенте и поиска соседа. Каждый объект модератор проверяет на месте, сделки сопровождают операторы агентства. Приложения для iOS и Android, сайт и админ-панель, всё сделано мной для клиента.",
         "Toshkentda tekshirilgan uy-joy va tijorat koʻchmas mulkini ijaraga olish va sotib olish hamda qoʻshni qidirish platformasi. Har bir obyektni moderator joyida tekshiradi, bitimlarni agentlik operatorlari olib boradi. iOS va Android ilovalar, sayt va admin-panel, barchasini mijoz uchun oʻzim yaratdim."),
  role=T("Full-Stack & Mobile Engineer, sole developer", "Full-Stack и мобильный инженер, единственный разработчик", "Full-Stack va mobil muhandis, yagona dasturchi"),
  dates=T("2026 · apps launching Dec 2026", "2026 · приложения выходят в декабре 2026", "2026 · ilovalar 2026-yil dekabrida"),
  stack="Kotlin Multiplatform · Compose Multiplatform · Ktor · Koin · NestJS 11 · TypeScript · Prisma · PostgreSQL 16 · Redis · Zod · React 19 · Vite · Payme · Yandex Maps · Telegram Gateway · Docker · Caddy · SeaweedFS · Cloudflare",
  bullets=["rz_product", "rz_mobile", "rz_api", "rz_panel", "rz_quality", "rz_security"], link="https://rozi.org.uz"),
 dict(id="momento", name="Momento",
  what=T("Event photos found by selfie: a guest takes one selfie in Telegram and gets all their photos, a personal music video and story cards branded for the event. Organizers get videos for social media and a sponsor report the same night. Built with team Flux at the Zero to One hackathon in Tashkent.",
         "Фото с ивента по селфи: гость делает одно селфи в Telegram и получает все свои фото, личный ролик под музыку и карточки для сторис с брендом ивента. Организатор в тот же вечер получает ролики для соцсетей и отчёт для спонсоров. Сделано с командой Flux на хакатоне Zero to One в Ташкенте.",
         "Selfi orqali ivent rasmlari: mehmon Telegram'da bitta selfi qiladi va barcha rasmlarini, shaxsiy musiqali rolik va ivent brendi tushirilgan storis kartochkalarini oladi. Tashkilotchi oʻsha kechaning oʻzida ijtimoiy tarmoqlar uchun roliklar va homiylar uchun hisobot oladi. Toshkentdagi Zero to One hakatonida Flux jamoasi bilan yaratilgan."),
  role=E["momento"]["role"], dates=E["momento"]["dates"],
  stack="Python 3.12 · FastAPI · async SQLAlchemy · InsightFace (SCRFD + ArcFace) · ONNX Runtime · PostgreSQL 16 · pgvector · arq · Redis · SeaweedFS · aiogram 3 · Next.js 15 · TypeScript · OpenCV · ffmpeg · Docker · Caddy",
  bullets=["mo_product", "mo_ml", "mo_roles", "mo_video", "mo_quality"], link="https://usemomento.live"),
 dict(id="botircollect", name="BotirCollect",
  what=T("Field debt-collection platform for banks and microfinance lenders: contracts are imported every night and routed to curators and collectors, who visit debtors with GPS, photo and location proof. Backend, Android app for collectors and a web cabinet for the office, all built by me.",
         "Платформа выездного взыскания долгов для банков и МФО: договоры импортируются каждую ночь и распределяются кураторам и коллекторам, которые выезжают к должникам с GPS, фото- и геоподтверждением. Backend, Android-приложение коллектора и веб-кабинет для офиса, всё сделано мной.",
         "Banklar va MMT'lar uchun qarzni joyida undirish platformasi: shartnomalar har kecha import qilinib, kuratorlar va kollektorlarga taqsimlanadi, ular qarzdorlarga GPS, foto va geo-tasdiq bilan boradi. Backend, kollektorlar uchun Android ilova va ofis uchun veb-kabinet, barchasini oʻzim yaratdim."),
  role=E["botircollect"]["role"], dates=E["botircollect"]["dates"],
  stack="Python 3.13 · Django 5.2 · DRF · Celery · PostgreSQL 16 · Redis · Kotlin · Jetpack Compose · Hilt · Room + SQLCipher · WorkManager · OpenStreetMap · React 19 · TypeScript · Vite · Tailwind · TanStack Query · Docker · Caddy",
  bullets=["bc_product", "bc_backend", "bc_apps", "bc_security"]),
 dict(id="logit-messaging", name="Logit: Telegram messaging engine",
  what=T("Asynchronous microservice for high-load Telegram mass messaging.",
         "Асинхронный микросервис для высоконагруженных Telegram-рассылок.",
         "Yuqori yuklamali Telegram ommaviy xabarlari uchun asinxron mikroservis."),
  role=T("Backend Engineer (Python)", "Backend-инженер (Python)", "Backend-muhandis (Python)"), dates=PRESENT_LOGIT, stack="Python · asyncio · Telethon · Redis · Docker",
  bullets=["logit_mailer_rearch", "logit_mailer_perf", "logit_session", "logit_antiban"]),
 dict(id="logit-cargo", name="Logit: cargo platform",
  what=T("B2B cargo-aggregation SaaS and learning platform for logistics.",
         "B2B SaaS для агрегации грузов и обучающая платформа для логистов.",
         "Logistika uchun B2B yuk agregatsiyasi SaaS'i va oʻquv platformasi."),
  role=T("Backend Engineer (Python)", "Backend-инженер (Python)", "Backend-muhandis (Python)"), dates=PRESENT_LOGIT,
  stack="Python · FastAPI · Django · PostgreSQL · RabbitMQ · DeepSeek · LangChain",
  bullets=["logit_saas", "logit_ai"]),
 dict(id="neurox", name="NeuroX AI",
  what=T("Conversational AI SaaS that automates customer communication.",
         "SaaS разговорного ИИ для автоматизации клиентских коммуникаций.",
         "Mijozlar bilan muloqotni avtomatlashtiruvchi suhbatdosh AI SaaS."),
  role=T("Backend Engineer (Python)", "Backend-инженер (Python)", "Backend-muhandis (Python)"), dates=E["neurox"]["dates"], stack=E["neurox"]["stack"],
  bullets=["nx_backend", "nx_rag", "nx_async", "nx_integr"]),
 dict(id="sklad", name=T("Sklad: warehouse accounting", "Sklad: складской учёт", "Sklad: ombor hisobi"),
  what=T("Telegram Mini App + bot for a plumbing wholesaler: stock, sales, payments, debts, reconciliation, analytics and a voice AI assistant. A real client project, in daily use.",
         "Telegram Mini App + бот для оптовика сантехники: остатки, продажи, оплаты, долги, сверки, аналитика и голосовой AI-помощник. Реальный клиентский проект, используется каждый день.",
         "Santexnika ulgurji savdogari uchun Telegram Mini App + bot: qoldiqlar, sotuvlar, toʻlovlar, qarzlar, inventarizatsiya, analitika va ovozli AI-yordamchi. Haqiqiy mijoz loyihasi, har kuni ishlatiladi."),
  role=E["sklad"]["role"], dates=E["sklad"]["dates"],
  stack="Python · FastAPI · async SQLAlchemy · PostgreSQL · Alembic · aiogram · OpenAI-compatible LLM · Whisper · rapidfuzz · openpyxl · Docker · Caddy",
  bullets=["sk_product", "sk_ledger", "sk_fx", "sk_ai", "sk_quality"]),
 dict(id="lemonship", name="LemonShip",
  what=T("Freight exchange for Uzbekistan and the CIS: a Telegram bot + Mini App that turned ~300 chaotic Telegram cargo groups into one clean feed with price analytics, using my own ML classifier in front of an LLM. My own startup; closed because I ran out of time and funding.",
         "Биржа грузоперевозок для Узбекистана и СНГ: Telegram-бот + Mini App, превращавшие ~300 хаотичных Telegram-групп с грузами в одну чистую ленту с аналитикой цен, с моим собственным ML-классификатором перед LLM. Мой собственный стартап; закрыт из-за нехватки времени и денег.",
         "Oʻzbekiston va MDH uchun yuk tashish birjasi: ~300 tartibsiz Telegram yuk guruhlarini narx analitikali yagona toza lentaga aylantirgan Telegram-bot + Mini App, LLM oldida oʻzimning ML-klassifikatorim bilan. Oʻzimning startapim; vaqt va mablagʻ yetishmagani sabab yopildi."),
  role=E["lemonship"]["role"], dates=E["lemonship"]["dates"],
  stack="Python · Django/DRF · PostgreSQL · Redis · Celery · ClickHouse · MinIO · Telethon · aiogram · DeepSeek · scikit-learn · Next.js 14 · TypeScript · Docker · Nginx · Cloudflare",
  bullets=["ls_founder", "ls_parsing", "ls_ml", "ls_perf", "ls_features", "ls_stack", "ls_money"]),
 dict(id="myfoyda", name="MyFoyda",
  what=T("SaaS management-accounting (FinTech) platform for businesses.",
         "SaaS-платформа управленческого учёта (FinTech) для бизнеса.",
         "Biznes uchun boshqaruv hisobi (FinTech) SaaS-platformasi."),
  role=T("Frontend Engineer", "Frontend-инженер", "Frontend-muhandis"), dates=FREELANCE,
  stack="Next.js · TypeScript · TanStack Query · Tailwind CSS",
  bullets=["mf_arch", "mf_reports", "mf_ops", "mf_auth"]),
 dict(id="capibara", name="Capibara Solutions",
  what=T("My team's software outsourcing studio and its trilingual, fast, SEO-ready website.",
         "Аутсорс-студия разработки моей команды и её трёхъязычный, быстрый, SEO-готовый сайт.",
         "Jamoamning dasturiy autsorsing studiyasi va uning uch tilli, tezkor, SEO'ga tayyor sayti."),
  role=E["capibara"]["role"], dates=E["capibara"]["dates"],
  stack="Python · Flask · Jinja · vanilla JS · CSS · SQLite · Docker · Gunicorn",
  bullets=["cb_founder", "cb_site"], link="https://capibarasolutions.tech"),
 dict(id="telejkam", name="Telejkam",
  what=T("E-commerce platform.", "Интернет-магазин.", "Internet-doʻkon."),
  role=T("Full-Stack Engineer", "Full-Stack-инженер", "Full-Stack muhandis"),
  dates=T("Dec 2023 – Apr 2024", "Дек. 2023 – апр. 2024", "Dekabr 2023 – aprel 2024"),
  stack="Next.js · Tailwind CSS · Express.js · MongoDB", bullets=["tj_backend", "tj_ssr"]),
 dict(id="samaziz", name="Samaziz",
  what=T("Order-management backend and admin panel.", "Backend и админ-панель системы управления заказами.",
         "Buyurtmalarni boshqarish backendi va admin-paneli."),
  role=T("Backend Engineer", "Backend-инженер", "Backend-muhandis"),
  dates=T("Sep 2023 – Jan 2024", "Сент. 2023 – янв. 2024", "Sentabr 2023 – yanvar 2024"),
  stack="Django · FastAPI · PostgreSQL · Docker · Nginx", bullets=["sz_api", "infra"]),
 dict(id="hufari", name="Hufari Travel & ECO Engineering",
  what=T("Travel booking and geo-service interfaces.", "Интерфейсы для бронирования путешествий и гео-сервиса.",
         "Sayohat bron qilish va geo-servis interfeyslari."),
  role=T("Frontend Developer", "Frontend-разработчик", "Frontend-dasturchi"),
  dates=T("Hufari: Jun – Aug 2023", "Hufari: июнь – авг. 2023", "Hufari: iyun – avgust 2023"),
  stack="React · Next.js · Tailwind CSS · Sanity.io · Leaflet", bullets=["hufari"]),
 dict(id="bots", name=T("Telegram bots & automation", "Telegram-боты и автоматизация", "Telegram-botlar va avtomatlashtirish"),
  what=T("Bots, Telegram Web Apps, automation scripts and admin dashboards for clients.",
         "Боты, Telegram Web Apps, скрипты автоматизации и админ-панели для клиентов.",
         "Mijozlar uchun botlar, Telegram Web Apps, avtomatlashtirish skriptlari va admin-panellar."),
  role=T("Full-Stack Developer", "Full-Stack-разработчик", "Full-Stack dasturchi"), dates=FREELANCE,
  stack="Python · Telegram Bot API · Telegram Web Apps · Node.js", bullets=["bots"]),
 dict(id="android", name=T("Android experiments", "Android-эксперименты", "Android tajribalari"),
  what=T("Launcher-like UIs and apps for children and smart devices.",
         "UI в стиле лаунчера и приложения для детей и smart-устройств.",
         "Launcher uslubidagi UI hamda bolalar va smart-qurilmalar uchun ilovalar."),
  role=T("Android Developer", "Android-разработчик", "Android-dasturchi"), dates=T("Personal", "Личный", "Shaxsiy"),
  stack="Kotlin · Android TV / Leanback · Media3 / ExoPlayer · Jetpack Compose", bullets=["android_concepts"]),
]

# ─────────────────────────────────────────────────────────────
#  ABOUT PAGE
# ─────────────────────────────────────────────────────────────
ABOUT_INTRO = T(
 "I'm Humoyun, a software engineer from Tashkent. This page is about who I am outside of work.",
 "Я Хумоюн, software engineer из Ташкента. Здесь о том, кто я вне работы.",
 "Men Humoyun, Toshkentlik dasturiy taʼminot muhandisiman. Bu sahifa ishdan tashqaridagi hayotim haqida.")

# Big-number strip at the top of the About page.
FACTS = [
 (T("130 kg", "130 кг", "130 kg"), T("bench press", "жим лёжа", "bench press")),
 (T("since 5", "с 5 лет", "5 yoshdan"), T("judo and sambo", "дзюдо и самбо", "dzyudo va sambo")),
 (T("4 years", "4 года", "4 yil"), T("to memorize the Qur'an", "чтобы выучить Коран наизусть", "Qurʼonni yod olish uchun")),
 ("3 + 4", T("languages: fluent + learning", "языка: свободно + изучаю", "til: erkin + oʻrganyapman")),
]

# Photos: put files in site-src/photos/ and list them here, e.g.
#   ("judo.jpg", T("Sambo tournament", "Турнир по самбо", "Sambo turniri")),
# Keep each image around 1200 px wide; build.py copies them to site/img/.
# Photos. Just drop image files into site-src/photos/ and run build.py:
#   - a file named me.jpg (or portrait.jpg / avatar.jpg) becomes your portrait;
#   - every other image appears in the About gallery, sorted by file name
#     (name them 1-judo.jpg, 2-gym.jpg ... to control the order).
# Optional captions, keyed by file name:
#   CAPTIONS = {"1-judo.jpg": T("Sambo tournament", "Турнир по самбо", "Sambo turniri")}
PORTRAIT = ""      # leave empty to auto-detect me.jpg / portrait.jpg / avatar.jpg
PHOTOS = []        # leave empty to use every image in photos/
CAPTIONS = {}

ABOUT = [
 (T("Who I am", "Кто я", "Men kimman"), "p", [
   T("I genuinely enjoy networking and meeting new people. I listen carefully, and when I speak I try to be clear and structured.",
     "Мне нравится нетворкинг и знакомство с новыми людьми. Я внимательно слушаю, а когда говорю, стараюсь говорить чётко и по делу.",
     "Networking va yangi odamlar bilan tanishish menga chindan yoqadi. Diqqat bilan tinglayman, gapirganda esa aniq va tartibli gapirishga harakat qilaman."),
   T("Every day I try to become a better version of myself and to be kind to the people around me.",
     "Каждый день стараюсь стать лучшей версией себя и быть добрым к людям вокруг.",
     "Har kuni oʻzimning yaxshiroq versiyamga aylanishga va atrofimdagilarga mehribon boʻlishga harakat qilaman."),
   T("I love hard challenges. That is why Sekiro is one of my favorite games, and life works the same way for me: I like going through the difficult parts and the satisfaction of having made it through.",
     "Люблю сложные испытания. Поэтому одна из моих любимых игр это Sekiro, и в жизни у меня так же: мне нравится проходить через трудное и получать удовольствие от того, что я это прошёл.",
     "Qiyin sinovlarni yaxshi koʻraman. Shuning uchun eng sevimli oʻyinlarimdan biri Sekiro, hayotda ham shunday: qiyinchiliklardan oʻtishni va ularni yengganimdan keladigan zavqni yaxshi koʻraman."),
   T("I really love engineering. Most of all I love building things of my own, from the first idea to a working product.",
     "Я очень люблю инженерию. Больше всего люблю создавать что-то своё, от первой идеи до работающего продукта.",
     "Muhandislikni juda yaxshi koʻraman. Eng yoqtirganim: oʻzimning narsamni birinchi gʻoyadan ishlaydigan mahsulotgacha yaratish."),
   T("In life I want to be independent and not rely on anyone or anything.",
     "В жизни хочу быть независимым и не зависеть ни от кого и ни от чего.",
     "Hayotda mustaqil boʻlishni, hech kimga va hech narsaga qaram boʻlmaslikni xohlayman."),
   T("I love traveling, animals, strategy games and late-night coding sessions.",
     "Люблю путешествовать, люблю животных, стратегии и ночные сессии кодинга.",
     "Sayohat qilishni, hayvonlarni, strategik oʻyinlarni va tungi kod yozish seanslarini yaxshi koʻraman."),
 ]),
 (T("Interests", "Интересы", "Qiziqishlar"), "ul", [
   T("Algorithms and data structures", "Алгоритмы и структуры данных", "Algoritmlar va maʼlumotlar tuzilmalari"),
   T("System design and engineering in general", "Системный дизайн и инженерия в целом", "Tizim dizayni va umuman muhandislik"),
   T("Cloud infrastructure", "Облачная инфраструктура", "Bulutli infratuzilma"),
   T("Machine learning and reinforcement learning", "Машинное обучение и обучение с подкреплением (RL)",
     "Mashinali oʻrganish va mustahkamlovchi oʻrganish (RL)"),
   T("Building my own products and businesses", "Создание своих продуктов и бизнесов", "Oʻz mahsulotlarim va bizneslarimni yaratish"),
 ]),
 (T("Languages", "Языки", "Tillar"), "ul", [
   T("English: fluent (C1, IELTS 7.0: Listening 7.5, Reading 7.0, Writing 6.5, Speaking 6.5)",
     "Английский: свободно (C1, IELTS 7.0: Listening 7.5, Reading 7.0, Writing 6.5, Speaking 6.5)",
     "Ingliz tili: erkin (C1, IELTS 7.0: Listening 7.5, Reading 7.0, Writing 6.5, Speaking 6.5)"),
   T("Russian: fluent", "Русский: свободно", "Rus tili: erkin"),
   T("Uzbek: native", "Узбекский: родной", "Oʻzbek tili: ona tilim"),
   T("Tajik: understand a bit", "Таджикский: немного понимаю", "Tojik tili: biroz tushunaman"),
   T("Turkish: understand a bit", "Турецкий: немного понимаю", "Turk tili: biroz tushunaman"),
   T("Arabic: can read and write", "Арабский: умею читать и писать", "Arab tili: oʻqiy va yoza olaman"),
   T("Korean: currently learning", "Корейский: изучаю", "Koreys tili: oʻrganyapman"),
 ]),
 (T("Sport", "Спорт", "Sport"), "ul", [
   T("Judo and sambo since I was 5, sambo at a professional level.",
     "Дзюдо и самбо с 5 лет, в самбо на профессиональном уровне.",
     "5 yoshimdan dzyudo va sambo bilan shugʻullanaman, sambo boʻyicha professional darajada."),
   T("Regular in the gym. Bench press: 130 kg.",
     "Регулярно тренируюсь в зале. Жим лёжа: 130 кг.",
     "Muntazam sport zalida shugʻullanaman. Bench press: 130 kg."),
 ]),
 (T("Faith", "Вера", "Eʼtiqod"), "p", [
   T("I memorized the entire Qur'an in 4 years. I am a hafiz.",
     "Выучил наизусть весь Коран за 4 года. Я хафиз.",
     "Qurʼoni Karimni 4 yilda toʻliq yod oldim. Men hofizman."),
 ]),
 (T("How I work", "Как я работаю", "Qanday ishlayman"), "ul", [
   T("Fast learner with strong curiosity", "Быстро учусь, сильное любопытство", "Tez oʻrganaman, qiziquvchanligim kuchli"),
   T("High initiative and a startup mindset", "Высокая инициативность и startup mindset", "Yuqori tashabbuskorlik va startap tafakkuri"),
   T("Problem-solving oriented; able to work independently and own decisions end to end",
     "Ориентирован на решение проблем; умею работать самостоятельно и отвечать за решения от начала до конца",
     "Muammolarni hal qilishga yoʻnaltirilganman; mustaqil ishlay olaman va qarorlar uchun boshidan oxirigacha javob beraman"),
   T("Comfortable with unclear requirements: I break tasks down, gather context and propose solutions",
     "Спокойно работаю с нечёткими требованиями: декомпозирую задачи, собираю контекст и предлагаю решения",
     "Noaniq talablar bilan bemalol ishlayman: vazifalarni boʻlaklayman, kontekst yigʻaman va yechim taklif qilaman"),
   T("Technically adaptable: backend, frontend and Android", "Техническая адаптивность: backend, frontend и Android",
     "Texnik moslashuvchanlik: backend, frontend va Android"),
   T("Cross-domain thinking: tech + business + UX", "Кросс-доменное мышление: технологии + бизнес + UX",
     "Sohalararo fikrlash: texnologiya + biznes + UX"),
   T("Polite and respectful; I value clarity and transparency", "Вежлив и уважителен; ценю ясность и прозрачность",
     "Xushmuomala va hurmatliman; aniqlik va shaffoflikni qadrlayman"),
 ]),
 (T("How I learn", "Как я учусь", "Qanday oʻrganaman"), "p", [
   T("I adapt to new environments very quickly and learn fast. I'm ready to pick up any skill a job needs, and I genuinely love learning new things.",
     "Я очень быстро адаптируюсь к новой среде и быстро учусь. Готов освоить любой навык, который нужен для работы, и по-настоящему люблю изучать новое.",
     "Yangi muhitga juda tez moslashaman va tez oʻrganaman. Ish uchun kerak boʻlgan har qanday koʻnikmani oʻzlashtirishga tayyorman va yangi narsalarni oʻrganishni chin dildan yaxshi koʻraman."),
   T("I always learn from the best people in the field. My mentor and biggest inspiration is [[Enver Menadjiev|https://www.linkedin.com/in/enver-menadjiev/]].",
     "Я всегда учусь у лучших специалистов. Мой ментор и главный источник вдохновения: [[Энвер Менаджиев|https://www.linkedin.com/in/enver-menadjiev/]].",
     "Men doim sohaning eng yaxshi mutaxassislaridan oʻrganaman. Mentorim va eng katta ilhom manbaim: [[Enver Menadjiev|https://www.linkedin.com/in/enver-menadjiev/]]."),
 ]),
 (T("What I bring", "Что я даю команде", "Jamoaga nima beraman"), "ul", [
   T("Trust: people can rely on me", "Доверие: на меня можно положиться", "Ishonch: menga tayansa boʻladi"),
   T("Ownership: I often take full responsibility for the outcome, not just my part",
     "Ответственность: я часто беру на себя полную ответственность за результат, а не только за свою часть",
     "Masʼuliyat: koʻpincha faqat oʻz qismim uchun emas, butun natija uchun toʻliq masʼuliyatni oʻz zimmamga olaman"),
   T("Real freelance clients and shipped products", "Реальные клиенты на фрилансе и запущенные продукты",
     "Haqiqiy frilans mijozlar va ishga tushirilgan mahsulotlar"),
   T("Production backend systems", "Production backend-системы", "Production backend-tizimlar"),
   T("AI infrastructure: RAG, vector search", "AI-инфраструктура: RAG, векторный поиск", "AI-infratuzilma: RAG, vektor qidiruv"),
   T("CRM integrations", "CRM-интеграции", "CRM-integratsiyalar"),
   T("Docker and DevOps", "Docker и DevOps", "Docker va DevOps"),
   T("Full-stack collaboration", "Full-stack взаимодействие", "Full-stack hamkorlik"),
   T("SaaS architecture", "SaaS-архитектура", "SaaS-arxitektura"),
   T("Android + backend versatility", "Android + backend в одном человеке", "Android + backend universalligi"),
   T("Strong technical ambition", "Сильные технические амбиции", "Kuchli texnik ambitsiyalar"),
 ]),
 (None, "quote", [
   T("With great responsibility comes great power.", "С большой ответственностью приходит большая сила.",
     "Katta masʼuliyat bilan katta kuch keladi."),
   T("An idea I live by, from Mark Manson's The Subtle Art of Not Giving a F*ck",
     "Идея, по которой я живу, из книги Марка Мэнсона «Тонкое искусство пофигизма»",
     "Mark Mensonning «The Subtle Art of Not Giving a F*ck» kitobidan olgan, hayotimga asos qilgan gʻoyam"),
 ]),
 (T("Ideas I'm exploring", "Идеи, над которыми думаю", "Ustida oʻylayotgan gʻoyalarim"), "ul", [
   T("SaaS platform architecture", "Архитектура SaaS-платформ", "SaaS-platformalar arxitekturasi"),
   T("Consulting and agency work", "Консалтинг и агентская модель", "Konsalting va agentlik modeli"),
   T("A discount and fuel-card platform", "Платформа скидок и топливных карт", "Chegirmalar va yoqilgʻi kartalari platformasi"),
   T("Consulting for international students", "Консалтинг для иностранных студентов", "Xorijiy talabalar uchun konsalting"),
   T("UX for non-technical users", "UX для нетехнических пользователей", "Texnik boʻlmagan foydalanuvchilar uchun UX"),
   T("Performance-first portfolio architecture (like this site)", "Performance-first архитектура портфолио (как этот сайт)",
     "Performance-first portfolio arxitekturasi (xuddi shu sayt kabi)"),
   T("EcoFold LT, an ergonomic hardware product concept", "EcoFold LT: концепт эргономичного устройства",
     "EcoFold LT: ergonomik qurilma konsepsiyasi"),
 ]),
]

# Everything I know and have worked with (home page). Edit freely.
TECH = [
 (T("Languages", "Языки", "Tillar"), "Go, Python, Kotlin, Java, TypeScript, JavaScript, SQL, C++, PHP, HTML, CSS"),
 (T("Backend", "Backend", "Backend"), "FastAPI, Django, Django REST Framework, Flask, Gin, Node.js, NestJS, Express.js, Prisma, Zod, REST, gRPC, JWT"),
 (T("Async and queues", "Асинхронность и очереди", "Asinxronlik va navbatlar"),
  "asyncio, Celery, Celery Beat, RabbitMQ, Redis, background workers, outbox pattern"),
 (T("Databases and storage", "Базы данных и хранилища", "Maʼlumotlar bazalari va omborlar"),
  "PostgreSQL, SQLAlchemy (async), Alembic, ClickHouse, pgvector, MongoDB, Redis, SQLite, MinIO (S3)"),
 (T("AI and ML", "AI и ML", "AI va ML"),
  "scikit-learn (TF-IDF, logistic regression), RAG, vector search, LangChain, DeepSeek, OpenAI-compatible APIs, LLM tool calling, Whisper, rapidfuzz"),
 (T("Frontend", "Frontend", "Frontend"),
  "Next.js (App Router, SSR), React, Vite, TanStack Query, Redux, Tailwind CSS, Framer Motion, Sanity.io, Leaflet, Jinja, vanilla JS"),
 (T("Mobile", "Мобильная разработка", "Mobil ishlab chiqish"),
  "Kotlin Multiplatform, Compose Multiplatform (iOS + Android), Ktor, Koin, Coil, Android SDK, Coroutines, StateFlow / LiveData, MVVM, Clean Architecture, Room, SharedPreferences, Retrofit / OkHttp, RecyclerView, ConstraintLayout, Media3 / ExoPlayer, Android TV / Leanback, Jetpack Compose (basics)"),
 (T("Telegram", "Telegram", "Telegram"), "Bot API, aiogram, Telethon, Mini Apps (Web Apps)"),
 (T("DevOps", "DevOps", "DevOps"),
  "Docker, Docker Compose, Nginx, Caddy, Cloudflare, SeaweedFS (S3), Certbot, Gunicorn, Uvicorn, Linux / WSL, VPS, CI/CD, Git / GitHub, Sentry"),
 (T("Testing", "Тестирование", "Testlash"), "pytest, end-to-end API tests, unit and integration tests, UI screenshot tours, CI quality gates"),
 (T("Integrations", "Интеграции", "Integratsiyalar"), "Payme, Yandex Maps, Telegram Gateway, Cloudflare Turnstile, AmoCRM, Instagram API, payment gateways, 1C, Excel (openpyxl)"),
 (T("Architecture", "Архитектура", "Arxitektura"),
  T("Microservices, high-load systems, system design, SOLID, Clean Architecture",
    "Микросервисы, высоконагруженные системы, системный дизайн, SOLID, Clean Architecture",
    "Mikroservislar, yuqori yuklamali tizimlar, tizim dizayni, SOLID, Clean Architecture")),
 (T("Design", "Дизайн", "Dizayn"), "Figma"),
]

# Short engineering principles, each backed by real work (home page).
PRINCIPLES = [
 (T("Use the simplest tool that works.", "Бери самый простой инструмент, который решает задачу.",
    "Vazifani hal qiladigan eng oddiy vositani tanla."),
  T("In [[LemonShip|#lemonship]], my freight-exchange startup, a logistic-regression model of a few megabytes screens ~25,000 messages per hour before an expensive LLM sees any of them.",
    "В [[LemonShip|#lemonship]], моём стартапе-бирже грузоперевозок, модель логистической регрессии размером в несколько мегабайт отсеивает ~25 000 сообщений в час ещё до того, как их увидит дорогая LLM.",
    "Yuk birjasi startapim [[LemonShip|#lemonship]]'da bir necha megabaytlik logistik regressiya modeli soatiga ~25 000 xabarni qimmat LLM koʻrishidan oldin saralaydi.")),
 (T("Don't store what you can compute.", "Не храни то, что можно вычислить.", "Hisoblab boʻladigan narsani saqlama."),
  T("In [[Sklad|#sklad]], a warehouse app for a wholesale business, stock and customer debts are derived from documents, so they cannot drift and history comes for free.",
    "В [[Sklad|#sklad]], складском приложении для оптового бизнеса, остатки и долги вычисляются из документов, поэтому не расходятся, а история получается бесплатно.",
    "Ulgurji biznes uchun ombor ilovasi [[Sklad|#sklad]]'da qoldiq va qarzlar hujjatlardan hisoblanadi, shuning uchun chalkashmaydi va tarix oʻz-oʻzidan paydo boʻladi.")),
 (T("Measure first, then optimize.", "Сначала измерь, потом оптимизируй.", "Avval oʻlcha, keyin optimallashtir."),
  T("After finding the real bottleneck, analytics in [[LemonShip|#lemonship]] went from 10-15 s to 59 ms, and the [[Logit messaging service|#logit-messaging]] went from ~4.5 GB to ~300 MB of memory.",
    "Найдя настоящее узкое место, я ускорил аналитику в [[LemonShip|#lemonship]] с 10-15 с до 59 мс, а [[сервис рассылок Logit|#logit-messaging]] сократил по памяти с ~4,5 ГБ до ~300 МБ.",
    "Haqiqiy tor joyni topib, [[LemonShip|#lemonship]] analitikasini 10-15 s dan 59 ms gacha tezlashtirdim, [[Logit xabar servisi|#logit-messaging]] xotirasini esa ~4,5 GB dan ~300 MB gacha kamaytirdim.")),
 (T("Never break the user.", "Никогда не ломай пользователю работу.", "Foydalanuvchining ishini hech qachon buzma."),
  T("100% of live traffic in [[Logit|#logit-messaging]] moved to a new service with no interruption, and the [[iKIDS|#ikids]] Android app was rewritten and shipped with zero critical bugs.",
    "100% боевого трафика в [[Logit|#logit-messaging]] переехало на новый сервис без перерыва, а Android-приложение [[iKIDS|#ikids]] переписано и выпущено без единой критической ошибки.",
    "[[Logit|#logit-messaging]]'da jonli trafikning 100% i yangi servisga uzilishsiz koʻchirildi, [[iKIDS|#ikids]] Android-ilovasi esa qayta yozilib, birorta jiddiy xatosiz chiqarildi.")),
 (T("Make the safe way the default.", "Безопасный путь должен быть путём по умолчанию.", "Xavfsiz yoʻl standart yoʻl boʻlsin."),
  T("In [[Rozi|#rozi]], a real-estate platform, a cash payment needs two staff members: one records it, another confirms it. Private documents open only through signed links, and photo location data is removed on upload.",
    "В [[Rozi|#rozi]], платформе недвижимости, наличную оплату проводят два сотрудника: один принимает, другой подтверждает. Приватные документы открываются только по подписанным ссылкам, а геоданные из фото удаляются при загрузке.",
    "Koʻchmas mulk platformasi [[Rozi|#rozi]]'da naqd toʻlovni ikki xodim rasmiylashtiradi: biri qabul qiladi, ikkinchisi tasdiqlaydi. Maxfiy hujjatlar faqat imzolangan havolalar orqali ochiladi, rasmlardagi joylashuv maʼlumotlari esa yuklashda oʻchiriladi.")),
 (T("Let AI suggest, let code decide.", "ИИ предлагает, решает код.", "AI taklif qiladi, kod hal qiladi."),
  T("The voice assistant in [[Sklad|#sklad]] can only act through the app's own API and validation, and it asks before changing anything.",
    "Голосовой помощник в [[Sklad|#sklad]] действует только через API и проверки самого приложения и спрашивает подтверждение перед любым изменением.",
    "[[Sklad|#sklad]]'dagi ovozli yordamchi faqat ilovaning oʻz API'si va tekshiruvlari orqali ishlaydi va har qanday oʻzgarishdan oldin soʻraydi.")),
]

# ── SEO ───────────────────────────────────────────────────────
# The public address of this site, no trailing slash. Change it when you buy a domain.
SITE_URL = "https://humoyunxujaev.github.io"
# Other spellings people may type into Google / Yandex.
NAME_VARIANTS = ["Humoyun Hujaev", "Humoyun Xujaev", "Humoyun Hujayev", "Humoyun Khujaev",
                 "Хумоюн Хужаев", "Хумоюн Худжаев", "Humoyun Xoʻjayev"]
ALSO_KNOWN = T("Also written as", "Также пишется как", "Shuningdek yoziladi")