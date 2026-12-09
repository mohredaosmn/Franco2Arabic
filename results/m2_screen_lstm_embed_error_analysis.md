# Error analysis: m2_screen_lstm_embed

Development split (own split), greedy decoding. Details below are on aligned dev SEGMENTS.

Document level (300 docs): CER=0.2029 (no diacritics 0.2018) WER=0.3889 exact=0.0000
Segment level (5000 segs): CER=0.1930 (no diacritics 0.1919) WER=0.3898 exact=0.1048

## Breakdown (segments)

| subset | n | CER | exact |
|---|---|---|---|
| contains digits (as letters or numbers) | 4445 | 0.1921 | 0.0868 |
| contains a standalone number token | 378 | 0.2101 | 0.0423 |
| no digits | 555 | 0.2061 | 0.2486 |
| has word not in word-vocab (count<5) | 4649 | 0.1960 | 0.0828 |
| all words in vocab | 351 | 0.1154 | 0.3960 |
| len <= 30 chars | 811 | 0.1714 | 0.2947 |
| 31-80 | 2070 | 0.1870 | 0.1159 |
| >80 | 2119 | 0.1974 | 0.0212 |

## Most frequent character errors (reference -> predicted)

- `ض` -> `د`: 334
- `ا` -> `ة`: 314
- `ط` -> `ت`: 311
- `ص` -> `س`: 305
- `ا` -> `ي`: 239
- `ق` -> `ك`: 235
- `ا` -> `أ`: 215
- `ا` -> `إ`: 211
- `س` -> `ص`: 210
- `ي` -> `ا`: 185
- `أ` -> `ا`: 170
- `ت` -> `ط`: 162
- `ا` -> `م`: 161
- `ة` -> `ت`: 152
- `ة` -> `ا`: 151
- `ل` -> `ن`: 135
- `ق` -> `ج`: 134
- `ا` -> `ن`: 133
- `ا` -> `و`: 133
- ` ` -> `ا`: 125
- `ل` -> `ي`: 120
- `ا` -> `ل`: 117
- `ي` -> `م`: 116
- `أ` -> `ق`: 112
- `م` -> `ا`: 111

Most often missed (deleted): `ا`:3565, ` `:2104, `ي`:1916, `ل`:1424, `و`:954, `م`:805, `ت`:782, `ن`:779, `ة`:757, `ر`:597, `ب`:569, `ع`:538
Most often spurious (inserted): `ا`:2511, ` `:1052, `ل`:1043, `ي`:947, `م`:792, `و`:748, `ن`:540, `ت`:466, `ع`:407, `ب`:380, `ة`:353, `ر`:288

## Worst segments (highest per-segment CER; may include misalignments)

- Franco: `w fe el-nehya el-khaleya el-mansoga bet5ale2 sajada fareda men nafsa.`
  - ref : 7، 257 - 267
  - pred: وفي النهية الخلية المنسوجة بتخلق سجدة فريدة من نفسه.
- Franco: `elkatb: linda ross tel: 1300 133 100`
  - ref : تليفون: ١٣٠٠ ١٣٣ ١٠٠
  - pred: الكاتب: ليندا روس تل: 1300 133 1000 1000 1000 1000 1000 1000 1000 1
- Franco: `el-doktora sahra long bet2ol en el-sayedat kaman me7tage`
  - ref : الموضوع عبارة عن خطوات صغيرة."
  - pred: الدكتورة سهرة لونج بتقول إن السيدات كمان محتاجية المعادة المناسية المعروضية المناسية المعروضية المن
- Franco: `momken yeta7mal 3ajeena a2al men mobaradat amd beta3et "3ala2 el-kelbes w laf el-rafe3a" aw mobaradat intel beta3et "el-daboos el-arba3a el-daaf3".`
  - ref : مبرد AMD بيلمس تقريباً ثلثين مفرش الحرارة.
  - pred: ممكن يتحمل عجينة أقل من مبردات أمد بتاعة "علاق الكلبس ولف الرافعة" أو مبردات إنتلا بتاعة "الدبوس الأربعة الضافع".
- Franco: `ma3 en lesa bader enna n7add etjahat fe columbia elbritania, o'gorman rakez 3ala wogood ertebat ben elmatar we el7`
  - ref : ديدان الحلق ممكن يكون ليها دور في تسهيل العدوى عن طريق تدمير جذور الكرمات.
  - pred: مع إن لسه بدر إننا نحدد اتجاهات في كولومبيا البريطانية، أوجورمان ركز على وجود ارتباط بين المطار والحياة المعروضة المعروضة المعروضة المعروضة المعروضة المعروضة المعروضة المعروضة المعروضة المعروضة 
- Franco: `3amlet burger men dod el da7'en w delwa2ty motawfer fe aktar men 1000 supermarket fe beljeeka w holanda w almanya.`
  - ref : اتعرض في 2013، كان بتمن 330,000 دولار.
  - pred: عملت بورجر من دود الضاحين ودلوقتي متوفر في أكتر من 1000 سوبرماركت في بالجيكة وهولندا وألمانيا.
