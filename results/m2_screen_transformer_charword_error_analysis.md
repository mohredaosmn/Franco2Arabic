# Error analysis: m2_screen_transformer_charword

Development split (own split), greedy decoding. Details below are on aligned dev SEGMENTS.

Document level (300 docs): CER=0.9530 (no diacritics 0.9544) WER=1.3833 exact=0.0000
Segment level (5000 segs): CER=0.9984 (no diacritics 1.0000) WER=1.4248 exact=0.0012

## Breakdown (segments)

| subset | n | CER | exact |
|---|---|---|---|
| contains digits (as letters or numbers) | 4445 | 1.0090 | 0.0007 |
| contains a standalone number token | 378 | 1.1313 | 0.0000 |
| no digits | 555 | 0.8444 | 0.0054 |
| has word not in word-vocab (count<5) | 4649 | 1.0086 | 0.0006 |
| all words in vocab | 351 | 0.7324 | 0.0085 |
| len <= 30 chars | 811 | 0.6393 | 0.0074 |
| 31-80 | 2070 | 0.8869 | 0.0000 |
| >80 | 2119 | 1.0772 | 0.0000 |

## Most frequent character errors (reference -> predicted)

- `ي` -> `ا`: 1222
- `و` -> `ا`: 1179
- ` ` -> `ل`: 1172
- `و` -> `ل`: 1023
- `ي` -> `ل`: 1018
- `ر` -> `ل`: 936
- `ت` -> `ل`: 923
- `و` -> ` `: 921
- `ب` -> `ل`: 920
- `ي` -> `م`: 823
- `ع` -> `ا`: 788
- `ب` -> `ا`: 788
- `م` -> `ا`: 782
- `ة` -> `ن`: 778
- `ا` -> `ي`: 765
- ` ` -> `ا`: 752
- `ن` -> `ل`: 740
- `د` -> `ل`: 740
- `ك` -> `ا`: 727
- `ت` -> `ا`: 690
- `ر` -> ` `: 669
- `س` -> `ل`: 663
- `ف` -> `ل`: 658
- `ة` -> `ي`: 657
- `أ` -> `ا`: 645

Most often missed (deleted): `ا`:1687, `ي`:1081, ` `:1049, `ة`:1013, `و`:1000, `ت`:691, `ل`:690, `ن`:629, `م`:628, `ر`:616, `ب`:597, `ه`:450
Most often spurious (inserted): `ا`:34759, `ل`:31529, ` `:24932, `م`:14931, `ي`:12309, `ن`:9004, `ت`:8885, `و`:6448, `ع`:4304, `ر`:3960, `ب`:3925, `د`:3382

## Worst segments (highest per-segment CER; may include misalignments)

- Franco: `dah`
  - ref : ده
  - pred: ده ههههها هي هده ه
- Franco: `[1]`
  - ref : [1]
  - pred: م191919198 1999999
- Franco: `w fe el-nehya el-khaleya el-mansoga bet5ale2 sajada fareda men nafsa.`
  - ref : 7، 257 - 267
  - pred: وفي النياها الخليات الخليا المن الأجدات المن الجدانات من الفسادة.
- Franco: `3amlet burger men dod el da7'en w delwa2ty motawfer fe aktar men 1000 supermarket fe beljeeka w holanda w almanya.`
  - ref : اتعرض في 2013، كان بتمن 330,000 دولار.
  - pred: علم بيرج من الدروج من المن في الواد والمان في والمن والتري في والمن المركتر في والمن المن التري والمن في المن المتري المن التري المن المن التري في المن المري الت المن المن التري المركتر في المن 
- Franco: `"shabab el naharda mensaqemeen ben elly 3and'hom foras aswa2,`
  - ref : بس في السنين اللي بعدها،
  - pred: "شباب النهارد النهم الين مناسم بين الللي بين عندوا من اللي من معن اللي من اللسفروق مع الي من الي من مندوسا فر
- Franco: `h. eberly.`
  - ref : إيبرلي.
  - pred: هههههههههه........ البريبيريل.
- Franco: `ba3deen, mithradates kan beyesta5fa men el-romany elly kan 3andoh ragel most3abd k-malek.`
  - ref : قد يشير الاسم سيرفيوس إلى وضعه كعبد.
  - pred: بعد المتريد متشري كان من كان اللجاب من اللجاع الللي من اللجمن اللي الللجمع الي اللي المن الي اللمن الي بي المن الجدي الي المن الي المن الي المن الي المن
