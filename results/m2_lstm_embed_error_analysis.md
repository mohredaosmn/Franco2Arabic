# Error analysis: m2_lstm_embed

Development split (own split), greedy decoding. Details below are on aligned dev SEGMENTS.

Document level (300 docs): CER=0.2415 (no diacritics 0.2403) WER=0.4693 exact=0.0000
Segment level (5000 segs): CER=0.2199 (no diacritics 0.2188) WER=0.4540 exact=0.0680

## Breakdown (segments)

| subset | n | CER | exact |
|---|---|---|---|
| contains digits (as letters or numbers) | 4445 | 0.2186 | 0.0533 |
| contains a standalone number token | 378 | 0.2439 | 0.0159 |
| no digits | 555 | 0.2391 | 0.1856 |
| has word not in word-vocab (count<5) | 4649 | 0.2234 | 0.0533 |
| all words in vocab | 351 | 0.1281 | 0.2621 |
| len <= 30 chars | 811 | 0.2059 | 0.2256 |
| 31-80 | 2070 | 0.2084 | 0.0681 |
| >80 | 2119 | 0.2264 | 0.0076 |

## Most frequent character errors (reference -> predicted)

- `ص` -> `س`: 541
- `ض` -> `د`: 494
- `ا` -> `ة`: 460
- `ط` -> `ت`: 454
- `س` -> `ص`: 297
- `ق` -> `ك`: 289
- `ا` -> `ي`: 250
- `ت` -> `ط`: 245
- `ا` -> `أ`: 237
- `ا` -> `إ`: 219
- `ة` -> `ت`: 192
- `ة` -> `ا`: 191
- `ح` -> `ه`: 191
- `أ` -> `ا`: 190
- `ي` -> `ا`: 185
- `ذ` -> `ز`: 167
- `ا` -> `م`: 153
- `ظ` -> `ز`: 148
- `ا` -> `و`: 140
- `ل` -> `ن`: 138
- `ه` -> `ا`: 138
- `أ` -> `ق`: 137
- `ق` -> `ج`: 136
- `ا` -> `ن`: 132
- `إ` -> `ا`: 127

Most often missed (deleted): `ا`:4322, ` `:2256, `ي`:2213, `ل`:1517, `و`:1049, `م`:851, `ت`:834, `ن`:802, `ة`:791, `ر`:643, `ب`:599, `ه`:586
Most often spurious (inserted): `ا`:3101, ` `:1572, `ل`:1342, `ي`:1276, `و`:950, `م`:830, `ت`:615, `ع`:595, `ة`:519, `ب`:449, `ن`:442, `د`:398

## Worst segments (highest per-segment CER; may include misalignments)

- Franco: `w fe el-nehya el-khaleya el-mansoga bet5ale2 sajada fareda men nafsa.`
  - ref : 7، 257 - 267
  - pred: وفي النهية الخلية المنسوجة بتخلق سجادة فريدة من نفسة.
- Franco: `elkatb: linda ross tel: 1300 133 100`
  - ref : تليفون: ١٣٠٠ ١٣٣ ١٠٠
  - pred: الكتب: ليندا روس تل: 1300 1300 1300 1300 1300 1300 1300 1300 1300 1
- Franco: `ta2lyl tkrar wshda elsoda3 elnasfy`
  - ref : بعض الاقتراحات تشمل:
  - pred: تقليل تكرر وشدة الصداع النصفية المعادة المعادية المعادية المعادي
- Franco: `momken yeta7mal 3ajeena a2al men mobaradat amd beta3et "3ala2 el-kelbes w laf el-rafe3a" aw mobaradat intel beta3et "el-daboos el-arba3a el-daaf3".`
  - ref : مبرد AMD بيلمس تقريباً ثلثين مفرش الحرارة.
  - pred: ممكن يتحمل عجينة أقل من مبرضات أمد بتاعة "علاق الكلبس ولاف الرفعة" أو مبرضات إنتلا بتاعة "الدبوس الأربعة الضفع".
