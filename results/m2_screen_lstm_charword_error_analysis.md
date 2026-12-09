# Error analysis: m2_screen_lstm_charword

Development split (own split), greedy decoding. Details below are on aligned dev SEGMENTS.

Document level (300 docs): CER=0.2072 (no diacritics 0.2060) WER=0.3923 exact=0.0000
Segment level (5000 segs): CER=0.1908 (no diacritics 0.1896) WER=0.3856 exact=0.1096

## Breakdown (segments)

| subset | n | CER | exact |
|---|---|---|---|
| contains digits (as letters or numbers) | 4445 | 0.1895 | 0.0909 |
| contains a standalone number token | 378 | 0.2176 | 0.0582 |
| no digits | 555 | 0.2102 | 0.2595 |
| has word not in word-vocab (count<5) | 4649 | 0.1941 | 0.0858 |
| all words in vocab | 351 | 0.1062 | 0.4245 |
| len <= 30 chars | 811 | 0.1727 | 0.2996 |
| 31-80 | 2070 | 0.1888 | 0.1280 |
| >80 | 2119 | 0.1930 | 0.0189 |

## Most frequent character errors (reference -> predicted)

- `ا` -> `ة`: 341
- `ص` -> `س`: 324
- `ض` -> `د`: 319
- `ط` -> `ت`: 307
- `ا` -> `ي`: 240
- `س` -> `ص`: 234
- `ا` -> `أ`: 227
- `ق` -> `ك`: 219
- `ا` -> `إ`: 216
- `ي` -> `ا`: 175
- `ت` -> `ط`: 171
- `ة` -> `ت`: 167
- `أ` -> `ا`: 163
- `ا` -> `م`: 144
- `ة` -> `ا`: 136
- `ل` -> `ن`: 134
- `ا` -> `و`: 133
- `ق` -> `ج`: 124
- ` ` -> `ا`: 123
- `ا` -> `ن`: 121
- `ا` -> `ل`: 117
- `م` -> `ا`: 117
- `ا` -> `ب`: 116
- `ل` -> `ي`: 116
- `ي` -> `و`: 113

Most often missed (deleted): `ا`:3713, ` `:2196, `ي`:1955, `ل`:1486, `و`:957, `م`:860, `ت`:834, `ن`:809, `ة`:747, `ر`:625, `ب`:577, `ه`:561
Most often spurious (inserted): `ا`:2304, ` `:1014, `ل`:877, `ي`:866, `و`:689, `م`:654, `ن`:526, `ت`:431, `ق`:406, `ة`:370, `ب`:363, `ع`:268

## Worst segments (highest per-segment CER; may include misalignments)

- Franco: `w fe el-nehya el-khaleya el-mansoga bet5ale2 sajada fareda men nafsa.`
  - ref : 7، 257 - 267
  - pred: وفي النهية الخالية المنسوجة بتخلق سجادة فريدة من نفسه.
- Franco: `elkatb: linda ross tel: 1300 133 100`
  - ref : تليفون: ١٣٠٠ ١٣٣ ١٠٠
  - pred: الكاتب: ليندا روس تيل: 1300 133 1000 1000 1000 1000 1000 1000 1000 
- Franco: `momken yeta7mal 3ajeena a2al men mobaradat amd beta3et "3ala2 el-kelbes w laf el-rafe3a" aw mobaradat intel beta3et "el-daboos el-arba3a el-daaf3".`
  - ref : مبرد AMD بيلمس تقريباً ثلثين مفرش الحرارة.
  - pred: ممكن يتحمل عجينة أقل من مبردات أمد بتاعة "علاق الكلبيس ولاف الرافعة" أو مبردات إنتل بتاعة "الضبوس الأربعة الضافع".
- Franco: `ma3 en lesa bader enna n7add etjahat fe columbia elbritania, o'gorman rakez 3ala wogood ertebat ben elmatar we el7`
  - ref : ديدان الحلق ممكن يكون ليها دور في تسهيل العدوى عن طريق تدمير جذور الكرمات.
  - pred: مع إن لسه بدر إننا نحدد اتجاهات في كولومبيا البريطانية، أغرمان ركز على وجود ارتباط بين المطر والحيوات المناطق والحيوات المناقية المناقية المناقية المناقية المناقية المناقية المناقية المناقية الم
- Franco: `3amlet burger men dod el da7'en w delwa2ty motawfer fe aktar men 1000 supermarket fe beljeeka w holanda w almanya.`
  - ref : اتعرض في 2013، كان بتمن 330,000 دولار.
  - pred: عملت برجر من دود الضاحن ودلوقتي متوفر في أكتر من 1000 سوبرماركت في بالجيكة وهولندا وألمانية.
