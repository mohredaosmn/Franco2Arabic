# Error analysis: m2_screen_transformer_embed

Development split (own split), greedy decoding. Details below are on aligned dev SEGMENTS.

Document level (300 docs): CER=0.8240 (no diacritics 0.8249) WER=1.2769 exact=0.0000
Segment level (5000 segs): CER=0.8488 (no diacritics 0.8499) WER=1.3154 exact=0.0014

## Breakdown (segments)

| subset | n | CER | exact |
|---|---|---|---|
| contains digits (as letters or numbers) | 4445 | 0.8528 | 0.0013 |
| contains a standalone number token | 378 | 0.9554 | 0.0000 |
| no digits | 555 | 0.7900 | 0.0018 |
| has word not in word-vocab (count<5) | 4649 | 0.8548 | 0.0006 |
| all words in vocab | 351 | 0.6934 | 0.0114 |
| len <= 30 chars | 811 | 0.6137 | 0.0086 |
| 31-80 | 2070 | 0.7821 | 0.0000 |
| >80 | 2119 | 0.8973 | 0.0000 |

## Most frequent character errors (reference -> predicted)

- ` ` -> `ل`: 1445
- `ي` -> `ا`: 1338
- `و` -> `ا`: 1154
- ` ` -> `ا`: 1052
- `ي` -> `ل`: 1018
- `ي` -> `م`: 975
- `ع` -> `ا`: 935
- `و` -> `ل`: 926
- `ب` -> `ا`: 910
- `و` -> ` `: 901
- `ن` -> `ل`: 879
- `ب` -> `ل`: 869
- `م` -> `ا`: 826
- `ت` -> `ل`: 819
- `ا` -> `ي`: 819
- ` ` -> `م`: 802
- `ك` -> `ا`: 760
- `ي` -> ` `: 749
- `ر` -> `ل`: 730
- `و` -> `م`: 683
- `أ` -> `ا`: 645
- `ا` -> `م`: 638
- `ر` -> ` `: 632
- `ت` -> `م`: 627
- `ا` -> ` `: 615

Most often missed (deleted): `ا`:2386, ` `:1787, `ي`:1643, `ة`:1379, `و`:1358, `م`:989, `ت`:959, `ل`:951, `ن`:872, `ر`:861, `ب`:850, `ه`:684
Most often spurious (inserted): `ا`:26439, `ل`:20762, ` `:18093, `م`:10930, `ي`:9091, `ت`:6123, `ن`:5608, `و`:4853, `ة`:3497, `ر`:3276, `ع`:2906, `ب`:2426

## Worst segments (highest per-segment CER; may include misalignments)

- Franco: `w fe el-nehya el-khaleya el-mansoga bet5ale2 sajada fareda men nafsa.`
  - ref : 7، 257 - 267
  - pred: وفي النها الي الخليا المجنا بستخدام الستخداف المناس في المناس في الأسن.
- Franco: `momken 3'adame el-wark tet3'arred lel-kasr aw el-5al3, w men el-sha2e3 en el-3adamat el-wark teb2a akter heshya ma3 el-ta2dem fel 3omor,`
  - ref : يمكن أن تصبح عظام الورك أكثر هشاشة مع التقدم في العمر،
  - pred: ممكن عاد مع الموركت التريك العرض الأست المع المرض المع المن المع الماتخدات المع المرات المع المالية المن الأو المع المالية المن التخر الية المعالية المالترالية المالت المع المن المن المعالية المالتخرالية الية المعالية المالمالية 
- Franco: `dah`
  - ref : ده
  - pred: ده هههها!
- Franco: `e7na bn2dm aktar mn mrd n2afda 3la batagwnya - khbra2 alsfr bta3tna h2dm lk bab t2dr mnk 3'ysh t2gryba alakl wal2ghany walt2alyd bta3t abna2 3mwmnta fe waldfa,`
  - ref : لو لسه ماسمعتش كفاية عشان تتواصل معانا وتبدأ في تخطيط رحلتك الحلم،
  - pred: احنا بقدم كتر من من من الدرف على والتقد بتعد والأنا بتقى البي والأكتر بين المن الأكت بير المن التقدر بال التقات بالت العد المالية بي المن التقرات البي التخدر الي المن المن الت المع المن المن الكت بير المن التقالبي الت المن التخت البي المعالي المن المن المن التقرال
- Franco: `3amlet burger men dod el da7'en w delwa2ty motawfer fe aktar men 1000 supermarket fe beljeeka w holanda w almanya.`
  - ref : اتعرض في 2013، كان بتمن 330,000 دولار.
  - pred: عمل بترج من ردين الحدوا الونات والمواد في من الموات في المرك والمات في المن المرية والمن المن المرية في المن المن المرية المن التالمرية.
