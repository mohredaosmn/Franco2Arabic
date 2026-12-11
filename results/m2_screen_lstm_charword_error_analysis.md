# Error analysis: m2_screen_lstm_charword

Development split (own split), greedy decoding. Details below are on aligned dev SEGMENTS.

Document level (300 docs): CER=0.1956 (no diacritics 0.1944) WER=0.3859 exact=0.0000
Segment level (5000 segs): CER=0.1357 (no diacritics 0.1343) WER=0.3302 exact=0.1142

## Breakdown (segments)

| subset | n | CER | exact |
|---|---|---|---|
| contains digits (as letters or numbers) | 4462 | 0.1328 | 0.0923 |
| contains a standalone number token | 310 | 0.1573 | 0.0935 |
| no digits | 538 | 0.1794 | 0.2955 |
| has word not in word-vocab (count<5) | 4639 | 0.1381 | 0.0929 |
| all words in vocab | 361 | 0.0796 | 0.3878 |
| len <= 30 chars | 786 | 0.1492 | 0.3397 |
| 31-80 | 2140 | 0.1332 | 0.1224 |
| >80 | 2074 | 0.1360 | 0.0203 |

## Most frequent character errors (reference -> predicted)

- `ا` -> `ة`: 348
- `ض` -> `د`: 340
- `ط` -> `ت`: 303
- `ص` -> `س`: 303
- `س` -> `ص`: 275
- `ا` -> `أ`: 196
- `ق` -> `ك`: 194
- `ت` -> `ط`: 169
- `ا` -> `إ`: 163
- `ا` -> `ي`: 152
- `ي` -> `ا`: 150
- `ة` -> `ت`: 149
- `ق` -> `ج`: 135
- `د` -> `ض`: 134
- `غ` -> `ج`: 131
- `أ` -> `ا`: 125
- `ه` -> `ح`: 114
- `أ` -> `ق`: 100
- `ا` -> `م`: 100
- `آ` -> `أ`: 97
- `ه` -> `ا`: 94
- `ذ` -> `ز`: 94
- `ح` -> `ه`: 90
- `ة` -> `ا`: 86
- `أ` -> `إ`: 81

Most often missed (deleted): `ا`:3057, `ي`:1379, ` `:1158, `ل`:883, `و`:644, `ت`:523, `م`:456, `ة`:437, `ن`:429, `ه`:388, `ع`:320, `ر`:313
Most often spurious (inserted): `ا`:2056, ` `:936, `ي`:865, `ل`:732, `و`:631, `ت`:442, `م`:399, `ب`:325, `ن`:323, `ع`:258, `ر`:224, `د`:221

## Worst segments (highest per-segment CER; may include misalignments)

- Franco: `naskh mealf fe go`
  - ref : نسخ ملف في Go
  - pred: نسخ ميلف في جود المناطية المن المن ال
- Franco: `ltesh7'ees elaids: hiv ab`
  - ref : لتشخيص الإيدز: HIV Ab
  - pred: لتشهيس الأيدس: هيف أب أب أب أب أب أب أب أب أب أب أ
- Franco: `kol fe nafs el wa2t 7awaly el dohr`
  - ref : اشرب ماء كتير
  - pred: كل في نفس الوقت حوالي الدهر
- Franco: `badal men keda, bey5'alee gdb el-qeyam de motawafra lel-`
  - ref : اللاحق في التعبيرات كقيم للمتغيرات المناسبة $__.
  - pred: بدل من كده، بيخلي جدب القيام دي متوفرة للمعاملة المتوفرة للمعاملة المعروضة للمعروضة للمعروضة للمعرو
- Franco: `44 bc: marcus tullius cicero;`
  - ref : ٤٤ قبل الميلاد:
  - pred: 44 بس: ماركوس تولليوس سيسيرو؛
- Franco: `- tahdeed el-moshtabeh feehom fe gameya ma`
  - ref : - تحديد المشتبه بهم في جريمة ما
  - pred: - تحديد المشتبه فيهم في جمية ما الماهية ما المانية ما تم المعروض المناسية المع
- Franco: `- sharb 3aseer fakerha ketir`
  - ref : - شرب عصير فاكهة كتير
  - pred: - شرب عصير فكرها كتير فكرها كتير من المناطية المنارية 
- Franco: `ltesh7'ees elclemydeya: chlamydia ag`
  - ref : لتشخيص الكلايميديا: Chlamydia Ag
  - pred: لتشهيس الكليميدية: تشلاميدية أجلات المعروضية المعروضية المعروضية ال
