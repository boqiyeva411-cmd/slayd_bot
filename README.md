## 1. Loyiha haqida

Ushbu loyiha Telegram orqali avtomatik taqdimot yaratadigan AI botdir.
Bot foydalanuvchidan taqdimot mavzusini qabul qiladi.
Foydalanuvchi slaydlar sonini 5 dan 20 gacha tanlaydi.
Foydalanuvchi uch xil dizayn uslubidan birini tanlaydi.
AI modeli mavzu asosida professional slayd mazmunini generatsiya qiladi.
Generatsiya qilingan mazmun JSON formatida qaytariladi.
Python-PPTX orqali mazmun PowerPoint fayliga aylantiriladi.
Tayyor `.pptx` fayl Telegram orqali foydalanuvchiga yuboriladi.
Loyiha asinxron arxitektura asosida qurilgan.
Telegram interfeysi uchun Aiogram 3 ishlatiladi.
Ma'lumotlarni saqlash uchun SQLAlchemy ishlatiladi.
Majburiy kanal obunasini tekshirish mexanizmi mavjud.
Foydalanuvchi interfeysi o'zbek, ingliz va rus tillarini qo'llab-quvvatlaydi.
Administrator uchun alohida boshqaruv paneli mavjud.
Admin statistikani ko'rishi mumkin.
Admin foydalanuvchilarga broadcast yuborishi mumkin.
Admin majburiy kanallarni qo'shishi va o'chirishi mumkin.
Loyiha keyinchalik monetizatsiya va subscription tizimi bilan kengaytirilishi mumkin.

## 2. Asosiy imkoniyatlar

Telegram bot orqali AI taqdimot yaratish.
Mavzuni tabiiy tilda qabul qilish.
5-20 slayd oralig'ida taqdimot yaratish.
Minimal dizaynni tanlash.
Dark dizaynni tanlash.
Business dizaynni tanlash.
AI yordamida slayd sarlavhalarini yaratish.
AI yordamida bullet pointlarni yaratish.
PowerPoint formatida fayl generatsiya qilish.
Tayyor faylni Telegram orqali yuborish.
Foydalanuvchi tilini saqlash.
Majburiy kanal obunasini tekshirish.
Admin panel.
Foydalanuvchilar soni statistikasi.
Broadcast yuborish.
Majburiy kanallarni boshqarish.
Xatoliklarni logging orqali qayd qilish.
FSM yordamida ko'p bosqichli dialogni boshqarish.
Vaqtinchalik fayllarni yuborilgandan keyin o'chirish.

## 3. Ishlash prinsipi

Foydalanuvchi `/start` buyrug'ini yuboradi.
Bot foydalanuvchini bazaga qo'shadi.
Bot majburiy kanallar mavjudligini tekshiradi.
Agar kanallar mavjud bo'lsa, obuna holati tekshiriladi.
Obuna mavjud bo'lmasa, kanal havolalari ko'rsatiladi.
Foydalanuvchi obunani tasdiqlash tugmasini bosadi.
Obuna tasdiqlansa, til tanlash oynasi chiqadi.
Foydalanuvchi tilni tanlaydi.
Bot asosiy menyuni ko'rsatadi.
Foydalanuvchi AI taqdimot yaratishni tanlaydi.
Bot mavzuni so'raydi.
Foydalanuvchi mavzuni yuboradi.
Bot slaydlar sonini so'raydi.
Foydalanuvchi 5-20 oralig'ida son kiritadi.
Bot dizayn uslubini ko'rsatadi.
Foydalanuvchi dizaynni tanlaydi.
Bot AI modeliga prompt yuboradi.
AI slaydlar strukturasini JSON sifatida qaytaradi.
Bot JSON ma'lumotlarini tekshiradi.
PowerPoint generator yangi prezentatsiya yaratadi.
Har bir slaydga fon, sarlavha va bulletlar joylashtiriladi.
Fayl vaqtinchalik storage katalogiga saqlanadi.
Telegram orqali fayl foydalanuvchiga yuboriladi.
Fayl yuborilgandan keyin diskdan o'chiriladi.
FSM holati tozalanadi.