- Franco: `to the school=στο σχολείο`
  - ref : to the school=στο σχολείο
  - pred: تو ثي ستكولوا زي ستكولوا من التواي المتالية المتال
- Franco: `mafeesh mawad mose2a aw spam httanashar.`
  - ref : مفيش مواد مسيئة أو سبام هتتنشر.
  - pred: مفيش مواد مواد مواد مواد مواد مواد مواد مواد مواد مواد مواد مواد مواد مواد
- Franco: `e7na bn2dm aktar mn mrd n2afda 3la batagwnya - khbra2 alsfr bta3tna h2dm lk bab t2dr mnk 3'ysh t2gryba alakl wal2ghany walt2alyd bta3t abna2 3mwmnta fe waldfa,`
  - ref : لو لسه ماسمعتش كفاية عشان تتواصل معانا وتبدأ في تخطيط رحلتك الحلم،
  - pred: إحنا بنقدم أكتر من مرض نقافدة على بتاجونية - خبراء السفر بتاعتنا هقدم لك باب تقدر منك عيش تأجريبا الأكل والأغني والتقليد بتاعت أبناء عمومنتا في والدفاء،
- Franco: `estekhdam hashicorp vault ma3 ldap`
  - ref : استخدام HashiCorp Vault مع LDAP
  - pred: استخدام هاشيكورب فاولت مع لدباب المع لدباب المع لدباب التعريض ال
- Franco: `// da bey3mel 7ala2et za3'ar e32user-cbase 69`
  - ref : // ده بيعمل حالة ذعر E32USER-CBase 69
  - pred: // ده بيعمل حلقة زعر إعقار إعقوسر-كباس 699 699 699 699 699 699 699 699 699 699 699
- Franco: `elpolypat wel7'alaab 3ndhom 3laqa takafeya: el7'alaab btzwd elpolypat beltaqa, welpolypat btzwd el7'alaab bmwtn w thany 2oksyd elkarbwn.`
  - ref : الزوكزانثيلا كمان بتدي الشعاب المرجانية ألوانها الزاهية.
  - pred: البوليبات والحلاب عندهم علاقة تكافية: الحلاب بتزود البوليبات بالطاقة، والبوليبات بتزود الحلاب بموتن وثاني أكسيد الكربون.
