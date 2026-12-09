# Error analysis: m2_screen_lstm_onehot

Development split (own split), greedy decoding. Details below are on aligned dev SEGMENTS.

Document level (300 docs): CER=0.2507 (no diacritics 0.2496) WER=0.4817 exact=0.0000
Segment level (5000 segs): CER=0.2304 (no diacritics 0.2293) WER=0.4640 exact=0.0684

## Breakdown (segments)

| subset | n | CER | exact |
|---|---|---|---|
| contains digits (as letters or numbers) | 4445 | 0.2303 | 0.0556 |
| contains a standalone number token | 378 | 0.2481 | 0.0317 |
| no digits | 555 | 0.2311 | 0.1712 |
| has word not in word-vocab (count<5) | 4649 | 0.2341 | 0.0521 |
| all words in vocab | 351 | 0.1334 | 0.2849 |
| len <= 30 chars | 811 | 0.2101 | 0.2182 |
| 31-80 | 2070 | 0.2156 | 0.0734 |
| >80 | 2119 | 0.2389 | 0.0061 |

## Most frequent character errors (reference -> predicted)

- `ض` -> `د`: 478
- `ص` -> `س`: 462
- `ط` -> `ت`: 460
- `س` -> `ص`: 384
- `ا` -> `ة`: 328
- `ا` -> `أ`: 294
- `ا` -> `ي`: 290
- `ت` -> `ط`: 274
- `ي` -> `ا`: 272
- `ق` -> `ك`: 237
- `ة` -> `ا`: 225
- `ا` -> `إ`: 225
- `ة` -> `ت`: 206
- `ا` -> `م`: 194
- `ح` -> `ه`: 187
- `أ` -> `ا`: 170
- ` ` -> `ا`: 156
- `ل` -> `ي`: 148
- `ل` -> `ن`: 145
- `ا` -> `و`: 145
- `إ` -> `ا`: 144
- `ق` -> `أ`: 143
- `م` -> `ا`: 140
- `ا` -> `ن`: 135
- `ا` -> `ل`: 133

Most often missed (deleted): `ا`:3888, ` `:2250, `ي`:1885, `ل`:1525, `و`:1079, `م`:907, `ت`:898, `ة`:836, `ن`:815, `ر`:619, `ب`:584, `ه`:568
Most often spurious (inserted): `ا`:3397, ` `:1729, `ي`:1435, `ل`:1352, `و`:868, `ت`:711, `م`:693, `ب`:600, `ن`:557, `د`:497, `س`:460, `ع`:429

## Worst segments (highest per-segment CER; may include misalignments)

- Franco: `w fe el-nehya el-khaleya el-mansoga bet5ale2 sajada fareda men nafsa.`
  - ref : 7، 257 - 267
  - pred: وفي النهية الخلية المنصوجة بتخلق سجادة فريدة من نفسها.
- Franco: `elkatb: linda ross tel: 1300 133 100`
  - ref : تليفون: ١٣٠٠ ١٣٣ ١٠٠
  - pred: الكتب: ليندا روس تيل: 1300 133 1000 1000 1000 1000 1000 1000 1000 1
- Franco: `el-doktora sahra long bet2ol en el-sayedat kaman me7tage`
  - ref : الموضوع عبارة عن خطوات صغيرة."
  - pred: الدكتورة صحرة لونج بتقول إن السيدات كمان محتاجين محتاجين محتاجين محتاجين محتاجين محتاجين محتاجين مح
- Franco: `momken yeta7mal 3ajeena a2al men mobaradat amd beta3et "3ala2 el-kelbes w laf el-rafe3a" aw mobaradat intel beta3et "el-daboos el-arba3a el-daaf3".`
  - ref : مبرد AMD بيلمس تقريباً ثلثين مفرش الحرارة.
  - pred: ممكن يتحمل عجينة أقل من مبارضات أمد بتاعت "علاق الكلبيس ولاف الرفعة" أو مبارضات إنت بتاعت "الدبوس الأربعة الدافعة.
- Franco: `english time level 2`
  - ref : English Time Level 2
  - pred: إنجليش تيمي ليفل 2000 2000 2000 2000 2000 2
- Franco: `3amlet burger men dod el da7'en w delwa2ty motawfer fe aktar men 1000 supermarket fe beljeeka w holanda w almanya.`
  - ref : اتعرض في 2013، كان بتمن 330,000 دولار.
  - pred: عملت بورجر من دول الداخل ودلوقتي متوفر في أكتر من 1000 سوبرماركت في بلجيكا وهلاندا والمنية.
