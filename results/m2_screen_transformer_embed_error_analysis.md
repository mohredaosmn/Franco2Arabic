# Error analysis: m2_screen_transformer_embed

Development split (own split), greedy decoding. Details below are on aligned dev SEGMENTS.

Document level (300 docs): CER=0.7584 (no diacritics 0.7590) WER=1.1887 exact=0.0000
Segment level (5000 segs): CER=0.7868 (no diacritics 0.7877) WER=1.2523 exact=0.0018

## Breakdown (segments)

| subset | n | CER | exact |
|---|---|---|---|
| contains digits (as letters or numbers) | 4462 | 0.7892 | 0.0011 |
| contains a standalone number token | 310 | 0.8703 | 0.0000 |
| no digits | 538 | 0.7514 | 0.0074 |
| has word not in word-vocab (count<5) | 4639 | 0.7910 | 0.0015 |
| all words in vocab | 361 | 0.6898 | 0.0055 |
| len <= 30 chars | 786 | 0.5614 | 0.0115 |
| 31-80 | 2140 | 0.7113 | 0.0000 |
| >80 | 2074 | 0.8414 | 0.0000 |

## Most frequent character errors (reference -> predicted)

- ` ` -> `ل`: 1509
- `ي` -> `ا`: 1285
- `ي` -> `ل`: 1076
- ` ` -> `ا`: 1022
- `و` -> `ا`: 966
- `ي` -> `م`: 921
- `ن` -> `ل`: 875
- `ع` -> `ا`: 852
- `و` -> `ل`: 837
- `ا` -> `ي`: 790
- `ي` -> ` `: 776
- `ت` -> `ل`: 768
- `م` -> `ا`: 754
- `ر` -> `ل`: 747
- `ب` -> `ل`: 743
- `و` -> ` `: 739
- `ا` -> ` `: 736
- `ب` -> `ا`: 724
- `ا` -> `م`: 652
- `ت` -> `ا`: 621
- `ر` -> ` `: 618
- `س` -> `ل`: 608
- `ه` -> ` `: 602
- ` ` -> `م`: 601
- `ة` -> `ن`: 590

Most often missed (deleted): `ا`:2697, `ي`:1828, ` `:1759, `ة`:1357, `و`:1328, `م`:940, `ت`:868, `ل`:820, `ن`:787, `ر`:782, `ب`:717, `ه`:689
Most often spurious (inserted): `ا`:20838, `ل`:17380, ` `:14966, `م`:8223, `ي`:6466, `ت`:5843, `و`:5030, `ن`:4687, `ب`:2879, `ع`:2806, `ر`:2420, `ة`:2387

## Worst segments (highest per-segment CER; may include misalignments)

- Franco: `شوف`
  - ref : شوف
  - pred: شوفوفوقولوفوات
- Franco: `kol fe nafs el wa2t 7awaly el dohr`
  - ref : اشرب ماء كتير
  - pred: كل في نفس الوقت الحول الحد اللرود الللروا اللروارية
- Franco: `- piano zaty el 3azf`
  - ref : - رول بيانو
  - pred: - بيبنا توزي العلى في في زازازازا
- Franco: `- el wahda el talta 3ashr: el enteqal mn el mosaawma ll5etam`
  - ref : - الوحدة الرابعة عشر: مرحلة الاختتام
  - pred: - الواده اللتعلى التشران المن المن المقات المستخلام المستخلام المستخلام الموالمات المستخلالات المالمالات ا
- Franco: `auden`
  - ref : أودن
  - pred: أدين نونا نا
- Franco: `w da no'mozaj lel-qarar elly momken yt5od mn magales elmadares 3ashan y3'lan elyoom da fel-mnte2a beta3'toh:`
  - ref : وفيما يلي نموذج قرار لمجالس المدارس لإعلان هذا اليوم في مناطقهم.
  - pred: وده نظم الجرال الرقية المن المكن ممن تخدم العشان المستخدات المعالية المن العشان المست العالية المن المن التعالية المالية المن المن التعالية المست المعالية المن المن التعالية المن الم