## 4. Texnologiyalar

Python 3 ishlatiladi.
Aiogram 3 Telegram bot framework sifatida ishlatiladi.
SQLAlchemy 2 ORM va database layer sifatida ishlatiladi.
Async database engine ishlatiladi.
SQLite yoki PostgreSQL kabi mos database backend ishlatilishi mumkin.
Python-Dotenv environment konfiguratsiyasi uchun ishlatiladi.
Python-PPTX PowerPoint yaratish uchun ishlatiladi.
Google Gemini API AI generatsiya uchun ishlatiladi.
Asyncio asinxron bajarilish uchun ishlatiladi.
UUID fayl nomlarini unikallashtirish uchun ishlatiladi.
Logging diagnostika uchun ishlatiladi.

## 5. Papkalar tuzilishi

`slayd_bot/` asosiy loyiha katalogidir.
`bot.py` botni ishga tushiruvchi entry point hisoblanadi.
`config.py` environment konfiguratsiyasini boshqaradi.
`requirments.txt` Python dependency ro'yxatini saqlaydi.
`README.md` loyiha hujjatlarini saqlaydi.
`handlers/` Telegram event handlerlarini saqlaydi.
`handlers/start.py` start va til tanlash oqimini boshqaradi.
`handlers/menu.py` asosiy menyuni boshqaradi.
`handlers/presentation.py` taqdimot yaratish dialogini boshqaradi.
`handlers/admin.py` administrator funksiyalarini boshqaradi.
`services/` biznes logikasini saqlaydi.
`services/ai.py` AI generatsiya funksiyalarini saqlaydi.
`services/pptx_builder.py` PowerPoint yaratishni boshqaradi.
`services/subscription.py` kanal obunasini tekshiradi.
`database/` database layer hisoblanadi.
`database/db.py` database query va sessionlarni boshqaradi.
`database/models.py` ORM modellarini saqlaydi.
`locales/` tarjima fayllarini saqlaydi.
`storage/` vaqtinchalik PowerPoint fayllari uchun ishlatiladi.

## 6. Environment konfiguratsiyasi

Loyiha root katalogida `.env` fayli yaratiladi.
`.env` fayli secret qiymatlarni source code'dan ajratadi.
`BOT_TOKEN` Telegram bot tokenini bildiradi.
`GEMINI_API_KEY` Gemini API kalitini bildiradi.
`DATABASE_URL` database connection stringini bildiradi.
`REQUIRED_CHANNELS` majburiy Telegram kanallarini bildiradi.
Admin ID lar uchun konfiguratsiya kengaytirilishi mumkin.
Secret qiymatlarni Git repository'ga yuklamaslik kerak.
`.env` faylini `.gitignore` ichiga qo'shish tavsiya qilinadi.

## 7. O'rnatish

Python 3.11 yoki undan yuqori versiyani o'rnatish tavsiya qilinadi.
Repository loyihasi lokal kompyuterga yuklab olinadi.
Loyiha katalogiga o'tiladi.
Virtual environment yaratish tavsiya qilinadi.
Virtual environment aktivlashtiriladi.
Dependency fayli orqali paketlar o'rnatiladi.
`pip install -r requirments.txt` buyrug'idan foydalaniladi.
`.env` fayli yaratiladi.
Telegram BotFather orqali bot token olinadi.
Gemini API uchun API key olinadi.
Database connection sozlanadi.
Majburiy kanallar kerak bo'lsa ko'rsatiladi.
Bot Telegram kanalida kerakli administrator huquqlariga ega bo'lishi kerak.
Keyin `python bot.py` orqali bot ishga tushiriladi.

## 8. `.env` namunasi

`BOT_TOKEN=YOUR_TELEGRAM_BOT_TOKEN`
`GEMINI_API_KEY=YOUR_GEMINI_API_KEY`
`DATABASE_URL=YOUR_DATABASE_CONNECTION_STRING`
`REQUIRED_CHANNELS=@channel_one,@channel_two`
Production muhitida haqiqiy secret qiymatlar ishlatiladi.
Development muhitida alohida credentiallardan foydalanish tavsiya qilinadi.
API keylarni loglarga chiqarish mumkin emas.
Bot tokenini boshqa foydalanuvchilarga yubormaslik kerak.