- Franco: `ma3 en lesa bader enna n7add etjahat fe columbia elbritania, o'gorman rakez 3ala wogood ertebat ben elmatar we el7`
  - ref : ديدان الحلق ممكن يكون ليها دور في تسهيل العدوى عن طريق تدمير جذور الكرمات.
  - pred: مع إن لسه بدر إننا نحدد اتجاهات في كلومبيا البريطانية، أجوان على وجود ارتباط بين المتار والتحت بين المتار والحلاق والحلوة الحلية الحلية بين المتار والحلوة الحلية الحلية المتحدة بالحل
- Franco: `almunazma alwatniya lilstat t2asedt fi 1966, bta2dem 3ryda litwqf alfsl byn aljinsyn fi 'i3lanat alwaza2ef wba3d sana litatalab mrkz rayat 'atfal mmwla fdralya.`
  - ref : قلب هذه الوثيقة يركز على مجموعة غير محتملة من الأحداث اللي أدت إلى تمرير قانون علاقات العمل الوطنية لعام 1935 (NLRA).
  - pred: المناظمة الواطنية للستات تقصيدت في 1966، بتاعد عريضة لتوقف الفصل بين الجنسين في العلانات الوزائف وبعد سنة لتطلب مركز رايات أطفال ممولة في المولى في المولى في المولى في المولى في المولى في المولى في المولى في المولى في المولى في المولى في المولى في المولى في المولى ف
- Franco: `e7na bn2dm aktar mn mrd n2afda 3la batagwnya - khbra2 alsfr bta3tna h2dm lk bab t2dr mnk 3'ysh t2gryba alakl wal2ghany walt2alyd bta3t abna2 3mwmnta fe waldfa,`
  - ref : لو لسه ماسمعتش كفاية عشان تتواصل معانا وتبدأ في تخطيط رحلتك الحلم،
  - pred: إحنا بنقدم أكتر من مرض نقافدة على بتاعتنا - خبراء الصفر بتاعتنا هقدم لك باب تقدر منك عشان تقريبة ألكل ولا أغني والتقليد بتاعت أبناء عمومنتا في ولدفة،
- Franco: `estekhdam hashicorp vault ma3 ldap`
  - ref : استخدام HashiCorp Vault مع LDAP
  - pred: استخدام هاشيكورب فولت مع لدابب لدابب لدابب لدابب لدابب لدابب لدا
- Franco: `dheerya - el-sabr 3.`
  - ref : دهيريا - الصبر 3.
  - pred: ديريا - الصبر على السبر على الأسبر على الأ
- Franco: `3ala tool masaro, byw’fra elnaharda manazer malhash matheel mn 7’alat el m’da w j’wdet’ha el 7’d’reya, elly nsh’at bas bseolta mn el asl el 3’amaly da.`
  - ref : على طول مساره، يوفر الآن مناظر لا مثيل لها من حيث مداها وجودتها الطبيعية، والتي نشأت ببساطة من هذا الأصل العملي.
  - pred: على طول مصاره، بيوفر النهاردة من الحالات المدة وجودتها المدة وجودتها المدة وجودتها الحديرية، اللي نشرت بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس بس 
- Franco: `- kosa mota2a shara2e7 - 2`
  - ref : - كوسة مقطعة شرائح - 2
  - pred: - كساء متاقة شرائح - 2020 - 2020 - 2020 - 2020 - 20
- Franco: `elpolypat wel7'alaab 3ndhom 3laqa takafeya: el7'alaab btzwd elpolypat beltaqa, welpolypat btzwd el7'alaab bmwtn w thany 2oksyd elkarbwn.`
  - ref : الزوكزانثيلا كمان بتدي الشعاب المرجانية ألوانها الزاهية.
  - pred: البوليبات والحلاب عندهم علاقة تكافية: الحلاب بتزود البوليبات بتزود الحلاب بتزود الحلاب بموتن وثاني أو ثاني أو تحني الكربون.
- Franco: `mn el adyan el 2amzgha lel twhyd, el asateer w el 2et2os hya el 2enteba6 el mzdw2 le tgaoz el 7aya el 3adyya w eygaad el ma3na.`
  - ref : للأسف، المركز السلبي لم يستمر؛ بحلول القرن الخامس عشر، اللاهوت فقد أساسه في الطقوس والمجتمع والعطاء.
  - pred: من الأديان الأمزاء للتوهيد، الأساسية والقطوس هي الأنتبات المزدوق لتجاه المزدوق لتجاه الحياة العادية والجادة العادية والجادة العادية والجادة العادية والجادة العادية والجادة العادية والجادة العادية والجادة العادية و

## Random incorrect segments

- Franco: `7awal dah tamburlaine, elly shebho el-the3lab fe nos el-...`
  - ref : حول هذا تامبيرلين، الذي يشبه الثعلب في منتصف...
  - pred: حوالي ده تمبرلاين، اللي شبهوا الثعلاب في نوس ال...