- Franco: `- الحصول على فيتامين د الكافي - بنحصل على فيتامين د من الشمس، فمهم إن الطفل يتعرض للشمس لمدة من 5 ل 10 دقايق كل يوم في الأشهر الدافية (تجنب وقت الذروة)،`
  - ref : اتكلم مع الدكتور أو أخصائي تغذية لو محتاج نصيحة عن طرق زيادة الكالسيوم في نظام الطفل الغذائي
  - pred: - الحول العلى في المن في المن الدي في المن التستخدم المن المش المن المستعد المن المن المستخدار المن المست المعد المن المن المستخدال الم المن المستخدال الي المن المعالمالي المست المن المن المن المن المستخدالالي المالي المعد المالمسي المالي المن المن المن
- Franco: `shouf el-taghyyarat fe nafsak w 7'aleek fahmak a3la.`
  - ref : العمل الشاق مهم أيضاً.
  - pred: شوف التغير في تانفس كان والحك في المحك على المكان على المال.
- Franco: `el2ethneen, 12 september 2011`
  - ref : الاثنين، ١٢ سبتمبر ٢٠١١
  - pred: التقين نني 1910101010101010101010101010101010101010101،
- Franco: `elsharika di "metek" di sharika mqawlat kbyra, wby2olw enha kant shghala kways fe elsd mn zaman, wdah elly 5lany mst3rba aktar.`
  - ref : يعني إزاي فجأة كده يطلعوا يقولوا إن في مشاكل في التصميم؟
  - pred: الشركيد مديت "مكتير "دي "المشركة مكان والتقبية واللي والتقري بي والمن والكان والي بيس والمن التخد والي والمن الأكان و المشرية والكل ون المشرية والكل والية.
- Franco: `2 moz gheir nathig mqashoor w mota2a3 m3'abayat`
  - ref : 2 موز غير ناضج مقشر ومقطع مكعبات
  - pred: قم زي غرين مجها مشروات موتقع مع مع بيتات عابية عتبية أي بتتعات بيات عاتبية اتتتتتتتيات