- Franco: `elsharika di "metek" di sharika mqawlat kbyra, wby2olw enha kant shghala kways fe elsd mn zaman, wdah elly 5lany mst3rba aktar.`
  - ref : يعني إزاي فجأة كده يطلعوا يقولوا إن في مشاكل في التصميم؟
  - pred: الشركة دي "متك" دي شريكا مقاولات كبيرة، وبيقولوا إنها كانت شغالة كويس في الصد من زمان، وده اللي خلاني مستعربة أكتر.
- Franco: `ba7'ethin yektashefow 3ala2a geneya be 2omrad el ab'ar`
  - ref : باحثين يكتشفوا علاقة جينية بأمراض الأبقار
  - pred: باحثين يكتشفوا علاقة جنية بأمراض الأبرارية المناطق المناطق المناطق المناطق المناطق المناطق المناطق
- Franco: `fa mesh zay ennak law 3andak nisf el fotonaat lekol photosite,`
  - ref : فمش زي إنك لو عندك نصف الفوتونات لكل فوتوسايت،
  - pred: فمش زي إنك لو عندك نصف الفطونات لكل في الفطونات لكل في المعادية المعروضة المعروضة المعروضة المعروضة المعروضة 
- Franco: `a7san yekho el mawdoo2 beshkel wdi w kol shareka test3'en bel mohameen bet3'a3'a 3shan ye7'alo el meshakel de gowa el shareka.`
  - ref : أحسن ياخدوا الموضوع بشكل ودي وكل شركة تستعين بالمحامين بتوعها عشان يحلوا المشاكل دي جوه الشركة.
  - pred: أحسن يخو الموضوق بشكل ودي وكل شركة تستعين بالمهمين بتعاقة عشان يحلوا المهمين بتعامل عشان يحلوا المحمين بتعامل المحمين بتعامل المحمين بتعامل المحمين بتعامل المحمين بتعامل المحمين بتعامل المحمين بتعامل المحمين بتع
- Franco: `tasreef el-afe3al (1) w`
  - ref : تصريف الأفعال (1) و
  - pred: تصريف الأفعال (1) وو وو وو وو وو وو وو وو وو و
- Franco: `- shmal el sa3eed: el 3ozma 30 wel soghr2a 19`
  - ref : - شمال الصعيد: العظمى 30 والصغرى 19
  - pred: - شمال السعيد: العظمى 30 والصغرقة 19 والصغراء 19 والصغراء 19 والصغراء المعروضة الم
- Franco: `benzwaat el soda momken yesabab adar 3ala shakl tafa3olat 7asaseya, welte7ab el geld, w ta2seerat ganebya saghyra tanya.`
  - ref : في أي حال، لازم نلتزم بالجرعات المعتمدة اللي هي آمنة.
  - pred: بنزوات الصودة ممكن يسبب أدر على شكل تفاعلات حساسية، والتحب الجلد، وتأثيرات جانبية صغيرة تانية.

## Random incorrect segments

- Franco: `eltw2 el5sya el3a2ely.`
  - ref : التواء الخصية العائلي.
  - pred: الطوق الخصية العائلي.
- Franco: `elthebeitat momken tetkon msmma lesno3 m3in mn elard elli betethbet feha.`
  - ref : التثبيتات ممكن تتكون مصممة لنوع معين من الأرض اللي بتتثبت فيها.
  - pred: الثبيتات ممكن تتكون مسممة لصنوع معين من الأرض اللي بتثبت فيها.
- Franco: `bey2olw 2en kobw daishi kan m3'eb gedan belmanazer elsa7'lyah ally kan shaifha men elkahf bet3'oh ldarjeh 2eno 2'ayar esmoh le koukay,`
  - ref : بيقولوا إن كوبو دايشي كان معجب جدًا بالمناظر الساحلية اللي كان شايفها من الكهف بتاعه لدرجة إنه غير اسمه إلى كوكاي،
  - pred: بيقولوا إن كوبوا دايشي كان معيب جداً بالمناظر السحلية اللي كان شايفها من الكهف بتعوه لدرجة أسمه لكوكاي،
- Franco: `ana 2a3ed fe elbet wba3'a2ed 3n elnas 3shan a7me nafsi we 3ayelty, bs kol yom basma3 akhbar 3n zeyada el7alat welwafa2at fe kol 7etta.`
  - ref : أنا قاعد في البيت وبابعد عن الناس عشان أحمي نفسي وعيلتي، بس كل يوم بسمع أخبار عن زيادة الحالات والوفيات في كل حتة.
  - pred: أنا قاعد في البيت وبعاقد عن الناس عشان أحمي نفسي وعايلتي، بس كل يوم بسمع أخبار عن زيادة الحالات والوفاقات في كل حتى.
