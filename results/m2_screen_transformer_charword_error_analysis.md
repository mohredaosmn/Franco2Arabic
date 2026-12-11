# Error analysis: m2_screen_transformer_charword

Development split (own split), greedy decoding. Details below are on aligned dev SEGMENTS.

Document level (300 docs): CER=0.8694 (no diacritics 0.8706) WER=1.2719 exact=0.0000
Segment level (5000 segs): CER=0.9123 (no diacritics 0.9138) WER=1.3306 exact=0.0012

## Breakdown (segments)

| subset | n | CER | exact |
|---|---|---|---|
| contains digits (as letters or numbers) | 4462 | 0.9177 | 0.0011 |
| contains a standalone number token | 310 | 0.9744 | 0.0000 |
| no digits | 538 | 0.8323 | 0.0019 |
| has word not in word-vocab (count<5) | 4639 | 0.9190 | 0.0002 |
| all words in vocab | 361 | 0.7592 | 0.0139 |
| len <= 30 chars | 786 | 0.6193 | 0.0076 |
| 31-80 | 2140 | 0.8216 | 0.0000 |
| >80 | 2074 | 0.9795 | 0.0000 |

## Most frequent character errors (reference -> predicted)

- ` ` -> `ل`: 1108
- `ي` -> `ا`: 1095
- `ي` -> `ل`: 934
- `ا` -> `ي`: 894
- `و` -> `ل`: 802
- `و` -> `ا`: 777
- `ت` -> `ل`: 774
- `و` -> ` `: 760
- `ن` -> `ل`: 714
- `ر` -> `ل`: 707
- `ي` -> `م`: 703
- `ة` -> `ن`: 664
- `ع` -> `ا`: 661
- `ي` -> ` `: 659
- ` ` -> `ا`: 643
- `ب` -> `ل`: 638
- `ة` -> `ت`: 617
- `س` -> `ل`: 604
- `ر` -> ` `: 598
- `م` -> `ا`: 574
- `ب` -> `ا`: 571
- `ا` -> `م`: 558
- `ي` -> `ت`: 546
- `ت` -> `ا`: 542
- `ا` -> ` `: 540

Most often missed (deleted): `ا`:2057, `ي`:1133, `ة`:967, `و`:956, ` `:918, `ل`:686, `ت`:613, `م`:591, `ن`:582, `ر`:545, `ب`:513, `ه`:478
Most often spurious (inserted): `ا`:26106, `ل`:25392, ` `:20838, `م`:12851, `ي`:10455, `ت`:7981, `و`:7657, `ن`:7365, `ب`:4984, `ر`:3829, `ع`:3731, `ة`:3721

## Worst segments (highest per-segment CER; may include misalignments)