- Franco: `* 3'azam mnkhafad gedan - elmawtor by2'f`
  - ref : * عزم منخفض جدًا - الموتور بيقف
  - pred: (المعظم المنخفض جداً - الموطور بيقفف الموطور بيقفف المعامل المناطقة المناطق
- Franco: `w mezeyg men el-etnein.`
  - ref : هي بتقول.
  - pred: وميزيج من الاتنين.
- Franco: `• 10 km/sa3a be-estekhmaal 3 kilo watt`
  - ref : • 10 كم/س باستخدام 3 كيلووات
  - pred: • 10 كم/ساعة باستخدام 3 كيلو وتتطوير المعروض المعروض و مع المعروض المع
- Franco: `w 2a7'tasar beikyoo aktr men 250 million sha5s,`
  - ref : و فهرس بيكي يو اكتر من ٢٥٠ مليون شخص،
  - pred: والتحديد المناقية المناسية المناسية المناسية المناسية المناسية المناسية،

## Random incorrect segments

- Franco: `sabha m3 7agat tanya ktyr.`
  - ref : سابها مع حاجات تانية كتير.
  - pred: سبهة مع حاجات تانية كتير.
- Franco: `kaman elly 3andohom 3a2leya thabeta lazmo yestamro fe ta2keed tawq3athom w 2adaratohom felshoghl.`
  - ref : كمان اللي عندهم عقلية ثابتة لازم يستمروا في تأكيد توقعاتهم وقدراتهم في الشغل.
  - pred: كمان اللي عندهم عقلية ثابتة لازم يستمروا في تأكيد توقعاتهم وقدرتهم في الشغل.
- Franco: `men sen 7 le 11 sana`
  - ref : من سن 7 إلى 11 سنة
  - pred: من سن 7 ل11 سنة
- Franco: `ehna bn3ml kda 3shan n7'a2 3'lt mmezat mqarna b2st5dam el cash:`
  - ref : إحنا بنعمل كده عشان نحقق تلات مميزات مقارنة باستخدام الكاش:
  - pred: إحنا بنعمل كده عشان نحقق على مميزات مقارنة باستخدام الكاش:
- Franco: `ya3ny yeqdaro yeshakhsso w ye3alago mosha3'el ketir met3al2a bel-3edlal w el-3idam.`
  - ref : يعني يقدروا يشخصوا ويعالجوا مشاكل كتير متعلقة بالعضلات والعظام.
  - pred: يعني يقدروا يشخصوا ويعلجوا مشاعل كتير متعلقة بالعدلال والعدم.
- Franco: `lma el keta6e6 betekbar w bet7'ool le fara5, el fara5 elly betwasel le wazen ma7adad (4-7 baund) betet5tar 3ashan tentakel lel mar7ala el gaya.`
  - ref : لما الكتاكيت بتكبر وتتحول لفراخ، الفراخ اللي بتوصل لوزن معين (4-7 باوند) بتتختار عشان تنتقل للمرحلة الجاية.
  - pred: لما الكتاط بتكبر وبتحول لفراخ، الفراخ اللي بتوصل لوزن محدد (4-7 بوند) بتتخطر عشان تنتكل للمرحلة الجاية.
- Franco: `ezzay nateb2 nezam el makafat sa7 (3)`
  - ref : إزاي نطبق نظام المكافآت صح (3)
  - pred: ازاي نطبق نظام المكافات صح (3)
- Franco: `we kaman el-wezeer bey2ol en el-monzoma dee hat5adem el-mant2at el-3omranya wel-sena3eya el-gdedah, ya3ny haykoon fe tanmeyah aktar fel-balad.`
  - ref : وكمان الوزير بيقول إن المنظومة دي هتخدم المناطق العمرانية والصناعية الجديدة، يعني هيكون في تنمية أكتر في البلد.
  - pred: وكمان الوزير بيقول إن المنظمة دي هتخدم المنطقات العمرانية والصناعية الجديدة، يعني هيكون في تنمية أكتر في تنمية أكتر في البلد.
- Franco: `5tbr w athbt fa3alya 3mleya el3elaj bel7'ara2a beta3 mazare3 premium standard fe mo6awrat bel7'am elkamel fe elmawk3 w fe namazej fe gam3et menesota.`
  - ref : اختبر واثبت فعالية عملية العلاج بالحرارة بتاعة مزارع بريميوم ستاندرد في مقطورات بالحجم الكامل في الموقع وفي نماذج في جامعة مينيسوتا.
  - pred: اختبر وأثبت فعالية عملية العلاج بالحرارة بتاع مزارع بريميوم ستندرد في مطاورات بالحكم الكامل في الموقع وفي نماذج في جامعة منيسوتا.
- Franco: `w belnsba llbyra w alj3a?`
  - ref : و بالنسبة للبيرة و الجعة؟
  - pred: وبالنسبة للبيرة والجعة؟
- Franco: `ma3 enna la2ena magmo3at soghayara men vclh we wjlh 3ala anwa3 mokhtalafa men el-nabatat ghyr el-mazro3a khlal mawseem el-nomo,`
  - ref : مع إننا لقينا مجموعات صغيرة من في سي إل إتش ودبليو جي إل إتش على أنواع مختلفة من النباتات غير المزروعة خلال موسم النمو،
  - pred: مع إننا لاقنا مجموعات صغيرة من فكله ووجله على أنواع مختلفة من النباتات غير المزروعة خلال موسيم النمو،
- Franco: `5alyna nshoof el7okoma bet3tbr eh masdar elflos dah we nshoof law eltshbeeh dah fe3oh 3yoob.`
  - ref : خلينا نشوف الحكومة بتعتبر إيه مصدر الفلوس ده ونشوف لو التشبيه ده فيه عيوب.
  - pred: خلينا نشوف الحكومة بتعتبر إيه مصدر الفلوس ده ونشوف لو التشبيه ده فعوه عيوب.
- Franco: `w dah momken yshmel mas7a 7al2 aw t7leel dam aw ekhtabar 7asasya.`
  - ref : وده ممكن يشمل مسحة حلق أو تحليل دم أو اختبار حساسية.
  - pred: وده ممكن يشمل مصحة حلق أو تحليل دم أو اختبار حساسية.
- Franco: `w dah le2en elta7adeyat elly byewageha el3alam m3aqeda w metdakhela, w dah me7tag sherekat a2wa w tefkeer fe magalat gededa lelta3awn.`
  - ref : وده لأن التحديات اللي بيواجهها العالم معقدة ومتداخلة، وده محتاج شراكات أقوى وتفكير في مجالات جديدة للتعاون.
  - pred: وده لأن التحديات اللي بيوجها العالم معقدة ومتداخلة، وده متداخلة، وده محتاج شركات أقوى وتفكير في مجالات جديدة للتعاون.
- Franco: `ba3d so2oot el-dawla el-serbeya w est5demet momtelakat el-dayer men el-fallahin el-magaareen.`
  - ref : بعد سقوط الدولة الصربية واستخدمت ممتلكات الدير من قبل الفلاحين المجاورين.
  - pred: بعد سقوط الدولة السربية واستخدمت ممتلكات الداير من الفلاحين المجارين.