## 9. Telegram komandalar

`/start` foydalanuvchini bot bilan tanishtiradi.
`/menu` asosiy menyuni ochadi.
`/admin` administrator panelini ochadi.
`/start` orqali yangi foydalanuvchi database'ga yoziladi.
`/menu` ishlashi uchun kanal obunasi talab qilinadi.
`/admin` faqat administrator IDlariga ruxsat beradi.

## 10. Foydalanuvchi oqimi

Birinchi qadamda foydalanuvchi `/start` yuboradi.
Ikkinchi qadamda majburiy obuna tekshiriladi.
Uchinchi qadamda foydalanuvchi til tanlaydi.
To'rtinchi qadamda asosiy menyu ochiladi.
Beshinchi qadamda AI taqdimot yaratish tanlanadi.
Oltinchi qadamda mavzu olinadi.
Yettinchi qadamda slaydlar soni olinadi.
Sakkizinchi qadamda dizayn tanlanadi.
To'qqizinchi qadamda AI kontent yaratadi.
O'ninchi qadamda PPTX fayl yaratiladi.
O'n birinchi qadamda fayl Telegramga yuboriladi.
O'n ikkinchi qadamda vaqtinchalik fayl o'chiriladi.

## 11. FSM

FSM foydalanuvchining dialogdagi joriy bosqichini saqlaydi.
`waiting_topic` mavzu kutilayotgan holatdir.
`waiting_slide_count` slaydlar soni kutilayotgan holatdir.
`waiting_design` dizayn tanlanayotgan holatdir.
State ma'lumotlari vaqtinchalik `topic` qiymatini saqlaydi.
State ma'lumotlari `slide_count` qiymatini saqlaydi.
State ma'lumotlari `design` qiymatini saqlaydi.
Generatsiya yakunlangach state tozalanadi.
Noto'g'ri input bo'lsa foydalanuvchi shu state'da qoladi.
Bu yondashuv dialogni tartibli boshqarishga yordam beradi.

## 12. AI qatlami

AI qatlami `services/ai.py` faylida joylashgan.
Gemini client API key orqali yaratiladi.
Prompt professional taqdimot strukturasini talab qiladi.
Birinchi slayd title va subtitle mazmuniga mo'ljallangan.
Oxirgi slayd xulosa yoki rahmat mazmuniga mo'ljallangan.
Har bir slaydda title bo'lishi kerak.
Har bir slaydda 3-5 ta qisqa bullet bo'lishi kerak.
AI javobi JSON formatida talab qilinadi.
`response_mime_type` JSON javobni olish uchun ishlatiladi.
JSON `slides` property sini o'z ichiga olishi kerak.
JSON noto'g'ri bo'lsa xatolik qaytariladi.
AI xatolari logging orqali qayd qilinadi.
Model nomi deployment vaqtida amaldagi Gemini modeliga moslanishi kerak.
AI promptini keyinchalik mavzuga qarab optimallashtirish mumkin.

## 13. PPTX generator

PPTX builder `services/pptx_builder.py` ichida joylashgan.
`Presentation()` yangi PowerPoint faylini yaratadi.
Slayd o'lchami 16:9 formatga o'rnatilgan.
Blank layout ishlatiladi.
Fon rangi dizaynga qarab belgilanadi.
Title textbox yuqori qismga joylashtiriladi.
Bullet textbox markaziy kontent qismiga joylashtiriladi.
Title font size 36 point qilib beriladi.
Bullet font size 20 point qilib beriladi.
Text wrapping yoqilgan.
Har bir bullet alohida paragraph sifatida qo'shiladi.
Fayl nomi user ID va UUID asosida yaratiladi.
Bu nomlar to'qnashuv ehtimolini kamaytiradi.
Storage katalogi mavjud bo'lmasa avtomatik yaratiladi.