- Franco: `(w.`
  - ref : (و.
  - pred: (ووو...............
- Franco: `شوف`
  - ref : شوف
  - pred: شوف في فوفت في شوف 
- Franco: `kol fe nafs el wa2t 7awaly el dohr`
  - ref : اشرب ماء كتير
  - pred: كل في نفس الوقت الحولي الحود الدرور الدورور الدورورور الدورورور 
- Franco: `auden`
  - ref : أودن
  - pred: أديندين دينونين دين
- Franco: `9. 9, 10.`
  - ref : 9، 10.
  - pred: 99................. 19، 190.
- Franco: `elsharika di "metek" di sharika mqawlat kbyra, wby2olw enha kant shghala kways fe elsd mn zaman, wdah elly 5lany mst3rba aktar.`
  - ref : يعني إزاي فجأة كده يطلعوا يقولوا إن في مشاكل في التصميم؟
  - pred: الشركي دي "مكات "مكان "مكتر "المكان دي "اللي بيس الللي والي بتخلي من كور المن اللي بي كور المن اللي بي كور المن الست الي بي كوالمن الي المن الست الي بي كوالمن الي كالمن بي المن المن التركالي الي بي المن كالي المن 
- Franco: `motor`
  - ref : موتور
  - pred: متوروترورورورور روت
- Franco: `ezay bey3mel`
  - ref : كيف يعمل
  - pred: ازي بيعمل عملي العملية الملي
- Franco: `- el wahda el talta 3ashr: el enteqal mn el mosaawma ll5etam`
  - ref : - الوحدة الرابعة عشر: مرحلة الاختتام
  - pred: - الوضوا التعلى التشر التعلم المن المن المن المستخل الموات المن المستخلات الموالموات المن الموالمست الموال
- Franco: `w da no'mozaj lel-qarar elly momken yt5od mn magales elmadares 3ashan y3'lan elyoom da fel-mnte2a beta3'toh:`
  - ref : وفيما يلي نموذج قرار لمجالس المدارس لإعلان هذا اليوم في مناطقهم.
  - pred: وده منظم الجرال الراللي الللي ممكن الي ممكن الي ممكن عشان الممستخد المن التعشان المستعد المن التعشان المن المستعشان المعشان المن المن التعشالية المن المن التعشالية المن المن التعشالي
- Franco: `- piano zaty el 3azf`
  - ref : - رول بيانو
  - pred: - بيزون العاف الزفازات العازية
- Franco: `- الحصول على فيتامين د الكافي - بنحصل على فيتامين د من الشمس، فمهم إن الطفل يتعرض للشمس لمدة من 5 ل 10 دقايق كل يوم في الأشهر الدافية (تجنب وقت الذروة)،`
  - ref : اتكلم مع الدكتور أو أخصائي تغذية لو محتاج نصيحة عن طرق زيادة الكالسيوم في نظام الطفل الغذائي
  - pred: - الحصل على الوفي المن المي - المن المن المسات المع المن المن المن التقدية المن المست الفي المن المست المن المن التقرية المن المست العلم المن المست المن الفي المن المست المن المن الأستقرية المن المن المن القالمست الفي المن المست المن القالمن الفي المست 
- Franco: `metlazma el'efraagh elmobakra howa lama te7es be shaal khlal 30 de2e2a men elakl.`
  - ref : متلازمة الإفراغ المبكرة هي لما تحس بإسهال خلال
  - pred: متلازم الفراج المبراج هو المكل هو بيحال مكل المن المن الحد بقل المن الحد المن الكل المن المن الحال المن الكل المن المن المن الكل.
- Franco: `el2ethneen, 12 september 2011`
  - ref : الاثنين، ١٢ سبتمبر ٢٠١١
  - pred: التنين 194 سبيمبر 10101010101 10101010 10101010101010101
- Franco: `44 bc: marcus tullius cicero;`
  - ref : ٤٤ قبل الميلاد:
  - pred: 1 بيكوم سوم كوريس لوسيور كوريوسيك

## Random incorrect segments

- Franco: `ana mesh msed2a elly 7asal!`
  - ref : أنا مش مصدقة اللي حصل!
  - pred: أنا مش مش الي اللي حصل حصل حصل الصح!
- Franco: `elly bey3ni enaha mesh bet2asar 3al le2a el-bedniya lel-fard bas 3al tanzim el-le2a el-bedniya lel-nasal.`
  - ref : مما يعني أنها لا تؤثر على اللياقة البدنية للفرد ولكن على توزيع اللياقة البدنية لنسله.
  - pred: اللي بيعن مش مش مش بتقر النقات على الأسالين البس الدرين الللبس النية اللبسينية الدية الللبسينية الدية الللبسية.
- Franco: `2antam le game3a wisconsin-madison fe 1983 we ba2a ostaz fe kolyet el-teb be game3a wisconsin,`
  - ref : انضم إلى جامعة ويسكونسن-ماديسون في عام 1983 وأصبح أستاذًا في كلية الطب بجامعة ويسكونسن،
  - pred: قانت لمجمع جيمع مون سيوس في سون السبيكون في السبي وستوا في الستوني بيكون في الستوست في الكوني بي بيوستون،
- Franco: `estekhdam 2awa3ed el-nahw el-sa7'7a men 3'eer akhta2 emla2eya beyesahel 3ala el-qara2a yefhamo elly betketbo,`
  - ref : استخدام قواعد النحو الصحيحة من غير أخطاء إملائية بيسهل على القراء يفهموا اللي بتكتبه،
  - pred: استخدم أوا وقعد النوا النوالشوا الشوي الحق من الحقية من اللي بتحق الي الي اللي بيرالية الللي بتقالية الية بية اللللي بي الللي المن اللي المن بية،
- Franco: `*apopi el awal kan ma3geb be amenemhat el talet 3ashan esmo kan menqoush 3ala abo el hol betaa3 amenemhat el talet elly etla2a fe tanis,`
  - ref : *آبيبي الاول كان معجب بامنمحات التالت عشان اسمه كان منقوش على ابو الهول بتاع امنمحات التالت اللي اتلاقي في تانيس،
  - pred: وبيبول الأول كان بعم كان بتعم بتمجم التمن بتتتتتتقل على المن اللمنت المشان اللللي المن التقالي المن المست المنتقالين المن اللمست المنتقالي المن المنت المستقالي الي المنت المنالي المست اللي المنالي المن الللي المنتقالي المنالي الم
- Franco: `w el3ala2a been bolls w elyahoodeya lsa ma7al niza3.`
  - ref : و العلاقة بين بولس و اليهودية لسه محل نزاع.
  - pred: والعلاقة بين السبول والسي والسي والحد والمحدة السعدين السالعدية.
- Franco: `- rush limbaugh yetsadda lel-feizya el-kammet (w-el-e7tibas el-7arary)`
  - ref : - راش ليمبو يتصدى للفيزياء الكمية (والاحتباس الحراري)
  - pred: - روسيل بيجد مجد التسيف المحات المحرية المحرية المتحرية المترية المرية)
- Franco: `- ابداً متاخدش سلاحف من البرية.`
  - ref : - ابداً متاخدش سلاحف من البرية.
  - pred: - بالدم تستخدف من الحصارية من البرات البالبار.
- Franco: `wdah sa3d en 2eta3 elkahraba2 yeb2a a7san bkteer.`
  - ref : وده ساعد إن قطاع الكهرباء يبقى أحسن بكتير.
  - pred: وده سعد إن التقع التقبقى أكبر أكبير أحسن أكبر أحسن أحست.
- Franco: `w tahlil ezay ketafet el kalemat el m7adada betshakel el ma3na aw el noga.`
  - ref : وتحليل كيفية تشكيل خيارات الكلمات المحددة للمعنى أو النغمة.
  - pred: وتالي اللي الكتفات المكتفات المحات المحادة المحادة المحات الجدة المعن الجدة.
- Franco: `we 3ala ragmen en etehad el shareka mertabet be shareka wa7da, el etehad dah momken yekon leeh fero3 keter.`
  - ref : و على الرغم من ان اتحاد الشركة مرتبط بشركة واحدة، الاتحاد ده ممكن يكون ليه فروع كتير.
  - pred: وعلى الجرين مجهات إن هتشكر الده المكن بتحرك مكن الحد يتحركوات ده مكن تحد التركن التحد التكن التحدير.
- Franco: `bs men elmohem nala7ez en 3ashan n2alel elmokhtara de, momken nest5dem hawa2 5aregy (badal elhawa2 elma3ad tadwero) fe an2emat eltakyeef beta3'hom.`
  - ref : بس من المهم نلاحظ إن عشان نقلل المخاطرة دي، ممكن نستخدم هواء خارجي (بدل الهواء المعاد تدويره) في أنظمة التكييف بتاعتهم.
  - pred: بس من المهم المهن النظازين عشان إن الحات المكن الممكن الممكن تخدر المكن الممكن التخدية في المكن المكن المرات المكن المكن المرالت المكن المروات المكن المكن الترية المكن المرية الترية في المكن المكن المرالت المكن المرالت الترالمكن الم.
- Franco: `"7adara 3azima men asia el gadida, el seen sahemit fe tar5 el libs bel aqmesha el 7areiria.`
  - ref : "حضارة عظيمة من اسيا القديمة، الصين ساهمت في تاريخ اللبس بالاقمشة الحريرية.
  - pred: "حدرا عاماز من من السي من السادي السالية السالبية المرية المستخدية في المسترية المرية المستحية.
- Franco: `wsalet el kathafa el sakaneeya le 994.6 nafs fe el meel el mabsoot (378.7/km mabsoot).`
  - ref : بلغت الكثافة السكانية 994.6 نسمة لكل ميل مربع (378.7/كم مربع).
  - pred: وسلت التخفات السية السكن المكنفس الموست المحفي المحست المحست (1999999999999999999999999999999999.
- Franco: `kan men ben 3edad men el2lawe2 el2akthr 2ahmeyya 2aweyet montesa,`
  - ref : كان من بين عدد من الطوايف الأقل أهمية طايفة مونتيسا،
  - pred: كان من بعد من عدد من القال القوقية القتيقية المية وقتيرية ميقوات المية،