- Franco: `momken yeta7mal 3ajeena a2al men mobaradat amd beta3et "3ala2 el-kelbes w laf el-rafe3a" aw mobaradat intel beta3et "el-daboos el-arba3a el-daaf3".`
  - ref : مبرد AMD بيلمس تقريباً ثلثين مفرش الحرارة.
  - pred: ممكن يتحات المعاج العاجن المع البات بتعد المد الفرات بتع المد المع المد الفرات بتع المد المد الفرال العال المد البالتعالين المد المد الفرالبالت العالمد المد البالت المعالية.
- Franco: `e7na bn2dm aktar mn mrd n2afda 3la batagwnya - khbra2 alsfr bta3tna h2dm lk bab t2dr mnk 3'ysh t2gryba alakl wal2ghany walt2alyd bta3t abna2 3mwmnta fe waldfa,`
  - ref : لو لسه ماسمعتش كفاية عشان تتواصل معانا وتبدأ في تخطيط رحلتك الحلم،
  - pred: إحنا بنا مدم من من أكتر في من الجد بتقد الم العلى المن الأكل بتر بتقد المن الكل بين المن المن بتقدر الكل بين ال بتنالمن المن الكل بين بي المن المن المن المنالكبية بتر بتر المن المن المن المنالكبية بي ال المن بترالمن المن الكبي ال بترين المن المن المن المن بتقدرية 
- Franco: `27;`
  - ref : 27؛
  - pred: قح حقى 202
- Franco: `elkatb: linda ross tel: 1300 133 100`
  - ref : تليفون: ١٣٠٠ ١٣٣ ١٠٠
  - pred: الكتب الدرين سرور ستع 10 10 10 1010 10 10 1010 1010 1010 10 10 1010
- Franco: `2000؛`
  - ref : 2000؛
  - pred: 2000000000000000000
- Franco: `elpolypat wel7'alaab 3ndhom 3laqa takafeya: el7'alaab btzwd elpolypat beltaqa, welpolypat btzwd el7'alaab bmwtn w thany 2oksyd elkarbwn.`
  - ref : الزوكزانثيلا كمان بتدي الشعاب المرجانية ألوانها الزاهية.
  - pred: البيولوات بيحول البيا عند بيقول بتقى البالت والمقال بتكون البتوات البتحد البية التقل البالت التوالبالت البية التكوان البية التالبية التوالتبية التحدية البية البية التكوالبية التالبية التالمن البية التالبية.
- Franco: `el-doktora sahra long bet2ol en el-sayedat kaman me7tage`
  - ref : الموضوع عبارة عن خطوات صغيرة."
  - pred: الدكتور شر الب إن الجن البقول الجد التحت الجيد متحتية الجية المست المحت الجية المتجية المتحدية المي
- Franco: `"a3teqed en elta7'eer hynazer lelwara2 w2awel en 6oyoor elsamman el7agel kant 7aga kwayesa leterbeya elmawashi — sawaa' fe elardeyya el3amma aw el5asa",`
  - ref : شافوا قيود رعي أكتر في الغرب الأمريكي. الأرباح قليلة، وأسعار اللحوم قليلة،
  - pred: "عالتقديد إن الحتيات الحراجة إن المرا المرية المواجية الموالية الموالي الموالي الأو المرية الموالية المنت المحاجة المية الموية المنت المرية المنت الموالية المسية الأوالية المية المرية المنت المية المنت المسية الية المية المرية المية المنتوالية المية المي

## Random incorrect segments

- Franco: `fel 3aalam el 7a2ee2y, mesh fe nezam zay da.`
  - ref : في العالم الحقيقي، مثل هذا النظام غير موجود.
  - pred: في العملام الحقية في مش في زي مش زي زي زي زي منظا.
- Franco: `amma balnesba lel2akhlak, ana ded ay 7aga feha khada3 aw nsb, zy elte7areb eldrawy welrasha wel3onf.`
  - ref : أما بالنسبة للأخلاق، فأنا ضد أي حاجة فيها خداع أو نصب، زي التهرب الضريبي والرشوة والعنف.
  - pred: أما بالناس بلكل الأي الكله الكله، حاجة أي أي أي أي أي أي أي أي أي أو أي أي أي أو العالدر البعالالينا المنالحاجة البعد الفي المنالت البعدرينال.
- Franco: `w el7'6r.`
  - ref : والحظر.
  - pred: والحريل الرح.
- Franco: `- w akheeran, eftakry ennak tashge3y el ganab elkhyaly 3andhom bel la3b w el mor7.`
  - ref : - وأخيراً، افتكري إنك تشجعي الجانب الخيالي عندهم باللعب والمرح.
  - pred: - والكران، هيفرك، إنك تكريك تفر بنك المع المي بنا العند العندهم العن العالم العن العالمي العن العالمية.