## 14. Dizaynlar

Minimal dizayn oq fonni ishlatadi.
Minimal dizayn to'q rangli title ishlatadi.
Minimal dizayn kulrang body text ishlatadi.
Dark dizayn to'q fonni ishlatadi.
Dark dizayn oq title ishlatadi.
Dark dizayn och kulrang body text ishlatadi.
Business dizayn och ko'k-kulrang fonni ishlatadi.
Business dizayn to'q ko'k title ishlatadi.
Business dizayn neytral body text ishlatadi.
Yangi dizayn qo'shish uchun `DESIGN_COLORS` kengaytiriladi.
Yangi dizayn uchun handler keyboard ham yangilanadi.
Kelajakda rasmlar, ikonlar va grafik elementlar qo'shilishi mumkin.

## 15. Database

Database ORM uchun SQLAlchemy ishlatiladi.
`User` jadvali Telegram foydalanuvchilarini saqlaydi.
`User.telegram_id` unique identifikator hisoblanadi.
`User.username` Telegram username'ni saqlaydi.
`User.language` tanlangan tilni saqlaydi.
`User.created_at` foydalanuvchi yaratilgan vaqtni saqlaydi.
`RequiredChannel` jadvali majburiy kanallarni saqlaydi.
`RequiredChannel.username` unique qiymat hisoblanadi.
`RequiredChannel.added_at` kanal qo'shilgan vaqtni saqlaydi.
Database initialization startup vaqtida bajariladi.
`Base.metadata.create_all` jadvallarni yaratadi.
Async session orqali database operatsiyalari bajariladi.

## 16. Subscription

Majburiy kanal ro'yxati database'dan olinadi.
Har bir kanal uchun Telegram membership tekshiriladi.
`member` status ruxsat etilgan status hisoblanadi.
`administrator` status ruxsat etilgan status hisoblanadi.
`creator` status ruxsat etilgan status hisoblanadi.
Noto'g'ri kanal yoki permission xatosida tekshiruv muvaffaqiyatsiz hisoblanadi.
Foydalanuvchiga kanal havolalari inline keyboard orqali beriladi.
Tekshirish tugmasi subscription callbackini ishga tushiradi.
Bot tekshirishi uchun kanalga kerakli huquqlar berilishi kerak.
Kanal username odatda `@channel_name` shaklida saqlanadi.

## 17. Admin panel

Admin panel `/admin` komandasi orqali ochiladi.
Admin ID `config.admin_ids` orqali tekshiriladi.
Statistika bo'limi jami foydalanuvchilarni ko'rsatadi.
Broadcast bo'limi barcha foydalanuvchilarga xabar yuboradi.
Kanallar bo'limi majburiy kanallarni boshqaradi.
Yangi kanal qo'shish username orqali bajariladi.
Kanal username `@` belgisi bilan boshlanishi kerak.
Mavjud kanal qayta qo'shilsa duplicate yozuv yaratilmaydi.
Kanal o'chirilishi username asosida bajariladi.
Admin callbacklari uchun authorization tekshiruvi mavjud.
Broadcast jarayonida muvaffaqiyatli yuborilganlar sanaladi.
Yuborilmagan foydalanuvchilar ham alohida sanaladi.
Telegram flood limitini hisobga olish uchun kichik delay ishlatiladi.

## 18. Lokalizatsiya

Loyiha uchta tilni nazarda tutadi.
O'zbek tili `uz` kodi bilan belgilanadi.
Ingliz tili `en` kodi bilan belgilanadi.
Rus tili `ru` kodi bilan belgilanadi.
Tarjima fayllari JSON formatida saqlanadi.
`locales/uz.json` o'zbekcha matnlarni saqlaydi.
`locales/en.json` inglizcha matnlarni saqlaydi.
`locales/ru.json` ruscha matnlarni saqlaydi.
Foydalanuvchi tanlagan til database'da saqlanadi.
Yangi til qo'shish uchun locale fayli va keyboard yangilanadi.
Ideal arxitekturaga ko'ra barcha UI matnlari locale layer orqali olinishi kerak.