- Franco: `3ashan ghareezat taqyeem el mo5tasha hatkoon mawgoda fe3lan,`
  - ref : لأن غريزة تقييم المشكلة هتكون موجودة بالفعل،
  - pred: عشان غريزات تقييم المختلفة هتكون موجودة فعلاً،
- Franco: `- تشخيص وعلاج الحالة الطبية الكامنة`
  - ref : - تشخيص وعلاج حالة طبية كامنة
  - pred: - تشخيص وعلاج الحالة الطبية الكامنة
- Franco: `3shan keda men elmohem enna neftekker en "2ateb elatfal bey5dem eljeleyn",`
  - ref : عشان كده من المهم إننا نفتكر إن "طبيب الأطفال بيخدم الجيلين"،
  - pred: عشان كده من المهم إننا نفتكر إن "قطب الأطفال بيخدم الجليد"،
- Franco: `haga: ameen ya rab.`
  - ref : هاجه: آمين يا رب.
  - pred: هجارة: أمين يا رب.
- Franco: `l 7ameya el tifl w el mohafaza 3aleh.`
  - ref : لحماية الطفل والمحافظة عليه.
  - pred: لحمية التفل والمهافات عليه.
- Franco: `"mo3zam elnas hayetabe3o mada el7aya ba3d ma yetshakhsohom w3elagohom", gal gary bloom.`
  - ref : "معظم الناس هيتابعوا مدى الحياة بعد ما يتم تشخيصهم وعلاجهم"، قال جاري بلوم.
  - pred: "معظم الناس هيتابعوا مدى الحياة بعد ما يتشخصوا وعلاجهم"، جال جري بلوم.
- Franco: `w da by5alleha khyar mot3added el-estekhdamat lel-mazare3een elly 3ayzeen yezra3o anwa3 motanawea men el-ma7aseel,`
  - ref : وده بيخليها خيار متعدد الاستخدامات للمزارعين اللي عايزين يزرعوا أنواع مختلفة من المحاصيل،
  - pred: وده بيخليها خيار متعدد الاستخدامات للمزارعين اللي عايزين يزرعوا أنواع متنوعة من المحاصيل،
- Franco: `w 2akad el morakaz en 7awaly 370 men el sha5as dol 2asabo bel marad fe awel yunio aw ba3doh.`
  - ref : وقال المركز أن حوالي 370 من هؤلاء الأشخاص أصيبوا بالمرض في الأول من يونيو أو بعده.
  - pred: وأكاد المركز إن حوالي 370 من الشخص دول أسابو بالمرض في أول يونيو أو بعده.
- Franco: `yousef d5l masr w 3omro 17 sana (sifr el takween 37:2) w 3ash fe 3ahd el talat molouk dol!`
  - ref : يوسف دخل مصر وعمره 17 سنة (سفر التكوين 37:2) وعاش في عهد التلات ملوك دول!
  - pred: يوصف دخل مصر وعمره 17 سنة (سيفر التكوين 37:2) وعشان الطلاط ملوك دول!
- Franco: `howa akbar minta2a game3eya fe malawi be masaha la ta2al 3an 1250 mil mrab3 aw 3200 kilometer mrab3.`
  - ref : إنه أكبر متنزه في ملاوي بمساحة لا تقل عن 1250 ميلاً مربعًا أو 3200 كيلومترًا مربعًا.
  - pred: هو أكبر منطقة جميعية في ملوي بمساحة للطقال عن 1250 ميل مرابع أو 3200 كيلوميتر مرابع.
- Franco: `f howa ward elkimjonglia.`
  - ref : فهو ورد الكيمجونجليا.
  - pred: في هو ورد الكيمجونجلية.
- Franco: `w lazamn n5od balna en el garfasa hy wdeyet el 23da el 6be3eya 3nd el sh3'ob elly bt3tab3 aslob 7yaa 6be3y, w da aked kan mawgod mn 5 mlyon sana.`
  - ref : ولازم ناخد بالنا إن القرفصاء هي وضعية القعدة الطبيعية عند الشعوب اللي بتتبع أسلوب حياة طبيعي، وده أكيد كان موجود من 5 مليون سنة.
  - pred: ولازم نخدم بالنا إن الجرفات هي وديت الأعداء الطبيعية عند الشعوب اللي بتعتبع أسلوب حياة طبيعي، وده أكيد كان موجود من 5 مليون سنة.
- Franco: `de kaman hatkoon fe mostawa ra2sy fe mo2ta3 3arady,`
  - ref : دي كمان هتكون في مستوى رأسي في مقطع عرضي،
  - pred: دي كمان هتكون في مستوى رائسي في مقتع عرضي،
- Franco: `bettakoon as6oh mon7ota fe el ard,`
  - ref : بتتكون أسطح منحوتة في الأرض،
  - pred: بتتكون أستون منحوطة في الأرض،