- Franco: `elkatb: linda ross tel: 1300 133 100`
  - ref : تليفون: ١٣٠٠ ١٣٣ ١٠٠
  - pred: الكتب الندروس الستول العلي: 10 10 10 10 100 100 10000 100000 100000
- Franco: `2000؛`
  - ref : 2000؛
  - pred: 2000000000000000000
- Franco: `"shabab el naharda mensaqemeen ben elly 3and'hom foras aswa2,`
  - ref : بس في السنين اللي بعدها،
  - pred: "شب البنارض من من المسناق المناقدي العانية في الأور المناس والأور في من السواس والماسان،
- Franco: `el-doktora sahra long bet2ol en el-sayedat kaman me7tage`
  - ref : الموضوع عبارة عن خطوات صغيرة."
  - pred: الدكتور شر الجن بتقل النتسين المكن المحدة المجات من المجات المحتاجة المجات المنات الجات المجات المج
- Franco: `"a3teqed en elta7'eer hynazer lelwara2 w2awel en 6oyoor elsamman el7agel kant 7aga kwayesa leterbeya elmawashi — sawaa' fe elardeyya el3amma aw el5asa",`
  - ref : شافوا قيود رعي أكتر في الغرب الأمريكي. الأرباح قليلة، وأسعار اللحوم قليلة،
  - pred: "عاتقدين التحرين الحرين والي والأور الأو الموارا المواسية والموا المناس المواحية الموات المنية الأواراجة المنية المسية الموالية المستالية المرية المنية المن السية المنية الأوالية المرية المن السية المنية الحية الجية الية المنية المستالية المرية الية المن
- Franco: `w rakod el-enfa2 3al el-ray3a el-se7ya - w howa etejah tesar3 fe 2011 w 2012,`
  - ref : متوسط العمر المتوقع انخفض من 78 لـ 74 سنة،
  - pred: وركد النفي العان العرية الرية السي الحية والست والوجوات في 10 10 10 ورجاعة 10 10 10 1010 1010 والأو 10 1010 1010 10 10101010 101010 1
- Franco: `[1]`
  - ref : [1]
  - pred: |1191919،
- Franco: `27;`
  - ref : 27؛
  - pred: قح حاقي:
- Franco: `momken yeta7mal 3ajeena a2al men mobaradat amd beta3et "3ala2 el-kelbes w laf el-rafe3a" aw mobaradat intel beta3et "el-daboos el-arba3a el-daaf3".`
  - ref : مبرد AMD بيلمس تقريباً ثلثين مفرش الحرارة.
  - pred: ممكن يتحات مع الجاناع المناجادة المعردة بتعد المع البات الباتعد المرات الباتعد المات التعلى المات الأورات البالت المع المال الترالبية.
- Franco: `bostr`
  - ref : بوستر
  - pred: بستستورترتررررترر

## Random incorrect segments

- Franco: `w kaman fe so7b sanawy 3alelgaiza elkoobra elly hya malion geneh!`
  - ref : وكمان في سحب سنوي على الجايزة الكبرى اللي هي مليون جنيه!
  - pred: وكمان في صح بحب والجز العلى الكرية اللي اللي الجنية الي المنية الجها اليها المنية الجينية
- Franco: `el-trgma: "ya lhwey, ezay 2derty tb5ty lmoda 97 sa3a.`
  - ref : الترجمة: "يا لهوي، ازاي قدرتي تطبخي لمدة ٩٧ ساعة.
  - pred: الترجم "الي هي وزي دي الي بتخدر متحد المع الحد على المستح.
- Franco: `dah lazzem yet3aqab 3ashan yekoon 3ebra le ghayroh.`
  - ref : ده لازم يتعاقب عشان يكون عبرة لغيره.
  - pred: ده الزمي تقعي بعشان عشان يكون الغرير بيه الغير غير.
- Franco: `- w akheeran, eftakry ennak tashge3y el ganab elkhyaly 3andhom bel la3b w el mor7.`
  - ref : - وأخيراً، افتكري إنك تشجعي الجانب الخيالي عندهم باللعب والمرح.
  - pred: - و كارين، في تارين كان يتكان عشاج على الجاب الللي بيعلى المن المع المن الحد بي الحروا.
