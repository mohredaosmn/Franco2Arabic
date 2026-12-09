# Error analysis: m2_screen_transformer_ngram

Development split (own split), greedy decoding. Details below are on aligned dev SEGMENTS.

Document level (300 docs): CER=0.9855 (no diacritics 0.9870) WER=1.3589 exact=0.0000
Segment level (5000 segs): CER=1.0576 (no diacritics 1.0592) WER=1.4276 exact=0.0028

## Breakdown (segments)

| subset | n | CER | exact |
|---|---|---|---|
| contains digits (as letters or numbers) | 4445 | 1.0587 | 0.0016 |
| contains a standalone number token | 378 | 1.1016 | 0.0000 |
| no digits | 555 | 1.0417 | 0.0126 |
| has word not in word-vocab (count<5) | 4649 | 1.0623 | 0.0019 |
| all words in vocab | 351 | 0.9349 | 0.0142 |
| len <= 30 chars | 811 | 0.9889 | 0.0173 |
| 31-80 | 2070 | 1.0430 | 0.0000 |
| >80 | 2119 | 1.0694 | 0.0000 |

## Most frequent character errors (reference -> predicted)

- `ي` -> `ا`: 1182
- ` ` -> `ل`: 1072
- `ي` -> `ل`: 1016
- `و` -> `ا`: 976
- `ر` -> `ل`: 901
- `ت` -> `ل`: 897
- `م` -> `ا`: 856
- `ع` -> `ا`: 849
- `ن` -> `ل`: 831
- `ب` -> `ل`: 807
- `و` -> `ل`: 790
- `و` -> ` `: 771
- `ب` -> `ا`: 769
- ` ` -> `ا`: 742
- `ك` -> `ا`: 733
- `م` -> `ل`: 722
- `ي` -> `م`: 713
- `ا` -> `ي`: 668
- `ر` -> ` `: 655
- `ت` -> `ا`: 649
- `ة` -> `ا`: 642
- `ت` -> ` `: 642
- `د` -> `ل`: 621
- `ي` -> `ت`: 615
- `ة` -> `ن`: 606

Most often missed (deleted): ` `:2087, `ا`:1887, `ي`:1497, `و`:1215, `ل`:1173, `ة`:951, `م`:946, `ر`:901, `ن`:899, `ت`:881, `ب`:846, `د`:696
Most often spurious (inserted): `ا`:32043, `ل`:29821, ` `:24063, `م`:14548, `ي`:12831, `و`:11256, `ت`:10162, `ن`:9587, `ب`:5733, `ع`:4855, `ر`:4824, `د`:4324

## Worst segments (highest per-segment CER; may include misalignments)

- Franco: `w fe el-nehya el-khaleya el-mansoga bet5ale2 sajada fareda men nafsa.`
  - ref : 7، 257 - 267
  - pred: وفي النسا النسا في المنسة المنسة بتخلية المن المن المن المن المن النسارية.
- Franco: `[1]`
  - ref : [1]
  - pred: الأيفي الأي محصية
- Franco: `momken yeta7mal 3ajeena a2al men mobaradat amd beta3et "3ala2 el-kelbes w laf el-rafe3a" aw mobaradat intel beta3et "el-daboos el-arba3a el-daaf3".`
  - ref : مبرد AMD بيلمس تقريباً ثلثين مفرش الحرارة.
  - pred: ممكن البوس الدات على البوس الدات من البوس الدات من البوس الداعة من الدات البتعة الدالبومل الدات من البتعة الدالبومل الدال البومن الدالبوس الداعة الدالبومل الدالبومن ال الدالبومن الدالبومن ال الدالبومن الدالبومن الدات البومن الدالبومن الدال الدال
- Franco: `27;`
  - ref : 27؛
  - pred: ققققققى قحقوق
- Franco: `"shabab el naharda mensaqemeen ben elly 3and'hom foras aswa2,`
  - ref : بس في السنين اللي بعدها،
  - pred: "بالنهم الللي بنهم الللي بنهم عندهم الللي بنسوا عندة من الللي بنسواراس عن الللي بنسواراس عن مين الللي بنسوارا
- Franco: `123):`
  - ref : 123):
  - pred: 1999991191919119199