- Franco: `(w.`
  - ref : (و.
  - pred: (ووووووو.
- Franco: `amlaaha myh!`
  - ref : املاها مية!
  - pred: أمل هي مهيهم هيه!!!!!!!!!!!!!
- Franco: `2 ملوك 17:17،`
  - ref : 2 ملوك 17:17،
  - pred: قم لوح 11111111111111111111111
- Franco: `elthlat2, 18 nobember 2014`
  - ref : الثلاثاء، ١٨ نوفمبر ٢٠١٤
  - pred: التثل 18 18 101010101010101010101010101010101010101

## Random incorrect segments

- Franco: `ana mesh msed2a elly 7asal!`
  - ref : أنا مش مصدقة اللي حصل!
  - pred: أنا مش مش دي الحصل الحصل الحصل!
- Franco: `elly bey3ni enaha mesh bet2asar 3al le2a el-bedniya lel-fard bas 3al tanzim el-le2a el-bedniya lel-nasal.`
  - ref : مما يعني أنها لا تؤثر على اللياقة البدنية للفرد ولكن على توزيع اللياقة البدنية لنسله.
  - pred: اللي بيعنين إنه مش بتقر السب العلى اللدي الناسية البي النالمن اللبي الدي المن اللسية البي العدية المن الللالاسية.
- Franco: `momekn tntsdm lama t3raf, bs ll asf el 7a2e2a en motawaset el amerykan ma3ndhomsh kwalon sa7y bl ma3na el 7a2yqy ll kelma.`
  - ref : ممكن تنصدم لما تعرف، بس للأسف الحقيقة إن متوسط الأمريكيين ماعندهمش قولون صحي بالمعنى الحقيقي للكلمة.
  - pred: ممكن تستندم المع المرفة السب السلفس الحقة، والمن المن المن الحقية من المع المن المن الحست المع الية المن المن الحد المكن المن المستاع الية.
- Franco: `- fekra 7lwa ya rami, ana ma3ak feha.`
  - ref : - فكرة حلوة يا رامي، أنا معاك فيها.
  - pred: - في كر والحرية، ما معنا عما في كان.
- Franco: `fahm en el-7waf el-khasha mesh momken tet2as beda2a,`
  - ref : فهم ان الحواف الخشنة مش ممكن تتقاس بدقة،
  - pred: فهم إن الحواف الحكل مش مش مش تمكن بتقد مستقدة،
- Franco: `wblnsba lmwdoo3 elta2men elsyy elshamel, ana mbsota enhm byhtmou belsa7a, bs ya t2ry hywsel lkol elnas wla bs llnas elghnya?`
  - ref : وبالنسبة لموضوع التأمين الصحي الشامل، أنا مبسوطة إنهم بيهتموا بالصحة، بس يا ترى هيوصل لكل الناس ولا بس للناس الغنية؟
  - pred: وبنسبلوم دول على المن المستيني الللي المش المش بيتن اللمسية بيس الللي بيس واللي بيس اللمن الللي بي والمن الست بي المن الستحية الي بي اللسي المن اللي السبي والمن السي البي اللسي المن اللي المنالسي البي الي وال
- Franco: `- rush limbaugh yetsadda lel-feizya el-kammet (w-el-e7tibas el-7arary)`
  - ref : - راش ليمبو يتصدى للفيزياء الكمية (والاحتباس الحراري)
  - pred: - روش ملبي جديد التصلفي المحالية المتحامية التحرات المرية (الحالية (المرية)
- Franco: `- ابداً متاخدش سلاحف من البرية.`
  - ref : - ابداً متاخدش سلاحف من البرية.
  - pred: - بادات دي مش الحدة في من البرية.
- Franco: `w katla men el2ajsma fe mostawa men eltazanen,`
  - ref : وكتلة من الأجسام في مستوى من التزامن،
  - pred: وكتلمان المن السجمة في مستون المن التنظام،
- Franco: `w tahlil ezay ketafet el kalemat el m7adada betshakel el ma3na aw el noga.`
  - ref : وتحليل كيفية تشكيل خيارات الكلمات المحددة للمعنى أو النغمة.
  - pred: وتهلي الزي كتيف التكل المكل المحدة المحدة بتحاجة المن العلى المن المن المن الأكان المن المن الجال.
- Franco: `dah elly 2alo dr. kosh.`
  - ref : ده اللي قاله دكتور كوش.
  - pred: ده اللي القور دي رود. كوشوش.
- Franco: `- sabah el 5eer ya omi, akhbar el batrool eh elnaharda?`
  - ref : - صباح الخير يا أمي، أخبار البترول إيه النهاردة؟
  - pred: - شاب الخير ميروا مكبير البرات الللبور الده؟
- Franco: `w kman elmshro3 m3mol b6re2a amna gedan, feeh aswar 3lly elganbeen btool elmsar 3shan t2men el2tgar w elrkab.`
  - ref : وكمان المشروع معمول بطريقة آمنة جداً، فيه أسوار على الجانبين بطول المسار علشان تأمين القطار والركاب.
  - pred: وكمان الشروع معروم بروق من الجدة من في الجنا المن الجاعة المن التربي المن الجال المع المن التربية المن الترالجات العالم.
- Franco: `laken beyeb2a wad7 lamma tefham en ma7atat tawleed el kahraba elly beteshteghal bel fo7m wel ta2a el tabi3ia me7taga kemya kbeera men el maia lal tebreez.`
  - ref : لكن بيبقى واضح لما تفهم إن محطات توليد الكهرباء اللي بتشتغل بالفحم والطاقة الطبيعية محتاجة كمية كبيرة من المياه للتبريد.
  - pred: لكن بيقى بيقوا محد من المحت في من تحاجة المتال التحاجة المرية بتحال المن اللتحاجة بي المع الملية المن التحالية بية المالت المحالية.
- Franco: `kan men ben 3edad men el2lawe2 el2akthr 2ahmeyya 2aweyet montesa,`
  - ref : كان من بين عدد من الطوايف الأقل أهمية طايفة مونتيسا،
  - pred: كان من بعدين من دي القول القرقت من المية وقتيم والية،