- Franco: `we-be7es keter men el-balagha el-mo3asereen enohom et3'a2bo bel-3eqab be-3'eer 3adel we-mota3'adder.`
  - ref : ويشعر العديد من البالغين المعاصرين أنهم تعرضوا للعقاب بشكل غير عادل ومتكرر.
  - pred: وبحسيح من من من الجرب العاد المن العابر العاد المنهم بتعرض العالم العالم العالبين العد المنها بيعالم.
- Franco: `el kalam dah kollo et2al fe egtema3 been ra2ees el wozara2 w wazeer el zera3a w na2eb wazeer el zera3a,`
  - ref : الكلام ده كله اتقال في اجتماع بين رئيس الوزراء ووزير الزراعة ونائب وزير الزراعة،
  - pred: الكل ده كلول ده كلول في التقر وزي وربيع الزري وزي الزرازي الأوزر الأوالزي الأورالزي الأوالعرازية،
- Franco: `bare2asa eldoctor amany elserasawy,`
  - ref : برئاسة الدكتورة أماني السرساوي،
  - pred: براس الدكتور الدكتور ميانية السية،
- Franco: `eldawgh' how alah bt5'6 elgaz (elswa2l lly bt5'6) 3shan tzood eldght bt3'ha.`
  - ref : الضاغط هو آلة بتضغط الغاز (السوائل اللي بتتضغط) عشان تزود الضغط بتاعه.
  - pred: الدواجه هو هو هو الجز بتخل الجز الزازوات الجد عشان التخلي التشغل بتتتت عشان التخد الي التتتبالي عشان الت التتتتخد الي الت التتجدوال
- Franco: `- e7tare7 el7agat bas lama te7tajaha beged`
  - ref : - اشتري الحاجات بس لما تحتاجها بجد
  - pred: - حتراج الحتاجة بس لما بس لما بس بحدة بس بحتجة
- Franco: `el mhandes ashraf nweir rayyes slta l'tyaran lmadany 2al en sharikat masr l'l-6eyaran hykon l'lmas2ola 3an l'tshghyl l'awl l'matar,`
  - ref : المهندس أشرف نوير رئيس سلطة الطيران المدني قال ان شركة مصر للطيران هي اللي هتكون مسئولة عن التشغيل الأول للمطار،
  - pred: المهند شارف شرف شرف الني المسار المسترية المستخدار المست المستخدار المسية الللمن الأست المرية الللمست المنية التنية المست المرية اللمن الت المست المنية المن الت المنية المست المرية الللية المن الت المنية المست الية المرية
- Franco: `bs bdaragat mokhtalafa.`
  - ref : بس بدرجات مختلفة.
  - pred: بس برضات مخطفة كلة.
- Franco: `- el defaa ba2a hyesafro mahmoud el wansh w mahmoud 3ala2 w baher el mohamedy w yaser 3ebrahim w ayman ashraf w kareem hafez w omar gaber w omar kamal.`
  - ref : - الدفاع بقى هيسافروا محمود الونش ومحمود علاء وباهر المحمدي وياسر إبراهيم وأيمن أشرف وكريم حافظ وعمر جابر وعمر كمال.
  - pred: - الفضاء بقى بقى مشرف مهم مشرف والمهم والأمرار والمهم والأمرا والعاد والمهم والأشر والمهم والمهم والعارية والمهم والمهم والمهم والأرية.
- Franco: `ana sammet el-athath 3ashan yekoun mot7arak w mot3added el-2ghrad,`
  - ref : سكايت بورد قديم دلوقتي بيحتوي على مفكاتنا،
  - pred: أنا مستمات الهات عشان عشان عشان والمحد والمركون والمحد والمرض والمح الجديد والمرات والمريك،
- Franco: `byer el3asal beta3 mil da bey2olou 3aleh eno zahra gografeia ghareeba aktashfha mil woters fe ardo 2areb mn ellensberg fe washenton.`
  - ref : بير العسل بتاع ميل ده بيقولوا عليه إنه ظاهرة جغرافية غريبة اكتشفها ميل ووترز في أرضه قريب من إلينسبرج في واشنطن.
  - pred: بير العلاس العب ده العتب من المن المن المن الجروري في المن الجروا في المن الجروات المن المن الجرية بين التوالجرية.
- Franco: `el 3alam el amreeky mohem gedan le2noh byrmz lel 7okoma el mostakella kma howa mawsoof fe dostor el welaayat el mot7eda.`
  - ref : العلم الأمريكي مهم للغاية لأنه يرمز إلى الحكومة المستقلة كما هو موضح في دستور الولايات المتحدة.
  - pred: العلم المركمية المهم جدم المهم الحكون الموا المحكوات في الموات الموالي الموالت الموالتكون الموالية الموالت الموالموالت الموالموالية.