- Franco: `momken 3'adame el-wark tet3'arred lel-kasr aw el-5al3, w men el-sha2e3 en el-3adamat el-wark teb2a akter heshya ma3 el-ta2dem fel 3omor,`
  - ref : يمكن أن تصبح عظام الورك أكثر هشاشة مع التقدم في العمر،
  - pred: مممكن تعدم العدم العدم العدم العدم العدم الورك العدم الورك العدم الورك العدم الورك العدم الوالورك العدم الوركتتتتت العدم الورك العدمالورك الورك الومن الع الومن العدمن الورك الومن الع الومن الع الشالع الوركتتت الورك الومن الع الوم
- Franco: `elpolypat wel7'alaab 3ndhom 3laqa takafeya: el7'alaab btzwd elpolypat beltaqa, welpolypat btzwd el7'alaab bmwtn w thany 2oksyd elkarbwn.`
  - ref : الزوكزانثيلا كمان بتدي الشعاب المرجانية ألوانها الزاهية.
  - pred: الحت بتقاب على الحولات الحولاب والحكاب وتقاب على الحولات والحونية، والحولات والحولاب والحونية، والحونية، والحونية، والحولات والحونية، والحونية، والحوات والحوات والحوالات بالحوالات والحوالات بالحوالاب والحوالات بالحوالات والحوالات
- Franco: `ba3deen, mithradates kan beyesta5fa men el-romany elly kan 3andoh ragel most3abd k-malek.`
  - ref : قد يشير الاسم سيرفيوس إلى وضعه كعبد.
  - pred: بعدين، كان من المستعبد كان كان من المستعبد كان كان المستعبد كان المن المستعبد المن المن المستعبد كان المن المن الرومس المن المن المن المستعبد ك.
- Franco: `h. eberly.`
  - ref : إيبرلي.
  - pred: هههه.............. اليبربربي.
- Franco: `howa...`
  - ref : هو...
  - pred: هو هو هو "............
- Franco: `e7na bn2dm aktar mn mrd n2afda 3la batagwnya - khbra2 alsfr bta3tna h2dm lk bab t2dr mnk 3'ysh t2gryba alakl wal2ghany walt2alyd bta3t abna2 3mwmnta fe waldfa,`
  - ref : لو لسه ماسمعتش كفاية عشان تتواصل معانا وتبدأ في تخطيط رحلتك الحلم،
  - pred: إحنا بنتق منا على من الك من تقد من الك بتاعت من السفر من السفر من السفض من السفر السفي من السفر من الك من السفي السفر من السفي من السفر من السفي الك منتالسها من من السفر الستالي مني من السفر الك منتالسفر السي مني السفر السي السي مني منتالك السفر الي منتالسي مني من
- Franco: `witch,`
  - ref : ويتش،
  - pred: وتتتتتتتشيتتتيتتتيت
- Franco: `elkatb: linda ross tel: 1300 133 100`
  - ref : تليفون: ١٣٠٠ ١٣٣ ١٠٠
  - pred: الكاتب لكاتباتب للكاتباتب 10 10 10 10 للكاتباروس 10000000000 100000
- Franco: `makanoh we emta me7tageh",`
  - ref : إتش بي، سيستمز،
  - pred: متكانه واحتاجه متاجه واحتاجه متاجه متاجه وه متاجه م

## Random incorrect segments

- Franco: `majd el-sabah el-shate2y`
  - ref : مجد الصباح الشاطئي
  - pred: ماتقيقيقية الشبات
- Franco: `fe tlat m7awar asaseya: s, s, 3.`
  - ref : فيه تلات محاور أساسية: س، ص، ع.
  - pred: في أسار محوات علاس، محوات أسات علاسات محور علاس، محوات أساساس
- Franco: `dah lazzem yet3aqab 3ashan yekoon 3ebra le ghayroh.`
  - ref : ده لازم يتعاقب عشان يكون عبرة لغيره.
  - pred: ده يتعشان يتعيم عشان يتعشان يكون يتعشان يكون لا لأيره.