## 19. Xatolarni boshqarish

AI generatsiyasi exception bilan o'ralgan.
JSON parsing xatosi alohida aniqlanadi.
AI response bo'sh bo'lsa xatolik chiqariladi.
`slides` property bo'lmasa validation xatosi yuz beradi.
PPTX yaratishdagi exception yuqori qatlamga uzatiladi.
Handler foydalanuvchiga umumiy xatolik xabarini ko'rsatadi.
Texnik exception tafsilotlari loggingda saqlanadi.
Secret ma'lumotlarni exception loglariga chiqarishdan saqlanish kerak.
Production uchun structured logging qo'shish tavsiya qilinadi.

## 20. Logging

Python `logging` moduli ishlatiladi.
Bot startup vaqtida INFO level yoqiladi.
Presentation handler alohida logger ishlatadi.
AI service exceptionlarni log qiladi.
Admin broadcastdagi muammolarni ham log qilish mumkin.
Production muhitida rotating file handler foydali bo'lishi mumkin.
Loglarda Telegram tokenlarini saqlamaslik kerak.
Loglarda Gemini API keylarini saqlamaslik kerak.
User ID zarur bo'lsa diagnostika uchun ishlatilishi mumkin.
Monitoring uchun Sentry kabi tizim keyinchalik integratsiya qilinishi mumkin.

## 21. Xavfsizlik

`.env` fayli Git repository'ga yuborilmasligi kerak.
Telegram bot tokeni maxfiy saqlanishi kerak.
Gemini API key maxfiy saqlanishi kerak.
Admin authorization har bir admin handlerida tekshiriladi.
Foydalanuvchi inputi uzunligi va formatini cheklash tavsiya qilinadi.
AI outputi schema validationdan o'tkazilishi kerak.
Fayl nomlarini user inputidan to'g'ridan-to'g'ri yaratmaslik kerak.
Temporary storage katalogiga permission nazorati qo'yilishi kerak.
Production serverda database credentiallari xavfsiz secret managerda saqlanishi mumkin.
Dependency versiyalarini muntazam yangilash kerak.

## 22. Ishlash samaradorligi

Bot async architecture asosida ishlaydi.
Telegram API chaqiruvlari asynchronous bajariladi.
Database sessionlari async ishlaydi.
AI API chaqiruvi async client orqali bajariladi.
PPTX yaratish CPU-bound operatsiyaga yaqin bo'lishi mumkin.
Katta yuklamada background worker arxitekturasi kerak bo'lishi mumkin.
Broadcast uchun batching va rate limiting yaxshilanishi mumkin.
Katta foydalanuvchi bazasida barcha IDlarni bir vaqtning o'zida RAMga yuklamaslik tavsiya qilinadi.
Productionda Redis FSM storage sifatida ishlatilishi mumkin.
Queue sifatida Celery yoki boshqa worker tizimi ishlatilishi mumkin.

## 23. Monetizatsiya

Loyihaga bepul va pullik tariflar qo'shish mumkin.
Free foydalanuvchiga kunlik limit berish mumkin.
Premium foydalanuvchiga ko'proq slayd berish mumkin.
Premium dizaynlar alohida sotilishi mumkin.
PDF export premium funksiya bo'lishi mumkin.
Rasm va grafik qo'shish premium funksiya bo'lishi mumkin.
Brend watermarkini faqat bepul tarifga qo'yish mumkin.
Subscription muddati database'da saqlanishi kerak.
Payment provider integratsiyasi alohida service layer orqali bajarilishi kerak.
Monetizatsiya biznes qoidalari handler ichiga qattiq yozilmasligi kerak.

## 24. Kengaytirish g'oyalari