- Franco: `elshabab beyet7'od faras aktar tadreegyan 3ashan yishtaghlo fe magmo3at saghyra mosta2ella (bas ta7t eshraaf) 3ashan yet2ammo me7'arat el2eyada.`
  - ref : الشباب بيتدوا فرص أكتر تدريجياً عشان يشتغلوا في مجموعات صغيرة مستقلة (بس تحت إشراف) عشان يطوروا مهارات القيادة.
  - pred: الشباب بيتحد فرص أكتر تدريجياً عشان يشتغلوا في مجموعات صغيرة مستقلة (بس تحت إشراف) عشان يتأموا محارات القيادة.
- Franco: `- undefined - nafs no3 bayanat el-null; el-2iama el-eftiradeya lel-instances men feyat el-object`
  - ref : - undefined - نفس نوع بيانات الـ null؛ القيمة الافتراضية لـ Instances من فئة الـ Object
  - pred: - النديفينيد - نفس نوع بيانات النول؛ الإيامة الافتراضية للإنستانس من فيات الأبجيك
- Franco: `- wallah ya 3am mohamed, ana shaayef en 2egay2a el mayah di 7assa gedan w mesh men el sahel mona2eshtaha fe magles el amn.`
  - ref : - والله يا عم محمد، أنا شايف إن قضايا المياه دي حساسة جداً ومش من السهل مناقشتها في مجلس الأمن.
  - pred: - والله يا عم محمد، أنا شايف إن إجائة المياه دي حسة جداً ومش من السهل مناقشتها في مجلس الأمن.
- Franco: `bs fe nfs elwa2t, 3dd el7alat elgdedaa elly eta2kdt esabtha belvirus dah lsa kbeer, 1577 7ala gdedaa!`
  - ref : بس في نفس الوقت، عدد الحالات الجديدة اللي اتأكد إصابتها بالفيروس ده لسه كبير، 1577 حالة جديدة!
  - pred: بس في نفس الوقت، عدد الحالات الجديدة اللي اتأكدت إصابتها بالفيروس ده لسه كبير، 1577 حالة جديدة!
- Franco: `hawkes technologies ocean,`
  - ref : هوكس تكنولوجيز أوشن،
  - pred: هوكس تكنولوجيس أوسيان،
- Franco: `ba3d shwaya men etlago fi 2008, lamma shaghalna eltelescope lawl mara, la7eznna gasm medye'a gheir motawakaf fi sama'a ash3'at gama elly etsha2et gedid.`
  - ref : بعد شوية من إطلاقه في 2008، لما شغلنا التلسكوب لأول مرة، لاحظنا جسم مضيء غير متوقع في سماء أشعة جاما اللي اتشافت جديد.
  - pred: بعد شوية من إطلاجه في 2008، لما شغلنا التلسكوب لأول مرة، لاحزنا جسم مديية غير متوقف في سماء أشعات جامة اللي اتشائت جديد.
- Franco: `kaman betet2asem 3eynat el forsa, w heya 3eyna betet2asem men ashal el nas elly momken nwaselhom.`
  - ref : كمان بتتسمى عينات الفرصة، وهي عينة بتتكون من أسهل الناس اللي ممكن نوصلهم.
  - pred: كمان بتتقسم عينات الفرسة، وهي عينة بتتقسم من أشال الناس اللي ممكن نوصلهم.
- Franco: `- zra3a m7asel tghteya`
  - ref : - زراعة محاصيل تغطية
  - pred: - زراعة محاصل تغطية
- Franco: `kol elmwasel elly bten2l eltyar thabeta.`
  - ref : كل الموصلات اللي بتنقل التيار ثابتة.
  - pred: كل المواصل اللي بتنقل التيار ثابتة.
- Franco: `yaaah, elnaharda youm mohim gedan fel safara elsa3udia hena fe masr.`
  - ref : ياااه، النهاردة يوم مهم جداً في السفارة السعودية هنا في مصر.
  - pred: ياااه، النهاردة يوم مهم جداً في السفرة السعودية هنا في مصر.
- Franco: `sherekat most7'5'5at eltagmeel wesuna3' el3atoor bey5asrou melyarat eldollat fe elsanah 3ashan yelbo 7assa elshm elly benet3'amel ma3aha be27'teqar.`
  - ref : شركات مستحضرات التجميل وصناع العطور بيصرفوا مليارات الدولارات في السنة عشان يلبوا حاسة الشم اللي بنتعامل معاها باحتقار.
  - pred: شركات مستحخات التجميل وصناع العطور بيخصروا مليارات الدولات في السنة عشان يلبوا حسة الشم اللي بنتعمل معاها بالتحمل معاها بالتحمل المعاها بالتالي المعادية المن التي تعمل معاها بالتحديد المعاها بالتالي المعادية المن التي تعمل معاها بالتحديد المعاها 
