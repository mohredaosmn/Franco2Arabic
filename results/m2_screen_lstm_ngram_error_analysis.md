# Error analysis: m2_screen_lstm_ngram

Development split (own split), greedy decoding. Details below are on aligned dev SEGMENTS.

Document level (300 docs): CER=0.1993 (no diacritics 0.1980) WER=0.3895 exact=0.0000
Segment level (5000 segs): CER=0.1373 (no diacritics 0.1359) WER=0.3351 exact=0.1042

## Breakdown (segments)

| subset | n | CER | exact |
|---|---|---|---|
| contains digits (as letters or numbers) | 4462 | 0.1341 | 0.0881 |
| contains a standalone number token | 310 | 0.1517 | 0.0774 |
| no digits | 538 | 0.1855 | 0.2379 |
| has word not in word-vocab (count<5) | 4639 | 0.1399 | 0.0826 |
| all words in vocab | 361 | 0.0775 | 0.3823 |
| len <= 30 chars | 786 | 0.1579 | 0.3257 |
| 31-80 | 2140 | 0.1341 | 0.1056 |
| >80 | 2074 | 0.1375 | 0.0188 |

## Most frequent character errors (reference -> predicted)

- `ا` -> `ة`: 374
- `ض` -> `د`: 327
- `ص` -> `س`: 320
- `س` -> `ص`: 292
- `ط` -> `ت`: 289
- `ق` -> `ك`: 205
- `ا` -> `أ`: 199
- `ا` -> `إ`: 167
- `ة` -> `ت`: 164
- `ت` -> `ط`: 156
- `ي` -> `ا`: 134
- `ا` -> `ي`: 133
- `غ` -> `ج`: 130
- `د` -> `ض`: 125
- `ق` -> `ج`: 124
- `أ` -> `ا`: 121
- `ة` -> `ا`: 116
- `أ` -> `ق`: 106
- `ح` -> `ه`: 102
- `ا` -> `م`: 101
- `ذ` -> `ز`: 97
- `ه` -> `ح`: 95
- `آ` -> `أ`: 93
- `ى` -> `ة`: 90
- `ه` -> `ا`: 85

Most often missed (deleted): `ا`:3173, `ي`:1470, ` `:1227, `ل`:913, `و`:696, `ت`:553, `م`:468, `ة`:447, `ن`:437, `ه`:397, `ع`:345, `ر`:333
Most often spurious (inserted): `ا`:2099, ` `:833, `ي`:813, `ل`:705, `و`:607, `م`:402, `ت`:398, `ب`:296, `ن`:290, `ع`:259, `د`:231, `ر`:229

## Worst segments (highest per-segment CER; may include misalignments)

- Franco: `naskh mealf fe go`
  - ref : نسخ ملف في Go
  - pred: نصخ ميلف في جوه جوه مين يوم جوه من ال
- Franco: `el-khalfeya ll-kon`
  - ref : الخلفية للكون
  - pred: الخلفية للكنناء المعرضية للكنونية للكنون
- Franco: `3ala el naqed men keda,`
  - ref : على النقيض من ذلك،
  - pred: على النقد من النقد من المناقد المن المن المن الم
- Franco: `saf7a 1 men 1`
  - ref : صفحة ١ من ١
  - pred: صفحة 1 من 1 1 1 1 1 من 1 1 1 1