- Franco: `el asmak el moraba fe el mazare3 feha terkiz a3la mn el dhon el meshba3a w a2al fe omega 3.`
  - ref : الأسماك المرباة في المزارع فيها تركيز أعلى من الدهون المشبعة وأقل في أوميجا 3.
  - pred: الأسمربة الأسمك في المن المك المرك في المن المشرك في المن المن المن المن في المن المن المن المن المن المن المن في المن المن المن المن المن المن المن المن ا
- Franco: `tzll gam3et elqahra - elgam3a elmasrya,`
  - ref : تظل جامعة القاهرة - الجامعة المصرية،
  - pred: تقامعة الجمعة الجامعة الجامعة الجامعة،
- Franco: `eeh hya el-frayktalz?`
  - ref : ايه هي الفريكتالز؟
  - pred: الفراية هية الفراية الفراية الفراية الفراية
- Franco: `'حكم'،`
  - ref : 'حكم'،
  - pred: الأمارضافة:
- Franco: `elsam3at ma3moola 3'eer 2e6ba3 maghnataset kahrebya mn el27'bar elmosawla llkahraba3 we shadd elwar2 3la tagoof zy makhrooot elsam3a wra low7et el2e3lanat.`
  - ref : السماعات معمولة عن طريق طباعة مغناطيسات كهربية من الأحبار الموصلة للكهرباء وشد الورق على تجويف زي مخروط السماعة ورا لوحة الإعلانات.
  - pred: السمور السمور الولولور الوات على موروف السمورة السمولة السمورة الولولولولوروف الورولوف السات السمع الورولولولولولولولوف ات.
- Franco: `wa7ed mn kol arba3 atfal fe amreka msh byhdam el-laban kways."`
  - ref : واحد من كل أربعة أطفال في أمريكا مش بيهضم اللبن كويس."
  - pred: واحد من أحد من كوابيه من أمربيس." أمربا أمربيس."
- Franco: `- strength training anatomy (sports anatomy); frederic delavier`
  - ref : - Strength Training Anatomy (Sports Anatomy); Frederic Delavier
  - pred: - ستريناتوميناتوميناتوميناتوميناتوميناتوميناتوميناتوميناتوميناتوميناتوميناتوميناتوميناتوميناتوميناتوميناتومينا
- Franco: `w dee tareeqa altof bektir 3ashan ten6at el-alb.`
  - ref : و دي طريقة ألطف بكتير عشان تنشط القلب.
  - pred: ودي تاريقة دي بتير عشان تيقل التيقة بتيقل التيقلب.
- Franco: `غني بالدهون وعالي السعرات الحرارية.`
  - ref : غني بالدهون وعالي السعرات الحرارية.
  - pred: التحدات المرات التحدي المرات التعاري المن التحري المرات المرات الع
- Franco: `a7na hnfdl nshgl ma3 elsyasyn welgmy3at 3shan nwsel llhdaf da.`
  - ref : احنا هنفضل نشتغل مع السياسيين والجمعيات الخيرية عشان نوصل للهدف ده.
  - pred: أنا هنف نوسيع اللللسين واللسين عشان نوسيع نواسين لللللسينوسين واللسينوات عشان نواللسينوا.
- Franco: `ana beth'a fe magles elnowab enhom hay3amelo 7aga, we rabena yesahl we kol wa7ed ya5od 7a2oh.`
  - ref : أنا بثق في مجلس النواب إنهم هيعملوا حاجة، وربنا يسهل وكل واحد ياخد حقه.
  - pred: أنا يس حاجل بنهم حاجة واحاجل واحاجة واحاجل واحاجة، والواحاجة والواحاجة والواحاجة والواحاجة والواحاجل والواحاجة والواحاجل والوابنه.
- Franco: `belnesba lennass eltani men elmagmo3a, heya mad7athom 3ala maghoodhom w shogholhom elshaghel fel 7osool 3ala elnatiga elly 7a2ooha.`
  - ref : بالنسبة للنص التاني من المجموعة، هي مدحتهم على مجهودهم وشغلهم الشاق في الحصول على النتيجة اللي حققوها.
  - pred: بالنس الناس النشغي الناس على الناس مجمعة الللي مجموعة اللي اللي مجموعة الناتهم الي الشغي الي مجمجموعة الي النالي الشغي الي مجها.
