# Error analysis: m2_screen_transformer_ngram

Development split (own split), greedy decoding. Details below are on aligned dev SEGMENTS.

Document level (300 docs): CER=0.9473 (no diacritics 0.9487) WER=1.3073 exact=0.0000
Segment level (5000 segs): CER=1.0185 (no diacritics 1.0202) WER=1.3958 exact=0.0024

## Breakdown (segments)

| subset | n | CER | exact |
|---|---|---|---|
| contains digits (as letters or numbers) | 4462 | 1.0226 | 0.0016 |
| contains a standalone number token | 310 | 1.0476 | 0.0000 |
| no digits | 538 | 0.9572 | 0.0093 |
| has word not in word-vocab (count<5) | 4639 | 1.0216 | 0.0019 |
| all words in vocab | 361 | 0.9480 | 0.0083 |
| len <= 30 chars | 786 | 0.8743 | 0.0153 |
| 31-80 | 2140 | 1.0070 | 0.0000 |
| >80 | 2074 | 1.0347 | 0.0000 |

## Most frequent character errors (reference -> predicted)

- `ي` -> `ا`: 1037
- ` ` -> `ل`: 892
- `ي` -> `ل`: 833
- `و` -> `ا`: 819
- `م` -> `ا`: 772
- `ن` -> `ل`: 772
- `ت` -> `ل`: 728
- `ع` -> `ا`: 723
- `و` -> `ل`: 702
- `ر` -> `ل`: 691
- `ا` -> `ي`: 664
- `م` -> `ل`: 661
- `ب` -> `ل`: 653
- `و` -> ` `: 648
- ` ` -> `ا`: 628
- `ب` -> `ا`: 600
- `ة` -> `ا`: 590
- `ك` -> `ا`: 586
- `ت` -> `ا`: 577
- `ي` -> `م`: 568
- `ر` -> ` `: 546
- `ا` -> `م`: 533
- `ا` -> `ل`: 525
- `ة` -> `ت`: 524
- `ي` -> ` `: 520

Most often missed (deleted): `ا`:2033, ` `:1907, `ي`:1394, `و`:1117, `ل`:1095, `م`:907, `ة`:880, `ن`:847, `ر`:811, `ب`:748, `ت`:746, `ع`:585
Most often spurious (inserted): `ا`:28006, `ل`:26275, ` `:23271, `ي`:12635, `ت`:11898, `م`:11641, `و`:9836, `ن`:8450, `ب`:6454, `ر`:4987, `ع`:4761, `س`:4756

## Worst segments (highest per-segment CER; may include misalignments)

- Franco: `21)`
  - ref : 21)
  - pred: 1921212121212121212
