# Error analysis: m2_final_lstm_ngram

Development split (own split), greedy decoding. Details below are on aligned dev SEGMENTS.

Document level (300 docs): CER=0.1467 (no diacritics 0.1454) WER=0.2493 exact=0.0000
Segment level (5000 segs): CER=0.1414 (no diacritics 0.1400) WER=0.2562 exact=0.2860

## Breakdown (segments)

| subset | n | CER | exact |
|---|---|---|---|
| contains digits (as letters or numbers) | 4445 | 0.1395 | 0.2666 |
| contains a standalone number token | 378 | 0.1282 | 0.2090 |
| no digits | 555 | 0.1687 | 0.4414 |
| has word not in word-vocab (count<5) | 4649 | 0.1438 | 0.2547 |
| all words in vocab | 351 | 0.0788 | 0.7009 |
| len <= 30 chars | 811 | 0.1221 | 0.5425 |
| 31-80 | 2070 | 0.1445 | 0.3319 |
| >80 | 2119 | 0.1412 | 0.1430 |

## Most frequent character errors (reference -> predicted)

- `ا` -> `أ`: 183
- `ا` -> `ي`: 176
- `ا` -> `إ`: 174
- `ا` -> `ة`: 155
- `ي` -> `ا`: 145
- `ا` -> `م`: 142
- `م` -> `ا`: 113
- `ل` -> `ن`: 111
- `ل` -> `ي`: 111
- ` ` -> `ا`: 108
- `ا` -> `و`: 106
- `ا` -> `ل`: 106
- `ا` -> `ب`: 105
- ` ` -> `ل`: 98
- `ا` -> `ت`: 97
- `ا` -> `ن`: 95
- `ي` -> `م`: 92
- `ط` -> `ت`: 90
- `ل` -> `ت`: 89
- `ل` -> ` `: 89
- `و` -> `ي`: 89
- `ن` -> `ي`: 87
- `ي` -> `و`: 86
- `ل` -> `ا`: 85
- `ة` -> `ت`: 85

Most often missed (deleted): `ا`:2243, ` `:1941, `ي`:1362, `ل`:1287, `ت`:769, `و`:761, `م`:748, `ن`:703, `ة`:624, `ر`:571, `ب`:547, `ع`:460
Most often spurious (inserted): `ا`:1159, ` `:500, `ي`:476, `ل`:428, `و`:329, `ت`:310, `م`:283, `ب`:281, `ع`:225, `ن`:224, `د`:151, `ة`:148

## Worst segments (highest per-segment CER; may include misalignments)

- Franco: `w fe el-nehya el-khaleya el-mansoga bet5ale2 sajada fareda men nafsa.`
  - ref : 7، 257 - 267
  - pred: وفي النهاية الخلايا المنسوجة بتخلق سجادة فريدة من نفسها.
- Franco: `ma3 en lesa bader enna n7add etjahat fe columbia elbritania, o'gorman rakez 3ala wogood ertebat ben elmatar we el7`
  - ref : ديدان الحلق ممكن يكون ليها دور في تسهيل العدوى عن طريق تدمير جذور الكرمات.
  - pred: مع إن لسه بدر إننا نحدد اتجاهات في كولومبيا البريطانية، أوغورمان ركز على وجود ارتباط بين المطر والحركة المتحدة المتعلقة بالمواد المتعلقة بالمواد المتعلقة بالمواد المتعلقة بالمواد المتعلقة بالموا
- Franco: `momken yeta7mal 3ajeena a2al men mobaradat amd beta3et "3ala2 el-kelbes w laf el-rafe3a" aw mobaradat intel beta3et "el-daboos el-arba3a el-daaf3".`
  - ref : مبرد AMD بيلمس تقريباً ثلثين مفرش الحرارة.
  - pred: ممكن يتحمل عجينة أقل من مبردات AMD بتاعة "علاء الكلبس ولف الرفيعة" أو مبردات إنتل بتاعة "الدبوس الأربعة الدافع".
- Franco: `3amlet burger men dod el da7'en w delwa2ty motawfer fe aktar men 1000 supermarket fe beljeeka w holanda w almanya.`
  - ref : اتعرض في 2013، كان بتمن 330,000 دولار.
  - pred: عملت برجر من ضد الدهن ودلوقتي متوفر في أكتر من 1000 سوبرماركت في بلجيكا وهولندا وألمانيا.