Taqdimotga AI-generated images qo'shish.
Internetdan avtomatik rasmlar izlash.
Chart va diagrammalar yaratish.
Speaker notes yaratish.
PDF export qo'shish.
PPTX template upload qilish.
Company branding qo'shish.
Logo joylashtirish.
Custom color palette qo'shish.
Custom font tanlash.
Slide transition konfiguratsiyasi.
Foydalanuvchiga mavjud taqdimotni tahrirlash imkonini berish.
Tayyor taqdimotni qayta generatsiya qilish.
Bitta slaydni alohida regeneratsiya qilish.
Taqdimotni boshqa tilga tarjima qilish.
AI orqali presenter script yaratish.
AI orqali quiz va test slaydlarini yaratish.

## 25. API va model qatlamini almashtirish

AI service alohida modulda joylashgani yaxshi arxitektura hisoblanadi.
Bu boshqa model provideriga o'tishni osonlashtiradi.
OpenAI kabi boshqa provider uchun yangi service yozish mumkin.
Anthropic kabi provider ham adapter orqali ulanishi mumkin.
Local model ishlatish uchun alohida client implementatsiya qilinadi.
Handler AI providerning ichki tafsilotlarini bilmasligi kerak.
Handler faqat `generate_presentation_content` funksiyasini chaqirishi kerak.
Bu separation of concerns prinsipini ta'minlaydi.
Promptlar alohida konfiguratsiyaga chiqarilishi mumkin.
Model nomini environment orqali boshqarish tavsiya qilinadi.

## 26. Testlash

Unit testlar database funksiyalarini tekshirishi mumkin.
Unit testlar PPTX builder funksiyalarini tekshirishi mumkin.
AI service uchun mock response ishlatish kerak.
Telegram handlerlar uchun integration testlar yozilishi mumkin.
Subscription logic alohida test qilinishi kerak.
Admin authorization alohida test qilinishi kerak.
Noto'g'ri slide count test qilinishi kerak.
Noto'g'ri topic test qilinishi kerak.
Noto'g'ri JSON response test qilinishi kerak.
PPTX fayl mavjudligi test qilinishi kerak.
Testlar real API keyga bog'lanmasligi kerak.
CI pipeline orqali testlarni avtomatik ishga tushirish mumkin.

## 27. Muhim texnik eslatma

Dependency faylidagi Google paketi ishlatilayotgan `google.genai` importiga mosligini tekshirish kerak.
Amaldagi Google GenAI SDK versiyasi deploymentdan oldin aniqlanishi kerak.
Model nomi ham amaldagi API modeliga mos bo'lishi kerak.
`DATABASE_URL` bo'sh qolsa async database engine ishlamasligi mumkin.
Admin ID konfiguratsiyasi mavjud kod bilan bir xil tarzda sozlanishi kerak.
Production deploymentdan oldin barcha environment variablelar tekshiriladi.
SQLite ishlatilsa mos async driver konfiguratsiyasi talab qilinadi.
PostgreSQL ishlatilsa `asyncpg` connection string kerak bo'ladi.
Dependency fayl nomini standart `requirements.txt` ko'rinishiga o'tkazish tavsiya qilinadi.
`__pycache__` va `.DS_Store` fayllarini repository'ga qo'shmaslik kerak.

## 28. Git

`.gitignore` fayli yaratish tavsiya qilinadi.
`.env` ignore qilinadi.
`__pycache__/` ignore qilinadi.
`.DS_Store` ignore qilinadi.
`storage/` ichidagi vaqtinchalik fayllar ignore qilinadi.
Database fayllari developmentga qarab ignore qilinishi mumkin.
Commitlar kichik va mazmunli bo'lishi kerak.
Secretlar commit tarixiga tushib qolmasligi kerak.
Secret tasodifan commit qilingan bo'lsa credentialni rotate qilish kerak.

## 29. Deployment

Bot VPS yoki cloud serverga joylashtirilishi mumkin.
Linux server production uchun qulay variant hisoblanadi.
Python virtual environment ishlatish tavsiya qilinadi.
Environment variablelar serverda xavfsiz sozlanadi.
Database production serverda alohida ishlashi mumkin.
Bot systemd service sifatida ishga tushirilishi mumkin.
Docker orqali containerization qilish mumkin.
Restart policy production uchun sozlanishi kerak.
Log rotation yoqilishi kerak.
Health monitoring qo'shilishi mumkin.