- Franco: `9. 9, 10.`
  - ref : 9، 10.
  - pred: (.................. 1.1.1.1.1.
- Franco: `kol fe nafs el wa2t 7awaly el dohr`
  - ref : اشرب ماء كتير
  - pred: كل في النفس الحوال النفس الدول النفس الدوقت الحوالي الدولي الدول
- Franco: `benzwaat el soda momken yesabab adar 3ala shakl tafa3olat 7asaseya, welte7ab el geld, w ta2seerat ganebya saghyra tanya.`
  - ref : في أي حال، لازم نلتزم بالجرعات المعتمدة اللي هي آمنة.
  - pred: بنشات التابنير التابب التابير والتفع التابب والتانية والتفاب التانية والتابب والتانية، والتانية والتابب والتفعل والدرات والتانية والتانية التالتابير والتانية والتفعلات والد، والتالتانية.
- Franco: `(wakala 7maya el be2a) (pdf — 126.14 kb)`
  - ref : كيماويات في مياه الأمطار
  - pred: والحمية 19 بيقال بيقا كبية 1999 19999999 1999999999998 199999999998 199999
- Franco: `44 bc: marcus tullius cicero;`
  - ref : ٤٤ قبل الميلاد:
  - pred: كلي بيروس مارويس توليرويرويس مايرويس توليرويرويب
- Franco: `aw mhc,`
  - ref : أو MHC،
  - pred: أو مهو مهو مهو مهو مه
- Franco: `es2al > 2ayid >`
  - ref : SQL > قيد >
  - pred: اسال قال قال قال قايد قال قاليد قا
- Franco: `w t5ayyal ba2a...`
  - ref : وتخيل بقى...
  - pred: وتقل بقى..............................
- Franco: `betshmel el wasayel el tanya lel t7'ameem fel 3'edad el tayoor ezl el 7asharat est5daman el mobeydat el 7ashara, w est5dam el 2'a2'eer le t5'weef el tayoor,`
  - ref : يعزز الجهاز فريق السلامة وبرنامجهم الخاص بمخاطر اصطدام الطيور/الحياة البرية بالطائرات،
  - pred: بتشمل التشمير التشمير التشميور التشميور التشم التشرانية، والتشرانية التشم التحصية التالت التحصيد الت التحرات التالت التحصية التالت التحرالت التالتالت التحصيد الت التالت التحرالت التالتالت التالتالتخر، الت الت التحصيد الت التالت التحرالت التالتالت التالتالتالت
- Franco: `taba2an lmoshro3 beta3 eesha,`
  - ref : طبقاً لمشروع ايشا،
  - pred: تبابان لمشروع لمشروع لمشان بتع ابتاع لمشروع المشروع المش
- Franco: `mafeesh mo5tara.`
  - ref : مفيش مشكلة.
  - pred: مفيش مفيش مفيش مفيش مفيش مفيش مفي.
- Franco: `3ageb'ak el feedeo sawwar nebooton?`
  - ref : عجبك فيديو صور نبتون؟
  - pred: عاجبوا البوتونيديو فيديون السبور فيونيون السبونيو في السبونيو فيون
- Franco: `w1 aw v2,`
  - ref : W1 أو V2،
  - pred: و أو أو أو أو أو أو أو أو 
- Franco: `momken testa5dem rasaha 3ala el-2a5r,`
  - ref : ربما رأسًا على عقب،
  - pred: ممكن تستخدم رستخدم على القدم القدم القدم على القدم القر،

## Random incorrect segments

- Franco: `"jem" w "scout" bey5asbo "dill",`
  - ref : "جم" و"سكاوت" بيصاحبوا "ديل"،
  - pred: "بوتجديل وتجيليل بوتجزا بيوتجيل بوتجيل بوا بوتجزا بوا بيلكوا 
- Franco: `el 2asolyeen el deenyeen,`
  - ref : الأصوليين الدينيين،
  - pred: القالين الدين الينين،
- Franco: `magmo3a edarat el arady el mostadama fe taumarunui fe 3am 2002.`
  - ref : مجموعة إدارة الأراضي المستدامة في تاومارانوي في عام 2002.
  - pred: مجمجموعة الأرات في المجموعة الأرات الأرادات في المستدامة الأرادي في المستدات المستدي المارات في المستدي المارا
- Franco: `b3d el-anwa3 by5sro el-3'deed mn el-7rashf mn bot'a 3la agn7tha,`
  - ref : بعض الأنواع تفقد العديد من الحراشف من بقع على أجنحتها،
  - pred: بعد الأنوا العد العد من العد بيد من العلى العلى العلى بيد من العلى الحرسرواشف العد بوالع من العلى الحرسروا،
- Franco: `springfield - a3'lnet el-sayeda el-ola laura lynn ryan en elinois heya wa7da men sab3 welaiaat bet2adem barnamaj headsup!`
  - ref : سبرينجفيلد - أعلنت السيدة الأولى لورا لين ريان أن إلينوي هي واحدة من سبع ولايات تقدم برنامج HeadsUp!
  - pred: سبرين النواحدة السبرية لنواحدة لسبرية لنواحدة لنوات السبرية السبرية واحدة النوات السبرية النوات السبرية النوات الساحدة النوامن الساحدة الية بريالنوات السبع النوات المن الساحدة الية والسية السية والية بريال
- Franco: `kan elmafrood kol welaaya t7addad ezay htetm 3amleya el-tesdeeq.`
  - ref : كان المفروض كل ولاية تحدد إزاي هتتم عملية التصديق.
  - pred: كان المفروض التحدد التحدد التحددد التحدد التحددد التحددد والتحدد التسلية والية والتحددددددد الية والتحددددددد الية
- Franco: `etla2 elbyer elma7fora elnaharda byethbet elta3awon elnaje7 le oukrania ma3 elshoraka2 el2ajaneb.`
  - ref : إطلاق البير المحفورة النهارده بيثبت التعاون الناجح لأوكرانيا مع الشركاء الأجانب.
  - pred: اتلبير النية النية المعارضة النية النية المع النية المع النية النية المع النية النية الشركة النية المع الشرانية التعانية المع الشرانية المع التالشرانية المع التالشرا
- Franco: `new york: scribner, 1958 - 1964.`
  - ref : نيويورك: سكريبنر، 1958 - 1964.
  - pred: نيوركسبنيو 19999999999999999999999999999999999999999999999999
- Franco: `laken 200 nagem zay dol ma3roof enhom mawgooden fe magra darb el tabana.`
  - ref : بس 200 نجم زي دول معروف إنهم موجودين في مجرة درب التبانة.
  - pred: لكن نهم نهم إنهم التاب دروف مجودروف التابناجول دروفي مجول مجودرول مجودروف التاب مجولتاجودرة.
- Franco: `kent ba7awl athabt nafsi w ana sa2e2, 3ashan mtkhbesh fe 7ad.`
  - ref : كنت بحاول أثبت نفسي وأنا سايق، عشان متخبطش في حد.
  - pred: كنت بحاول أنا أشانت فسي أنا بت عشان فسي حد.
- Franco: `dah elly hay5tef entebahom w y7'tfz bey khlal 5etabk.`
  - ref : ده اللي هيخطف انتباههم ويحتفظ بيه خلال خطابك.
  - pred: ده اللي هي هيبيتف إنتبي إنتابي والللي بيتف بيتابي والللي بيتف بي ك.
- Franco: `el fnoon el mar2eya: el ta3beer el fany`
  - ref : الفنون المرئية: التعبير الفني
  - pred: الفنون المرجعبية: الفنون الفنون الفنونية: الفنونية: الفنونية: الفنية: ال
- Franco: `2tkd enk b7snn sha5l el shagra b3naya.`
  - ref : تأكد إنك بتحسن شكل الشجرة بعناية.
  - pred: نكد شخل إنك بعناية شاية شخل بعناجرة شاية شغية.
- Franco: `menhom el-e7'raag w-el-5of men el-esaba tany w-el-5of men e7'rarat el-mahkama elly ghalban betf7as w-betdayen selook el-d7eya w-tar5'ha.`
  - ref : بما في ذلك الإحراج والخوف من الإصابة مرة أخرى والخوف من إجراءات المحكمة التي غالباً ما تفحص وتدين سلوك الضحية وتاريخها.
  - pred: من الإنهم البتاراج اللبتارات وفي البتان وكمان البتارات وفي البتارات وكمن البتان البتارات وف المن البتارات وك المن البتالبت وفي المن البتالبت المن البتالبتارات وك المن البتالمن البتالبة.
- Franco: `w et2ases fe 2april 2006 3ala 2eed michael hussey (mo2asas right media,`
  - ref : و اتأسس في ابريل ٢٠٠٦ على ايد مايكل هوسي (مؤسس ريت ماي تيتشرز و ريت ماي بروفيسورز دوت كوم)،
  - pred: واتشيل اتشيل في الريد مواسيلة مواسيد على مواسيد مواسية،