- Franco: `e7na bn2dm aktar mn mrd n2afda 3la batagwnya - khbra2 alsfr bta3tna h2dm lk bab t2dr mnk 3'ysh t2gryba alakl wal2ghany walt2alyd bta3t abna2 3mwmnta fe waldfa,`
  - ref : لو لسه ماسمعتش كفاية عشان تتواصل معانا وتبدأ في تخطيط رحلتك الحلم،
  - pred: إحنا بنقدم أكتر من مرض نقافة على باتاجونيا - خبراء السفر بتاعتنا هقدم لك باب تقدر منك عيش تجربة الأكل والأغاني والتقاليد بتاعة أبناء عمومنتا في والدفا،
- Franco: `|7'amell w tekhzeen elseg'lat||`
  - ref : |تحميل وتخزين السجلات||
  - pred: |حمل وتخزين السجلات||المناطق المتعلقة بالمناطق المتعلقة بال
- Franco: `elpolypat wel7'alaab 3ndhom 3laqa takafeya: el7'alaab btzwd elpolypat beltaqa, welpolypat btzwd el7'alaab bmwtn w thany 2oksyd elkarbwn.`
  - ref : الزوكزانثيلا كمان بتدي الشعاب المرجانية ألوانها الزاهية.
  - pred: البوليبات والطحالب عندهم علاقة تكافية: الطحالب بتزود البوليبات بالطاقة، والبوليبات بتزود الطحالب بموطن وثاني أكسيد الكربون.
- Franco: `ba3deen, mithradates kan beyesta5fa men el-romany elly kan 3andoh ragel most3abd k-malek.`
  - ref : قد يشير الاسم سيرفيوس إلى وضعه كعبد.
  - pred: بعدين، ميثرادات كان بيستخدم من الروماني اللي كان عنده راجل مستعبد كملك.
- Franco: `w mezeyg men el-etnein.`
  - ref : هي بتقول.
  - pred: ومزيج من الاتنين.
- Franco: `elkatb: linda ross tel: 1300 133 100`
  - ref : تليفون: ١٣٠٠ ١٣٣ ١٠٠
  - pred: الكاتب: ليندا روس تيل: 1300 133 100
- Franco: `"shabab el naharda mensaqemeen ben elly 3and'hom foras aswa2,`
  - ref : بس في السنين اللي بعدها،
  - pred: "شباب النهاردة منسقمين بين اللي عندهم فرص أسوأ،
- Franco: `lel-etla3 3ala el-nuskha el-tibety el-m7'datha lel-maytha2, yerja 2ezyaret: https://www.bod.asia/about-`
  - ref : للاطلاع على النسخة التبتية المحدثة للميثاق، يرجى زيارة: https://www.bod.asia/about-
  - pred: للإطلاق على النسخة التبتية المحدثة للميثاق، يرجى إزاي تتبس://www.bod.asia/about-asia/about-asia/about-asia/about-asia/about-asia/about-asia/about-asia/about-asia/about-asia/a
- Franco: `ta2lyl tkrar wshda elsoda3 elnasfy`
  - ref : بعض الاقتراحات تشمل:
  - pred: تقليل تكرار وشدة الصداع النصفي
- Franco: `2ammel ta2er el-seesken el-5as be-mayet dafya khalya men el-kloor lel-est7mam be-entemaam. el-ba3d kaman byfaddal enohom yetrshooh be-razaz nabaty.`
  - ref : تؤدي النظافة غير المناسبة وظروف المعيشة غير الصحية إلى مشاكل صحية معينة.
  - pred: قم بتأمل طائر السيسكين الخاص بمياه دافية خالية من الكلور للاستحمام بانتظام. البعض كمان بيفضل إنهم يترشوه برذاذ نباتي.
- Franco: `ana weselt le dor el-botola fel-wa2t el-monaseb.`
  - ref : وكمان كان متقن لدوره جداً.
  - pred: أنا وصلت لدور البطولة في الوقت المناسب.

## Random incorrect segments

- Franco: `ana mesh la3ba fe eedo, ana bany adam zyeeh, w ly 7o2o9 w 3alya wagibat.`
  - ref : أنا مش لعبة في إيده، أنا بني آدم زيي زيه، ولي حقوق وعلي واجبات.
  - pred: أنا مش لعبة في إيده، أنا بني آدم زييه، ولي حقوق وعليا واجبات.
- Franco: `dah by5lyhm yfkrw iza elbtl elkhar2 bta3hom hyfdl yndmg b3nf aw bslm m3 btl tany.`
  - ref : ده بيخليهم يفكروا إذا البطل الخارق بتاعهم هيفضل يندمج بعنف أو بسلام مع بطل تاني.
  - pred: ده بيخليهم يفكروا إذا كان البطل الخارق بتاعهم هيفضل يندمج بعنف أو بسلم مع بطل تاني.