- Franco: `ma3 en lesa bader enna n7add etjahat fe columbia elbritania, o'gorman rakez 3ala wogood ertebat ben elmatar we el7`
  - ref : ديدان الحلق ممكن يكون ليها دور في تسهيل العدوى عن طريق تدمير جذور الكرمات.
  - pred: مع إن لسه بدر إننا نحدد اتجاهات في كولومبيا البريطانية، أجورمان ركز على وجود ارتبات بين المطار والحياة الحيارة الحيارة الحيارة الحيارة الحيارة الحيارة الحيارة الحيارة الحيارة الحيارة الحيارة الح
- Franco: `3amlet burger men dod el da7'en w delwa2ty motawfer fe aktar men 1000 supermarket fe beljeeka w holanda w almanya.`
  - ref : اتعرض في 2013، كان بتمن 330,000 دولار.
  - pred: عملت بورجر من دود الداحن ودلوقتي متوفر في أكتر من 1000 سوبرماركت في بالجيكة وهولاندا والمنية.
- Franco: `- abyad w beej`
  - ref : - أبيض وبيج
  - pred: - أبيض وبيجيج وبيجيج المواري الم
- Franco: `to the school=στο σχολείο`
  - ref : to the school=στο σχολείο
  - pred: تو ثي سهولتها من المعادة المعادة المعادة المعادة ا
- Franco: `2) awtal qeta3a warak`
  - ref : 2) أطول قطعة ورق
  - pred: 2) أوتل قطاعة وركك العالم العالية المعادة ا
- Franco: `uh + vk + wl = 0`
  - ref : uh + vk + wl = 0
  - pred: و 2 فك 4 ول 6 0 0 0 0 0 0 0 0 0 0 0
- Franco: `// da bey3mel 7ala2et za3'ar e32user-cbase 69`
  - ref : // ده بيعمل حالة ذعر E32USER-CBase 69
  - pred: - ده بيعمل حلاقة زعر إعاقوصر-كباسي 699 بقى ط9ير كباس 699 بي 99 المعالية المعروعة ا
- Franco: `> el samah lel taleb be-emla2 el ejabat le katib`
  - ref : > السماح للطالب بإملاء الإجابات لكاتب
  - pred: السماه للطلب بيملق الإجابات لكتيب لكتيب المعالية المعالية المعالية المعالية المعالية ا
- Franco: `chord c major mohem gedan en kol 3azef geetar yet3alemoh, fashouf el chord c major graphic.`
  - ref : كورد C ماجور مهم جداً ان كل عازف جيتار يتعلمه، فشوف الكورد C ماجور جرافيك.
  - pred: الكورد كان إن كل عزيف جتار يتعلمه، فشوف الكورد ك مجور جرافي الكهورد كانت المعادة المعادة المعادة المعادة المعادة المعادة المعادة المعادة المعادة المعادة المع
- Franco: `men ensha2: kelyet nazareeth`
  - ref : من إنشاء: كلية نازاريث
  - pred: من إنشاء: كلية نظريثها التي تعديم التي تعديم التي تعدي
- Franco: `// ezalat 3anaser men kooma el tanzeef -> 7ala2et za3'ar e32user-cbase 63`
  - ref : // إزالة عنصرين من كومة التنظيف -> حالة ذعر E32USER-CBase 63
  - pred: - ازالات عناصر من كومة التنزيف - التنزيف - المعادة التقريف - المعادة المعادة المعادة المعادة المعادة المعادة المعادة المعادة ا

## Random incorrect segments