## 30. Docker konsepsiyasi

Docker image Python base image asosida quriladi.
Dependency fayli image ichida o'rnatiladi.
Source code container ichiga ko'chiriladi.
Environment variablelar runtime'da beriladi.
Storage uchun volume ishlatish mumkin.
Production database uchun alohida PostgreSQL container yoki managed database ishlatiladi.
Container restart policy yoqilishi mumkin.
Docker Compose orqali bot va database birgalikda boshqarilishi mumkin.

## 31. Database migratsiyasi

Loyiha rivojlanganda schema o'zgarishlari paydo bo'ladi.
SQLAlchemy metadata create_all katta production migratsiya tizimi o'rnini bosa olmaydi.
Alembic migratsiya vositasi sifatida qo'shilishi mumkin.
Har bir schema o'zgarishi migration fayli bilan boshqariladi.
Production database backup qilinishi kerak.
Migrationdan oldin backup olish tavsiya qilinadi.
Rollback strategiyasi oldindan belgilanadi.

## 32. Kod sifati

PEP 8 standartlariga rioya qilish tavsiya qilinadi.
Type hintlar imkon qadar ishlatiladi.
Handler va service qatlamlari ajratilgan.
Database querylar alohida modulda saqlangan.
Uzun funksiyalar kichik helper funksiyalarga ajratilishi mumkin.
Magic stringlarni constantsga chiqarish tavsiya qilinadi.
Configuration dataclass orqali boshqariladi.
Public funksiyalarga docstring qo'shish foydali.
Static analysis uchun Ruff yoki Flake8 ishlatish mumkin.
Type checking uchun MyPy ishlatish mumkin.

## 33. UX yaxshilash

Generatsiya vaqtida progress xabari ko'rsatiladi.
Foydalanuvchi jarayon tugashini kutishi haqida ogohlantiriladi.
Xatolik yuz bersa qayta urinish tavsiya qilinadi.
Taqdimot yaratilgach fayl nomi aniq ko'rsatiladi.
Mavzu juda qisqa bo'lsa qayta kiritish so'raladi.
Slaydlar soni noto'g'ri bo'lsa validatsiya qilinadi.
Dizayn inline keyboard orqali tanlanadi.
Til tanlash inline keyboard orqali bajariladi.
Kelajakda cancel tugmasi qo'shilishi mumkin.
Kelajakda oldingi loyihalarni ko'rish menyusi qo'shilishi mumkin.

## 34. Taqdimot sifati

AI promptida professional uslub talab qilinadi.
Bulletlar qisqa bo'lishi kerak.
Bir slaydga ortiqcha matn joylashtirmaslik kerak.
Title mazmunni aniq ifodalashi kerak.
Taqdimotda mantiqiy ketma-ketlik bo'lishi kerak.
Kirish qismi mavzuni tushuntirishi kerak.
Asosiy qism asosiy faktlarni berishi kerak.
Yakuniy slayd xulosa bilan tugashi kerak.
Kelajakdagi versiyada AI-generated visual hierarchy qo'shilishi mumkin.
Quality scoring orqali generatsiya natijasini avtomatik tekshirish mumkin.

## 35. Roadmap

Versiya 1 AI matnli PPTX generatsiyasini ta'minlaydi.
Versiya 2 yaxshilangan dizaynlarni qo'shishi mumkin.
Versiya 3 rasm generatsiyasini qo'shishi mumkin.
Versiya 4 premium subscription tizimini qo'shishi mumkin.
Versiya 5 payment integratsiyasini qo'shishi mumkin.
Versiya 6 PDF exportni qo'shishi mumkin.
Versiya 7 custom templates funksiyasini qo'shishi mumkin.
Versiya 8 presentation editing funksiyasini qo'shishi mumkin.
Versiya 9 analytics va usage trackingni qo'shishi mumkin.
Versiya 10 web dashboard bilan integratsiya qilinishi mumkin.

## 36. Muammolarni aniqlash