- Franco: `ya gama3a, elnaharda 3ayez asharak ma3akom 5abar mohem 3an mo2tamar elbe2a elly 7asal mo7'eran fe masr.`
  - ref : يا جماعة، النهاردة عايز أشارك معاكم خبر مهم عن مؤتمر البيئة اللي حصل مؤخراً في مصر.
  - pred: يا جمعة، النهاردة عادية أشاركة عشارك مكان مع من المرا بيحم المرا المن المحرات المرا المن المحرات المرية.
- Franco: `w 3ala raghm men etsa3 el fada2, wada7et seager enna mesh momken ne2dar ne2dar nezor ay kowakeb khareja.`
  - ref : كما عرض صور دوائر المحاصيل التي أنتجها جسديًا، وهي متطابقة مع تلك التي يفترض أن الكائنات الفضائية قد صنعتها.
  - pred: وعلى رغم من جمع التصف الدوق واحد والحراجة من كن من كان جرين من كور من كان كور بير كون المن كان المرية كان من كورير المن الكان المن كري.
- Franco: `el so7'yal media bet 3amel mo2aser gedan fe zeyada el ta3a5ob,`
  - ref : السوشيال ميديا بقت عامل مؤثر جدا في زيادة التعصب،
  - pred: السواحية المدية بتعمل المستر الجدين في الأسي بيعد المات في الأكان بيت العد الي بتخدات الي،
- Franco: `eldawgh' how alah bt5'6 elgaz (elswa2l lly bt5'6) 3shan tzood eldght bt3'ha.`
  - ref : الضاغط هو آلة بتضغط الغاز (السوائل اللي بتتضغط) عشان تزود الضغط بتاعه.
  - pred: الدوجه هو هو البتخبال التخزج الللستخدات (الللتخدات (العشان بتعد التخدات الجات العشان التخدات الج التها.
- Franco: `ya3ny akid hta2ther 3ala nas ketir.`
  - ref : يعني أكيد هتأثر على ناس كتير.
  - pred: يعني كايا ده تقدر على الأسانية كتري.
- Franco: `el mhandes ashraf nweir rayyes slta l'tyaran lmadany 2al en sharikat masr l'l-6eyaran hykon l'lmas2ola 3an l'tshghyl l'awl l'matar,`
  - ref : المهندس أشرف نوير رئيس سلطة الطيران المدني قال ان شركة مصر للطيران هي اللي هتكون مسئولة عن التشغيل الأول للمطار،
  - pred: المهندي سار في شرين وري الي السترية التانية المن المن المرات اللمن المستخدار المنية المن المستخدر الية المن المنية المن الأسارالية المالية المرالية المن المن المن الأسترية المرية المن المن المن اللأكلية الية المن المن الم
- Franco: `bs bdaragat mokhtalafa.`
  - ref : بس بدرجات مختلفة.
  - pred: بس بدرجة متختلفة الفات.
- Franco: `- el defaa ba2a hyesafro mahmoud el wansh w mahmoud 3ala2 w baher el mohamedy w yaser 3ebrahim w ayman ashraf w kareem hafez w omar gaber w omar kamal.`
  - ref : - الدفاع بقى هيسافروا محمود الونش ومحمود علاء وباهر المحمدي وياسر إبراهيم وأيمن أشرف وكريم حافظ وعمر جابر وعمر كمال.
  - pred: - الدفافا بقى يهي أي مش فروا مده موا من والمروا والموا والموا والموارية والموا والمع والمرية والموا والمرية والمع والمرية والية والمرية.
- Franco: `elmasw2en momken yst5dmw elzak2a elest3'na2y le7'lel elmnafseen aw taqyeem t7sen elmo7twa.`
  - ref : المسوقين ممكن يستخدموا الذكاء الاصطناعي لتحليل المنافسين أو تقييم تحسين المحتوى.
  - pred: المسوق من كمن يستخدم والكن التقع المن التحق المن المنية المستح المن التحوات المنية.
- Franco: `nmo el mostawteen el sod2 kan a2wa men el talatenaat ll sab3enaat men el qarn el 19.`
  - ref : نمو المستوطنات السوداء كان أقوى من التلاتينات للسبعينات من القرن الـ19.
  - pred: نم المستوات النستق الأكون دي من المنات الأست الأنا التقل التقران المن الأست المن الأن المن التقرات.
- Franco: `el 3alam el amreeky mohem gedan le2noh byrmz lel 7okoma el mostakella kma howa mawsoof fe dostor el welaayat el mot7eda.`
  - ref : العلم الأمريكي مهم للغاية لأنه يرمز إلى الحكومة المستقلة كما هو موضح في دستور الولايات المتحدة.
  - pred: العلام المريك ميكن يهم المجد النه بين المروا المحد الموا المستح الموات الموات الموات الموات الموالكور الية الموالتوات المست الموالية.
