# Error analysis: m2_screen_lstm_embed

Development split (own split), greedy decoding. Details below are on aligned dev SEGMENTS.

Document level (300 docs): CER=0.1987 (no diacritics 0.1974) WER=0.3924 exact=0.0000
Segment level (5000 segs): CER=0.1394 (no diacritics 0.1381) WER=0.3394 exact=0.1066

## Breakdown (segments)

| subset | n | CER | exact |
|---|---|---|---|
| contains digits (as letters or numbers) | 4462 | 0.1374 | 0.0854 |
| contains a standalone number token | 310 | 0.1639 | 0.0839 |
| no digits | 538 | 0.1701 | 0.2825 |
| has word not in word-vocab (count<5) | 4639 | 0.1419 | 0.0869 |
| all words in vocab | 361 | 0.0831 | 0.3601 |
| len <= 30 chars | 786 | 0.1553 | 0.3270 |
| 31-80 | 2140 | 0.1348 | 0.1112 |
| >80 | 2074 | 0.1407 | 0.0183 |

## Most frequent character errors (reference -> predicted)

- `ا` -> `ة`: 359
- `ض` -> `د`: 341
- `ص` -> `س`: 315
- `ط` -> `ت`: 315
- `س` -> `ص`: 304
- `ق` -> `ك`: 216
- `ا` -> `أ`: 202
- `ا` -> `إ`: 175
- `ة` -> `ت`: 147
- `ا` -> `ي`: 147
- `ت` -> `ط`: 144
- `ق` -> `ج`: 137
- `غ` -> `ج`: 135
- `ي` -> `ا`: 133
- `د` -> `ض`: 131
- `أ` -> `ا`: 124
- `ة` -> `ا`: 121
- `ح` -> `ه`: 119
- `ذ` -> `ز`: 116
- `ا` -> `م`: 102
- `آ` -> `أ`: 98
- `ه` -> `ح`: 98
- `أ` -> `ق`: 98
- `ه` -> `ا`: 96
- `ا` -> `و`: 87

Most often missed (deleted): `ا`:3267, `ي`:1425, ` `:1172, `ل`:887, `و`:687, `ت`:533, `م`:455, `ة`:444, `ن`:420, `ه`:402, `ع`:334, `ب`:331
Most often spurious (inserted): `ا`:2179, ` `:971, `ي`:909, `ل`:786, `و`:669, `م`:511, `ت`:416, `ن`:354, `ب`:319, `ع`:277, `ر`:250, `ة`:244

## Worst segments (highest per-segment CER; may include misalignments)