- Franco: `(sid integer not null,`
  - ref : (SID integer NOT NULL,
  - pred: (سيد انتجر نوت نول،
- Franco: `w elsalamo 3alaykom w ra7mat allah w barakatuh.`
  - ref : والسلام عليكم ورحمة الله وبركاته.
  - pred: والسلامو علايكم ورحمات الله وبركاته.
- Franco: `w dah bey5ally el torba se7ya w akter khsoba mn 3'eer estekhlaas ay kemaawyiat.`
  - ref : وده بيخلي التربة صحية وأكتر خصوبة من غير استخدام أي كيماويات.
  - pred: وده بيخلي التربة صحية وأكتر خصوبة من غير استخلاص أي كماويات.
- Franco: `ta2lyl tkrar wshda elsoda3 elnasfy`
  - ref : بعض الاقتراحات تشمل:
  - pred: تقليل تكرر وشدة الصداع النصفية المعادة المعادية المعادية المعادي
- Franco: `drasa slac lelbeloorat elnanawya elsaghyra betdi nazra gedida 3ala tasmem w wazefa elmawad elnanawya.`
  - ref : دراسة SLAC للبلورات النانوية الصغيرة بتدي نظرة جديدة على تصميم و وظيفة المواد النانوية.
  - pred: دراسة سلاك للبلورات الننوية الصغيرة بتدي نظرة جديدة على تسمم ووزيفة المواض الننوية.
- Franco: `qd la ynam almsab balnom alqhry jydan fi allyl lkn y3ani mn nbat alnom 2'iyn alnhar, 2'iyn al7adith 'aw al3ml, w7ta 2'iyn qyadat almrkba.`
  - ref : قد لا ينام المصاب بالنوم القهري جيدا في الليل ولكن يعاني من نوبات النوم أثناء النهار، أثناء الحديث أو العمل، وحتى أثناء قيادة المركبة.
  - pred: قد لا ينام المساب بالنوم القري جيداً في الليل لكن يعاني من نبات النوم قيين الحديث أو العمل، وحتى قيادات المركبة.
- Franco: `emshi ll-m7alat elly fe el-share3 bdl ma tsow2.`
  - ref : امشي للمحلات اللي في الشارع بدل ما تسوق.
  - pred: امشي للمحالات اللي في الشرع بدل ما تسوق.
- Franco: `- 3tarefy bemaghoodhom.`
  - ref : - اعترفي بمجهودهم.
  - pred: - عطرفي بمجهودهم.
- Franco: `w 2akad el morakaz en 7awaly 370 men el sha5as dol 2asabo bel marad fe awel yunio aw ba3doh.`
  - ref : وقال المركز أن حوالي 370 من هؤلاء الأشخاص أصيبوا بالمرض في الأول من يونيو أو بعده.
  - pred: وأكاد المركز إن حوالي 370 من الشخص دول أسابوا بالمرض في أول يونيو أو بعده.
- Franco: `elahramat elmasreya el2adema etbanat 3ashan te7afez 3ala elgathth elly kan bet3amel 3ala enno tasmeem elgathth kan aswa3 3e2aba momken tet3amel ma3 ay 7ad.`
  - ref : الأهرامات المصرية القديمة اتبنت عشان تحافظ على الجثث لأن تدمير الجثة كان بيتعامل على إنه أسوأ معاملة ممكن تتعمل مع أي حد.
  - pred: الأهرمات المصرية القديمة اتبنات عشان تحفظ على الجثث اللي كان بتعامل على إنه تسميم الجثث كان أسواع عقبة ممكن تتعامل مع أي حد.
- Franco: `ya3ny homa 3ayzeen ywassol w yb2o2 a2wa 3askaran?`
  - ref : يعني هما عايزين يوصلوا للفضا عشان يبقوا أقوى عسكرياً؟
  - pred: يعني هما عايزين يوصول ويبقوق أقوى عسكران؟
- Franco: `w bywaf2 3ala el nse7a el rasmy,`
  - ref : كمان على حدث حصل قريب من بلدته،
  - pred: وبيوفق على النصحة الرسمي،
- Franco: `elly byshmel sherekat tarkeeb el mnazel el gahzah,`
  - ref : الذين يشملون شركات تركيب المنازل الجاهزة،
  - pred: اللي بيشمل شركات تركيب المنازل الجهزة،
- Franco: `lw alawla7 btk mrkba 3la zawyh, alm6r 3ada byshyl ay trb aw 7agat tanya mmmkn ttrakm 3leha.`
  - ref : لو الألواح بتاعتك مركبة على زاوية، المطر عادة بيشيل أي تراب أو حاجات تانية ممكن تتراكم عليها.
  - pred: لو الأولاح بتك مركبة على زويه، المطر عادة بيشيل أي ترب أو حاجات تانية ممكن تتركم عليها.
- Franco: `howa e7na msh bndfa3 fwayter wla eh?`
  - ref : هو احنا مش بندفع فواتير ولا إيه؟
  - pred: هو إحنا مش بنضفع فوايتر ولا إيه؟