- Franco: `- abyad w beej`
  - ref : - أبيض وبيج
  - pred: - أبيض وبيجج الموارية الموارية ا
- Franco: `e7na bn2dm aktar mn mrd n2afda 3la batagwnya - khbra2 alsfr bta3tna h2dm lk bab t2dr mnk 3'ysh t2gryba alakl wal2ghany walt2alyd bta3t abna2 3mwmnta fe waldfa,`
  - ref : لو لسه ماسمعتش كفاية عشان تتواصل معانا وتبدأ في تخطيط رحلتك الحلم،
  - pred: إحنا بنقدم أكتر من مرض نقافة على بتجونية - خبراء السفر بتاعتنا هقدم لك باب تقدر منك عيش تغريبة الأكل والأغني والتأليد بتاعت أبناء عمومنتا في والدفة،
- Franco: `kol an6'6a makhtoot laho eno yekhaad men 10 le 15 da2e2a.`
  - ref : كل نشاط مخطط له إنه ياخد من 10 لـ 15 دقيقة.
  - pred: كل أنططة مختوط له إنه يخد من 10 للمستوي المناطق المن المن المن المن المن المن المن المن المن المن المن
- Franco: `3aglenaha be-darb el-baset we el-maqam b-2: 1/2.`
  - ref : عقلنها بضرب البسط والمقام بـ 2: 1/2.
  - pred: عجلناها بدرب البسيط والمقام بالأناس التوريقية المعدومة المناسية المناسية المناسية المن
- Franco: `mfeesh aman le ay 7ad, hatta rayyes dawla.`
  - ref : مفيش أمان لأي حد، حتى رئيس دولة.
  - pred: مفيش أمان لأي حد، هتطور التالي المعدومة المتارية التالية التالية التالية التا
- Franco: `fa mmkn y7sl en feel kbeer ynam shyia fe el dhor fe mkan bra.`
  - ref : فممكن يحصل إن فيل كبير ينام شوية في الضهر في مكان بره.
  - pred: فالمناقي المن المعلوم المن المعظم المناطق المعلومية المناسية المناسية المناسية المناسية المناسية المناسية الم
- Franco: `elpolypat wel7'alaab 3ndhom 3laqa takafeya: el7'alaab btzwd elpolypat beltaqa, welpolypat btzwd el7'alaab bmwtn w thany 2oksyd elkarbwn.`
  - ref : الزوكزانثيلا كمان بتدي الشعاب المرجانية ألوانها الزاهية.
  - pred: البوليبات والحلاب عندهم علاقة تكافية: الحلاب بتزود البوليبات بتزود البوليبات بتزود الحلاب بموتن وثاني أكسيد الكربون.
- Franco: `* 3'azam mnkhafad gedan - elmawtor by2'f`
  - ref : * عزم منخفض جدًا - الموتور بيقف
  - pred: ن عظم منخفض جداً - الموتور بيقفف الموتور بيقفل المناطق المعروضية المعروضة ا
- Franco: `marmalet el5odar el7elw momken yet2akel lw7odo aw yetesta5dem keda7an 3ashan trady ragbetak fel 7elw (3ala kika arz aw share7a 3ayesh makhmar belb5ar).`
  - ref : مربى الخضار الحلو ممكن يُؤكل لوحده أو يُستخدم كدهان عشان يرضي رغبتك في الحلو (على كيكة أرز أو شريحة عيش مخمر بالبخار).
  - pred: مرملة الخدر الحلو ممكن يتأكل لوحده أو يتستخدم كده المحدود المن المعلوم المعلوم المعلوم المعلوم المعلوم المعلوم المعلومية المعروضة المناسية المعروضة المناسية المعروضة المناسية المعروضة المناسية المعروضة المناسية المعروضة المناسية المعروضة المناسية المعرو

## Random incorrect segments

- Franco: `la ygooz nashr el mo7tawa da aw betho aw e3a'da ketabto aw tawzee3o.`
  - ref : لا يجوز نشر هذا المحتوى او بثه او اعاده كتابته او توزيعه.
  - pred: لا يجوز نشر المحتوى ده أو بتهو أو إعادة كتابته أو توزيعه.
- Franco: `el ta72ee2 fe el enteqal kashaf en ba3d el atfal el soghar mesh most3edeen lel enteqal men el mar7ala el ebteda2eya lel mar7ala el e3dadiya.`
  - ref : التحقيق في الانتقال كشف ان بعض الاطفال الصغار مش مستعدين للانتقال من المرحلة الابتدائية للمرحلة الاعدادية.
  - pred: التحقيق في الانتقال كشف إن بعض الأطفال الصغر مش مستعدين للانتقال من المرحلة الابتدائية للمرحلة الإعدادية.