- Franco: `- abadan, hya galt kaman enaha 3omraha ma kanat kasharya, ya3ny mesh ba3et masayel w kabba.`
  - ref : - أبداً، هي قالت كمان إنها عمرها ما كانت كشرية، يعني مش بتاعة مشاكل وكآبة.
  - pred: - أبداً، هي قالت كمان إنها عمرها ما كانت كشرية، يعني مش بعتت مشاكل وكابة.
- Franco: `bet5ale2 el-thoroof el-mothalya le zohoor sar6anat el-gild w tesbetetha'".`
  - ref : بتخلق الظروف المثالية لظهور سرطانات الجلد وتثبيتها'".
  - pred: تخلق الظروف المثالية لظهور سرطانات الجلد وتثبتها'".
- Franco: `esm el mohameen fe canada eh?`
  - ref : اسم المحامين في كندا ايه؟
  - pred: اسم المهمين في كندا إيه؟
- Franco: `- باديش بيرجستراسه، واللي مزارع الكروم فيها بتكمل مزارع منطقة هيسيش بيرجستراسه الصغيرة.`
  - ref : - باديش بيرجستراسه، والتي تعد مزارع الكروم فيها استمرارًا لمزارع منطقة هيسيش بيرجستراسه الصغيرة.
  - pred: - باديش بيرجستراسه، واللي مزارع الكروم فيها بتكمل مزارع منطقة هيسيش بيرجستراسه الصغيرة.
- Franco: `wtwleed el-9'awa2em m3a 9'adra el-ipad 3la qra2't el-3'anaser fe el-9'awa2em de wel-taqweemat,`
  - ref : وتوليد القوائم مع قدرة الآيباد على قراءة العناصر في القوائم دي والتقويمات،
  - pred: وتوليد القوائم مع قدرة الآيباد على قراءة العناصر في القوائم والتقويمات،
- Franco: `nermeen: begad?!`
  - ref : نيرمين: بجد؟!
  - pred: نرمين: بجد؟!
- Franco: `low7ato kant beterkez 3ala 3anaser jaweya zay el fog we el gohor we el dhabab le zeyada we takmel el e7sas be 3amlo.`
  - ref : لوحاته كانت بتركز على عناصر جوية زى الضباب والسحاب والضباب لزيادة وتكملة الإحساس بعمله.
  - pred: لوحاته كانت بتركز على عناصر جوية زي الفوج والغهور والضباب لزيادة وتكمل الإحساس بعمله.
- Franco: `mesh 3'areeb en sa7eb el shareka howa elly bey2tare7 el etehad dah we beyebtdy yenazemo.`
  - ref : مش غريب ان صاحب الشركة هو اللي بيقترح الاتحاد ده و بيبتدي ينظمه.
  - pred: مش غريب إن صاحب الشركة هو اللي بيقترح الاتحاد ده وبيبتدي ينظمه.
- Franco: `wa7ed bey7'toy 3ala yod w eltany betetdadlo yod 3ashan yb2a maghzy.`
  - ref : واحد بيحتوي على يود والتاني بيتضاف له يود عشان يبقى مغذي.
  - pred: واحد بيحتوي على يود والتاني بيتضافلوا يود عشان يبقى مغذي.
- Franco: `a3'6a2 "hosek" 3ayzeen yemne3o dah mn enoh y7'sl.`
  - ref : أعضاء "هوسيك" عايزين يمنعوا ده من إنه يحصل.
  - pred: أعضاء "هوسك" عايزين يمنعوا ده من إنه يحصل.
- Franco: `المواد: فنون ودراسات اجتماعية`
  - ref : كى جى، ١، ٢، ٣، ٤، ٥ العنوان: مشروع فني ليوم ٤ يوليو
  - pred: المواد: فنون ودراسات اجتماعية
- Franco: `mesh da moshaweq gedan?`
  - ref : أليس ذلك مثيرًا؟
  - pred: مش ده مثير جداً؟
- Franco: `elnas bet2ol en elmas2oleen elbritanyeen elly kanoh metawajedeen fe elhend fe elqarn eltes3'aa3ashar kanoh bey5'alet bwdret elkinine,`
  - ref : الناس بتقول إن المسؤولين البريطانيين اللي كانوا متواجدين في الهند في القرن التاسع عشر كانوا بيخلطوا بودرة الكينين،
  - pred: الناس بتقول إن المسؤولين البريطانيين اللي كانوا متواجدين في الهند في القرن التاسع عشر كانوا بيخلط بودرة إلكينين،