- Franco: `(shof hena w-hena.)`
  - ref : (شوف هنا وهنا.)
  - pred: (شوف هنا وهنا وهنا وهنا وهنا وهنا وهنا و
- Franco: `ltesh7'ees elaids: hiv ab`
  - ref : لتشخيص الإيدز: HIV Ab
  - pred: لتشحيص الأيدس: هيف أب أب أب أبن أبير أبن أبير أبن 
- Franco: `kol fe nafs el wa2t 7awaly el dohr`
  - ref : اشرب ماء كتير
  - pred: كل في نفس الوقت حوالي الدهر
- Franco: `1.6 nerva 3`
  - ref : 1.6 نيرفا 3
  - pred: 1.6 نرفة عارفة عارة عامة عا
- Franco: `// da bey3mel 7ala2et za3'ar e32user-cbase 69`
  - ref : // ده بيعمل حالة ذعر E32USER-CBase 69
  - pred: // ده بيعمل حلاقة زعر إعاقة إعاوسير-كباسي 699 699 699 699 699 699 699 699 699 699 6
- Franco: `badal men keda, bey5'alee gdb el-qeyam de motawafra lel-`
  - ref : اللاحق في التعبيرات كقيم للمتغيرات المناسبة $__.
  - pred: بدل من كده، بيخلي جدب القيام دي متوفرة للمعدلة للمعادة المنارية للمعدلة المعروضة للمعدلة المنا بيخد
- Franco: `law kanat el-lougha heya c, fa el-mo3'addel ‘s’`
  - ref : إذا كانت اللغة هي C، فإن المُعدِّل ‘s’
  - pred: لو كانت اللغة هي س، فالمعدل إلى ستريات المعدل المناسية المناسية المناسية المناسية الم
- Franco: `44 bc: marcus tullius cicero;`
  - ref : ٤٤ قبل الميلاد:
  - pred: 44 بيس ماركوس توليوس سيكيرو؛
- Franco: `laken el da5'et el mazmena kamen byeghayyer el nashat el hormony 3an 7'et ma7'or el wata2-el nakhamya-el kazreya.`
  - ref : لكن الضغط المزمن كمان بيغير النشاط الهرموني عن طريق محور الوطاء-النخامية-الكظرية.
  - pred: لكن الضغط المزمنة كمان بيغير النشاط الهرموني عن حت محر الوطاق-الناخل المعلوم المعلومة المعلومة المعروضة المنادة المعروضة المنادة المعروضة المنادة المعروضة المنادة المعروضة المنادة المعروضة الم
- Franco: `lama el-7agat de met7'alesh zy ma ehna 3ayzeen, ben7'at nafsoona nestaslem be-sola.`
  - ref : لما الحاجات دي متتحققش زي ما إحنا عايزين، بنتحرى نستسلم بسهولة.
  - pred: لما الحاجات دي متحلش زي ما إحنا عايزين، بنحت نفسونا نفسونا نفسه نفسه نفسه نفسه نفسه نفسه نفسه نفسه نفسه نفسه نفسه نفسه نفسه نفسه نفسه نفسه نفس
- Franco: `ltesh7'ees elclemydeya: chlamydia ag`
  - ref : لتشخيص الكلايميديا: Chlamydia Ag
  - pred: لتشحيص الكليميدية: تشلميدية أجاجة أجناء المعروضة المعروضة المعروضة 

## Random incorrect segments

- Franco: `entesar galt en el 5ana2a de kant besabab el tasweer w el ikhtelaf fe woghat el nazar, bas hya shaifa en el nas w el gamhor mesh mehtemeyen bel mawdoo3 dah.`
  - ref : انتصار قالت إن الخناقة دي كانت بسبب التصوير والاختلاف في وجهات النظر، بس هي شايفة إن الناس والجمهور مش مهتمين بالموضوع ده.
  - pred: انتصار قالت إن الخناء دي كانت بسبب التصوير والاختلاف في وغاط النظر، بس هي شايفة إن الناس والجمهور مش مهتمين بالموضوع ده.
- Franco: `elmad3' el'ethary elmokhdaram dan willis kan beyb2ath barnamg bolka elsab7y 3ala ma7ata k k o d b,`
  - ref : المذيع الإذاعي المخضرم دان ويليس كان بيبث برنامج بولكا الصباحي على محطة كيه كيه أو دبليو،
  - pred: المدع الإثاري المخدرم دان ويليس كان بيبقث برنامج بولكة الصبحي على محاطة ك أ أ د ب،
- Franco: `shof elmls2at 3shan t3rf eh elly hytshgl a7sn w fe ay mwsm tst5dmh.`
  - ref : شوف الملصقات عشان تعرف إيه اللي هيشتغل أحسن وفي أي موسم تستخدمه.
  - pred: شوف الملسقات عشان تعرف إيه اللي هيتشغل أحسن وفي أي موسم تستخدمه.
- Franco: `eman: basy ya setty, ana sam3et en el shab dah 3ando 20 sana bas, w kan fe mashagra bel asle7a el naarya, w etsabb betla2 fe weshoh, w 7aletoh kanat hargaa.`
  - ref : إيمان: بصي يا ستي، أنا سمعت إن الشاب ده عنده 20 سنة بس، وكان في مشاجرة بالأسلحة النارية، واتصاب بطلق في وشه، وحالته كانت حرجة.
  - pred: إمان: بسي يا ستي، أنا سمعت إن الشب ده عنده 20 سنة بس، وكان في مشاجرة بالأصلحة النارية، واتسبب بطلق في وشه، وحالته كانت هارجا.
- Franco: `فيه حوالي ١٢٠,٠٠٠ من التاراهومارا النهارده،`
  - ref : فيه حوالي 120,000 من التاراهومارا النهارده،
  - pred: فيه حوالي 12%، من التاريهومارا النهاردة النهاردة،
- Franco: `b3d elnas by7esou bel2anq mn el tamreen l2nhom msh 3ayzeen yn2sfou aw yt2lou belly bytmrnou.`
  - ref : بعض الناس بيحسوا بالقلق من التمرين لانهم مش عايزين ينافسوا او يتقلوا باللي بيتمرنوا.
  - pred: بعد الناس بيحسوا بالقناء من التمرين لأنهم مش عايزين ينقفوا أو يتقلوا باللي بيتمرنوا.
- Franco: `da he2dem en nabatyatak tebda bedaya sa7'ya.`
  - ref : ده هيضمن إن نباتاتك تبدأ بداية صحية.
  - pred: ده هيقدم إن نباتياتك تبدأ بداية صحية.
- Franco: `lamia: ahla shady bey, el7amdellah kwayesa.`
  - ref : لامية: أهلا شادي بيه، الحمد لله كويسة.
  - pred: لمية: أهلا شادي بي، الحمد لله كويسة.
- Franco: `zwr maw3'hom dl2ty 3la: https://bartercard.com.au/reviews/`
  - ref : زور موقعهم دلوقتي على: https://bartercard.com.au/reviews/
  - pred: زور موعهم دلوقتي على: هتطبس:/بارتركارد.كوم.اوكريفيوس،
- Franco: `bs ana mstaghraba mn mawdoo3 taresed el enfak fe el7asayel el estrateegya, ya3ny eh nstord 15 malion ton 2am?`
  - ref : بس أنا مستغربة من موضوع ترشيد الإنفاق في المحاصيل الاستراتيجية، يعني إيه نستورد 15 مليون طن قمح؟
  - pred: بس أنا مستغربة من موضوع ترسيد الإنفاك في الحسائل الاستراتيجية، يعني إيه نستورد 15 مليون طن قام؟
- Franco: `ana mesh 3'ad en elnas tettwr w t3ml ab7ath, bs lazmm ykon feh ra2aba 3la el7agat de.`
  - ref : أنا مش ضد إن الناس تتطور وتعمل أبحاث، بس لازم يكون فيه رقابة على الحاجات دي.
  - pred: أنا مش عد إن الناس تتطور وتعمل أبحاث، بس لازم يكون فيه رقابة على الحاجات دي.
- Franco: `elly kant betetketb abl keda mn mo7tarefen met3awdeen 3ala tawgeeh el-zo2 el-3am,`
  - ref : اللي كانت بتتكتب قبل كده من محترفين متعودين على توجيه الذوق العام،
  - pred: اللي كانت بتتكتب قبل كده من محترفين متعودين على توجيه الزوء العام،
- Franco: `mn ostn-travys kaunti e m s,`
  - ref : من أوستن-ترافيس كاونتي إي إم إس،
  - pred: من أستن-ترافيس كاونتي إي م س،
- Franco: `ebda2 awel fasl men cours asaseyat el raya el talteefya miganan`
  - ref : ابدأ أول فصل من كورس أساسيات الرعاية التلطيفية مجاناً
  - pred: ابدأ أول فصل من كورس أساسيات الراية التالتيفية مجاناً
- Franco: `el sora b2oset stacy paris maceachern`
  - ref : الصورة بواسطة ستايسي باريس مكاتشون
  - pred: الصورة بقوصة ستاسي باريس ماكياتر