Bot ishga tushmasa avval `.env` tekshiriladi.
`BOT_TOKEN` mavjudligi tekshiriladi.
`GEMINI_API_KEY` mavjudligi tekshiriladi.
`DATABASE_URL` mavjudligi tekshiriladi.
Dependencylar to'g'ri o'rnatilganini tekshirish kerak.
Telegram bot tokeni amal qilishini tekshirish kerak.
Gemini API credentiallari amal qilishini tekshirish kerak.
Model nomi API tomonidan qo'llab-quvvatlanishini tekshirish kerak.
Kanal username to'g'ri ekanini tekshirish kerak.
Bot kanal administratori ekanini tekshirish kerak.
Database connection ishlayotganini tekshirish kerak.
Logdagi exception stack trace asosiy diagnostika manbai hisoblanadi.

## 37. Ishga tushirish checklist

Python versiyasi tekshiriladi.
Virtual environment aktivlashtiriladi.
Dependencylar o'rnatiladi.
`.env` yaratiladi.
Bot token kiritiladi.
Gemini key kiritiladi.
Database URL kiritiladi.
Required channels sozlanadi.
Admin IDlar sozlanadi.
Telegram kanalida bot huquqlari tekshiriladi.
Database initialization ishlashi tekshiriladi.
Bot ishga tushiriladi.
`/start` komandasi test qilinadi.
Subscription flow test qilinadi.
Til tanlash test qilinadi.
Presentation generation test qilinadi.
PPTX fayl ochilishi tekshiriladi.
Admin panel test qilinadi.

## 38. Litsenziya

Loyiha uchun alohida LICENSE fayli qo'shilishi tavsiya qilinadi.
Litsenziya turi loyiha egasining talablariga qarab tanlanadi.
MIT ochiq manbali foydalanish uchun variant bo'lishi mumkin.
Commercial loyiha bo'lsa proprietary license ishlatilishi mumkin.
Uchinchi tomon kutubxonalarining litsenziyalari ham tekshirilishi kerak.

## 39. Mualliflik va rivojlantirish

Loyiha modular arxitektura asosida rivojlantirilishi mumkin.
Har bir yangi funksiya tegishli layerga qo'shilishi kerak.
Business logic handlerlarga haddan tashqari joylashtirilmasligi kerak.
AI promptlar version control ostida saqlanishi mumkin.
Database o'zgarishlari migration bilan boshqarilishi kerak.
Yangi feature uchun test yozish tavsiya qilinadi.
Productiondan oldin load testing o'tkazish kerak.
Security audit o'tkazish foydali.
API xarajatlarini monitoring qilish kerak.
Foydalanuvchi tajribasi muntazam yaxshilanib borishi kerak.

## 40. Xulosa

AI Presentation Generator Bot Telegram ichida taqdimot yaratishni avtomatlashtiradi.
Foydalanuvchi faqat mavzu, slaydlar soni va dizaynni tanlaydi.
AI professional kontent strukturasini yaratadi.
PPTX builder kontentni PowerPoint fayliga aylantiradi.
Database foydalanuvchi va kanal ma'lumotlarini saqlaydi.
Subscription layer majburiy kanallarni nazorat qiladi.
Admin panel boshqaruv va broadcast imkoniyatlarini beradi.
Ko'p tilli interfeys turli foydalanuvchilar uchun qulaylik yaratadi.
Modular tuzilma yangi funksiyalarni qo'shishni osonlashtiradi.
Loyiha real production mahsulotiga aylantirish uchun yaxshi asosga ega.
Productionga chiqarishdan oldin dependency va API konfiguratsiyasini tekshirish zarur.
Ayniqsa Google GenAI SDK va model nomining amaldagi versiyasi bilan mosligini tekshirish kerak.
Shuningdek database connection va admin konfiguratsiyasi to'g'ri sozlanishi kerak.
Keyingi bosqich sifatida testlar, subscription billing, visual generation va custom templates qo'shilishi mumkin.
"""
lines = readme.splitlines()
print("Qatorlar:", len(lines))
# exactly 400 lines: pad with useful maintenance notes if needed