- Franco: `- الحصول على فيتامين د الكافي - بنحصل على فيتامين د من الشمس، فمهم إن الطفل يتعرض للشمس لمدة من 5 ل 10 دقايق كل يوم في الأشهر الدافية (تجنب وقت الذروة)،`
  - ref : اتكلم مع الدكتور أو أخصائي تغذية لو محتاج نصيحة عن طرق زيادة الكالسيوم في نظام الطفل الغذائي
  - pred: - الحصول على فيتامين د الكافي - بنحصل على فيتامين د من الشمس، فمهم إن الشمس، فمهم إن الطفل يتعرض للشمس لمدة من 5 ل 10 دقايق كل يوم في الأشهر الدافية (تجنب المناعد المن المعلمة المن المعلمة المن المعلمة المن المعلمة المن المعلمة المن المعلمة المن المعلمة
- Franco: `saf7a 1 men 1`
  - ref : صفحة ١ من ١
  - pred: صفحة 1 من 1 1 1 1 1 1 1 1 1 1 
- Franco: `kol fe nafs el wa2t 7awaly el dohr`
  - ref : اشرب ماء كتير
  - pred: كل في نفس الوقت حوالي الدهر
- Franco: `ltesh7'ees elzahry: vdrl, prp & tpha`
  - ref : لتشخيص الزهري: VDRL, PRP & TPHA
  - pred: لتشهيس الزهري: فدرل، برب إذا تف اله تابيتها المناعدة المناعية المنا
- Franco: `44 bc: marcus tullius cicero;`
  - ref : ٤٤ قبل الميلاد:
  - pred: 44 بيس: ماركوس توليوس سيكيرو؛
- Franco: `- tahdeed el-moshtabeh feehom fe gameya ma`
  - ref : - تحديد المشتبه بهم في جريمة ما
  - pred: - تحديد المشتبه فيهم في جامية ما ما المشتبح في المناكن المعروعة المناكن المعرو
- Franco: `badal men keda, bey5'alee gdb el-qeyam de motawafra lel-`
  - ref : اللاحق في التعبيرات كقيم للمتغيرات المناسبة $__.
  - pred: بدل من كده، بيخلي جدب القيام دي متوفرة للالتيام دي متوفرة للمن المن المن المن المن المن المن المن ا
- Franco: `fa mesh zay ennak law 3andak nisf el fotonaat lekol photosite,`
  - ref : فمش زي إنك لو عندك نصف الفوتونات لكل فوتوسايت،
  - pred: فهم زي إنك لو عندك نصف الفوتنات لكل في الفوتنات لكل في المناك المعروعة المن المعروض المعروعة المن المعروض الم
- Franco: `elsharika di "metek" di sharika mqawlat kbyra, wby2olw enha kant shghala kways fe elsd mn zaman, wdah elly 5lany mst3rba aktar.`
  - ref : يعني إزاي فجأة كده يطلعوا يقولوا إن في مشاكل في التصميم؟
  - pred: الشركة دي "متك" دي شركة مقاولات كبيرة، وبيقولوا إنها كانت شغالة كويس في السد من زمان، وده اللي خلاني مستعربة أكتر.
- Franco: `tasreef el-afe3al (1) w`
  - ref : تصريف الأفعال (1) و
  - pred: تصريف الأفعال (1) وو وو وو وو وو وو وو وو وو و
- Franco: `bwaseta: kasaanadra yarabro`
  - ref : بواسطة: كاساندرا ياربرو
  - pred: بواسطة: كساندرا ياربروا ياربروا ياربروا ياربروا ياربر
- Franco: `shouf el-taghyyarat fe nafsak w 7'aleek fahmak a3la.`
  - ref : العمل الشاق مهم أيضاً.
  - pred: شوف التغييرات في نفسك وحليك فهمك أعلى.
- Franco: `benzwaat el soda momken yesabab adar 3ala shakl tafa3olat 7asaseya, welte7ab el geld, w ta2seerat ganebya saghyra tanya.`
  - ref : في أي حال، لازم نلتزم بالجرعات المعتمدة اللي هي آمنة.
  - pred: بنزوات الصودة ممكن يسبب أدر على شكل تفاعلات حساسية، والتحب الجلد، وتأثيرات جنبية صغيرة تانية.
- Franco: `- el-taqyeem el-kuly - 7.5/10`
  - ref : - التقييم الكلي - 7.5/10
  - pred: - التقييم الكلي - 7.5/105/105/105/105/105/105/105/105/10
- Franco: `(wakala 7maya el be2a) (pdf — 126.14 kb)`
  - ref : كيماويات في مياه الأمطار
  - pred: (وكالة حماية البيئة) (PDF 6 126.14 كب)

## Random incorrect segments

- Franco: `bwaseta: kasaanadra yarabro`
  - ref : بواسطة: كاساندرا ياربرو
  - pred: بواسطة: كساندرا ياربروا ياربروا ياربروا ياربروا ياربر
- Franco: `hadh el ramz el watany byfakar el nas, msh bas fe walaaya ok, laken fe kol el welaayat el mot7eda 3n el jwaneb el mohemma el mokhtalafa le e3lan el esteklal.`
  - ref : هذا الرمز الوطني يذكر الناس، ليس فقط في ولاية أوكي، ولكن في جميع أنحاء الولايات المتحدة حول الجوانب المهمة المختلفة لإعلان الاستقلال.
  - pred: هذا الرمز الوطني بيفكر الناس، مش بس في ولاية أوك، لكن في كل الولايات المتحدة عن الجوانب المهمة المختلفة لإعلان الاستكلال.
- Franco: `bema en welaayat missouri bt3tbr elhayawanat de mn elhayawanat elbrya w bt5do' lelwaze2.`
  - ref : بينما تعتبر ولاية ميزوري هذه الحيوانات من الحيوانات البرية وتخضع للوائح.
  - pred: بما إن ولايات ميسوري بتعتبر الهيوانات دي من الهيوانات البرية وبتخدوا للوزيق.
- Franco: `"elta7yez w eltameyeez 3la asas elno3" bettaba2 3la elmmarasat w elsyasat de,`
  - ref : "التحيز والتمييز على أساس النوع" بيتطبق على الممارسات والسياسات دي،
  - pred: "التحيز والتمييز على أساس النوع" بتتابق على الممارسات والسياسات دي،
- Franco: `ba3d men el3olama dol e7'tar7o nazaryet byefte5em wila2 twam lelmas7eya elproto-orthodokseya w elyahoodeya el7akhamyia bdlan men infesal el2wla 3an el25yra.`
  - ref : بعض من العلماء دول اقترحوا نموذج بيفترض ولادة توأم للمسيحية البروتو-أرثوذكسية و اليهودية الحاخامية بدلًا من انفصال الأولى عن الأخيرة.
  - pred: بعد من العلماء دول الاحترار نظرية بيفتخم ويلاق توام للمساحية البروتودوكسية واليهودية الحخمية بدلاً من انفصال القولة عن الأخيرة.
- Franco: `tawse3 elmnate2 elmahmeia lw7doh mesh hayw2af en5fod eltanawo3 elbiyoloje, lw mknsh meshoob be'ejra2at testahdef elmanazer eltabee3ia elmodara kaman.`
  - ref : توسيع المناطق المحمية لوحده مش هيوقف انخفاض التنوع البيولوجي، لو مكنش مصحوب بإجراءات تستهدف المناظر الطبيعية المُدارة كمان.
  - pred: توسيع المناطق المحمية لوحده مش هيوقف انخفوض انخفوض التنوع البيولوجي، لو مكنش مشوب بإجراءات تستهدف المنازر الطبيعية المدرة كمان.
- Franco: `b3d kda fe sana 2009, valentin et3raf 3la mikkel legarth mn eldnmark, w et2ablaw fe mz3a ll7aya elbrya 3shan ysa3do fe t2wya el3la2a byn elnas w el7yawanat.`
  - ref : بعد كده في سنة 2009، فالنتين اتعرف على ميكل ليجارث من الدنمارك، واتقابلوا في مزرعة للحياة البرية عشان يساعدوا في تقوية العلاقة بين الناس والحيوانات.
  - pred: بعد كده في سنة 2009، فالينتين اتعرف على ميكل لجارث من الدنمارك، واتقبلوا في مزعة للحياة البرية عشان يساعدوا في تقوية العلاقة بين الناس والحيوانات.
- Franco: `sears, mn boston, el 3asameet elmot7eda.`
  - ref : كارلو في كريمونا، عام 17 -
  - pred: سيارس، من بوسطن، العصمية المتحدة.
- Franco: `ketir mn trkybat el-alwa7 el-shamsia btshtegl 3n try2 ersal el-ta2a lshbkt el-kareba,`
  - ref : كتير من تركيبات الألواح الشمسية بتشتغل عن طريق إرسال الطاقة لشبكة الكهرباء،
  - pred: كتير من تركيبات الألواح الشمسية بتشتغل عن طريق إرصال الطاقة لشبكة الكربة،
- Franco: `ana kmoslema, mo2mena en elzakah de goz2 men nezam eltakafel el-ejtem3y fe eleslam, w elly rabena sob7anah w ta3ala 3tebraho 7a2 asasy men 7o2ooq elensan.`
  - ref : أنا كمسلمة، مؤمنة إن الزكاة دي جزء من نظام التكافل الاجتماعي في الإسلام، واللي ربنا سبحانه وتعالى اعتبره حق أساسي من حقوق الإنسان.
  - pred: أنا كمسلمة، مؤمنة إن الذكاه دي جزء من نظام التكافل الاجتماعي في الإسلام، واللي ربنا سبحانه وتعالة عتبره حق أساسي من حقوق الإنسان.
- Franco: `ba3'd ma b2a 3'andna ma3'rifa asasy'a 3n ezzay abraaj el etesalat betsht'3'l,`
  - ref : بعد ما بقى عندنا معرفة أساسية عن ازاي أبراج الاتصالات بتشتغل،
  - pred: بعد ما بقى عندنا معرفة أساسية عن إزاي أبراج الاتصالات بتشتغل،
- Franco: `kman he5lsfo el 3anasr el mokhtlfa elly he3t3ad tadoora w he3mlo posters w y7otto fe el madrsa 3shan yshga3o 3la e3ada el tadoor.`
  - ref : كمان هيصنفوا العناصر المختلفة اللي هيتعاد تدويرها وهيعملوا بوسترات ويحطوها في المدرسة عشان يشجعوا على إعادة التدوير.
  - pred: كمان هيخلصوا العناصر المختلفة اللي هعتعد تدورة وهعملوا بوسترس ويحطوا في المدرسة عشان يشجعوا على إعادة التدور.
- Franco: `ya3ny pyramids kaman 3ando forsa kwayesa, bas mazembe mesh sahel abadan.`
  - ref : يعني بيراميدز كمان عنده فرصة كويسة، بس مازيمبي مش سهل أبداً.
  - pred: يعني بيراميدس كمان عنده فرصة كويسة، بس مزيمب مش سهل أبداً.
- Franco: `el-shay2 el-wa7id el-byehim el-7okouma fi ma yeta3aleq bel-rayaaya el-se7'ya howa el-taklifa el-muta7'arifa 3al-dawla, bey2oul marbourger bond.`
  - ref : الشيء الوحيد اللي بيهم الحكومة فيما يتعلق بالرعاية الصحية هو التكلفة المتزايدة على الدولة، بيقول ماربورجر بوند.
  - pred: الشائق الواحد البيهيم الحكومة في ما يتعلق بالرايا الصحية هو التكلفة المتحرفة على دولة، بيقول مربورجر بوند.
- Franco: `w fham tare2a 3amal elmadakhen mofeed fe elta'geel elyoumi l elgihaz.`
  - ref : وفهم طريقة عمل المداخن مفيد في التشغيل اليومي للجهاز.
  - pred: وفهم طريقة عمل المداخن مفيد في التجيل اليومي للجهاز.