- Franco: `wmayah b7r 3ameqa ghanyah belmoghzyat betste7'lem felmontazaat el3elaj belmayah elb7'aryah elmahlyah.`
  - ref : ومياه بحر عميقة غنية بالمغذيات بتستخدم في منتجعات العلاج بالمياه البحرية المحلية.
  - pred: ومياه بحر عميقة غنية بالمغزيات بتستحلم في المنتزات العلاج بالمياه البحرية المحلية.
- Franco: `zy kol el zw7af,`
  - ref : زي كل الزواحف،
  - pred: زي كل الزوحاف،
- Franco: `w dah 7aga asaseya 3ashan ne2dar nwageh el-awba2a w el-azmat el-se7ya.`
  - ref : وده حاجة أساسية عشان نقدر نواجه الأوبئة والأزمات الصحية.
  - pred: وده حاجة أساسية عشان نقدر نواجه الأوباء والأزمات الصحية.
- Franco: `ايه كان مساهمتهم في كتاب المورمون؟`
  - ref : ايه كان مساهمتهم فى كتاب المورمون؟
  - pred: ايه كان مساهمتهم في كتاب المورمون؟
- Franco: `zy ma law kona m7tageen ay dalaal aktar en el 3elm w el fada 7aga gamda gedan,`
  - ref : زي ما لو كنا محتاجين أي دليل أكتر إن العلم والفضا حاجة جامدة جداً،
  - pred: زي ما لو كنا محتاجين أي دلال أكتر إن العلم والفضاء حاجة جمدة جداً،
- Franco: `efterad el-eftradat deh 7atta law fe elwa2e3 wa7ed men el-atraf akter mawd3eya men el-tany.`
  - ref : افترض الافتراضات دي حتى لو في الواقع واحد من الأطراف أكتر موضوعية من التاني.
  - pred: افتراض الافتراضات دي حتى لو في الواقع واحد من الأطراف أكتر موضعية من التاني.
- Franco: `elklab elberya 3aysha fe elghabat bshkl asasy, 3ada ganb masader elmyah, bs momken kman testghl mnte2at mftou7a (syrado) 3eed 3n elby2at elmayya.`
  - ref : الكلاب البرية عايشة في الغابات بشكل أساسي، عادةً جنب مصادر المية، بس ممكن كمان تستغل مناطق مفتوحة (سيرادو) بعيد عن البيئات المائية.
  - pred: الكلاب البرية عايشة في الغابات بشكل أساسي، عادة جنب مصادر المياه، بس ممكن كمان تستغل منطقات مفتوحة (سيرادو) عيد عن البيئات المائية.
- Franco: `w el samah le estekhdam el makhaderat el ghier qanonia,`
  - ref : والسماح باستخدام المخدرات غير القانونية،
  - pred: والسماح لاستخدام المخدرات الغير قانونيا،
- Franco: `aktar t2meenat albyot btghty tklft alesla7 aw alastbdal la ay awla7 shmsya btrkba,`
  - ref : معظم تأمينات البيوت بتغطي تكلفة الإصلاح أو الاستبدال لأي ألواح شمسية بتركبها،
  - pred: أكتر تأمينات البيوت بتغطي تكلفت الإصلاح أو الاستبدال لا أي أولاح شمسية بتركبة،
- Franco: `far2 savage men el ba7thin bada derasat 2asar ma ba3d sandy fe rabe3 2013`
  - ref : فريق سافاج من الباحثين بدأ دراسة آثار ما بعد ساندي في ربيع 2013.
  - pred: فرق سافاج من البحثين بدأ دراسات قصر ما بعد سندي في رابع 2013
- Franco: `- asl ya sayedi, fi mo5tara kbera hnak ma3 2a2aleeya el-oyghor, w bey2olou en fi shoghul gasry bey7sal hnak.`
  - ref : - أصل يا سيدي، في مشكلة كبيرة هناك مع أقلية الأويغور، وبيقولوا إن في شغل قسري بيحصل هناك.
  - pred: - أصل يا سيدي، في مخترى كبيرة هناك مع قالية الأيغور، وبيقولوا إن في شغل جسري بيحصل هناك.
- Franco: `qarerna ennena no2af elmes7 elmostamir lilsama'a kolha, w badalan men keda, nogoh elmarkeba elfadaya 3ashan tertkez 3ala elmagra di lemodda kam yom.`
  - ref : قررنا إننا نوقف المسح المستمر للسماء كلها، وبدلاً من كدة، نوجه المركبة الفضائية عشان تركز على المجرة دي لمدة كام يوم.
  - pred: قاررنا إننا نقاف المستمر للسماء كلها، وبدلاً من كده، وبدلان من كده، نجوه المركبة الفضاية عشان ترتكز على المجرة دي لمدة كام يوم.
- Franco: `mudeer edaret else7a el3amma fe san francisco,`
  - ref : مدير إدارة الصحة العامة في سان فرانسيسكو،
  - pred: مدير إدارة الصحة العامة في سن فرانسيسكو،
