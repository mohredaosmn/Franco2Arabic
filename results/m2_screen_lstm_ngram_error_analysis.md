# Error analysis: m2_screen_lstm_ngram

Development split (own split), greedy decoding. Details below are on aligned dev SEGMENTS.

Document level (300 docs): CER=0.2003 (no diacritics 0.1991) WER=0.3887 exact=0.0000
Segment level (5000 segs): CER=0.1889 (no diacritics 0.1877) WER=0.3860 exact=0.1070

## Breakdown (segments)

| subset | n | CER | exact |
|---|---|---|---|
| contains digits (as letters or numbers) | 4445 | 0.1877 | 0.0891 |
| contains a standalone number token | 378 | 0.1988 | 0.0503 |
| no digits | 555 | 0.2069 | 0.2505 |
| has word not in word-vocab (count<5) | 4649 | 0.1917 | 0.0843 |
| all words in vocab | 351 | 0.1145 | 0.4074 |
| len <= 30 chars | 811 | 0.1787 | 0.2935 |
| 31-80 | 2070 | 0.1873 | 0.1242 |
| >80 | 2119 | 0.1904 | 0.0189 |

## Most frequent character errors (reference -> predicted)

- `ص` -> `س`: 344
- `ض` -> `د`: 342
- `ط` -> `ت`: 320
- `ا` -> `ة`: 306
- `ا` -> `أ`: 232
- `ق` -> `ك`: 227
- `ا` -> `ي`: 226
- `ا` -> `إ`: 213
- `س` -> `ص`: 182
- `ي` -> `ا`: 171
- `أ` -> `ا`: 163
- `ة` -> `ت`: 160
- `ة` -> `ا`: 152
- `ت` -> `ط`: 151
- `ا` -> `م`: 144
- `ا` -> `و`: 138
- `ل` -> `ن`: 134
- `م` -> `ا`: 124
- `ح` -> `ه`: 122
- `ا` -> `ن`: 122
- ` ` -> `ا`: 120
- `ق` -> `ج`: 119
- `ل` -> `ي`: 117
- `ي` -> `و`: 113
- `ا` -> `ب`: 110

Most often missed (deleted): `ا`:3663, ` `:2161, `ي`:1923, `ل`:1441, `و`:974, `م`:857, `ت`:829, `ة`:761, `ن`:761, `ر`:610, `ب`:580, `ع`:565
Most often spurious (inserted): `ا`:2193, ` `:904, `ل`:861, `ي`:825, `و`:665, `م`:630, `ت`:487, `ن`:399, `ب`:372, `ع`:336, `ة`:283, `ق`:275

## Worst segments (highest per-segment CER; may include misalignments)

- Franco: `w fe el-nehya el-khaleya el-mansoga bet5ale2 sajada fareda men nafsa.`
  - ref : 7، 257 - 267
  - pred: وفي النهاية الخالية المنصوجة بتخلق سجادة فريدة من نفسة.
- Franco: `elkatb: linda ross tel: 1300 133 100`
  - ref : تليفون: ١٣٠٠ ١٣٣ ١٠٠
  - pred: الكتب: ليندا روس تل: 1300 1300 1000 1000 1000 1000 1000 1000 1000 1
- Franco: `momken yeta7mal 3ajeena a2al men mobaradat amd beta3et "3ala2 el-kelbes w laf el-rafe3a" aw mobaradat intel beta3et "el-daboos el-arba3a el-daaf3".`
  - ref : مبرد AMD بيلمس تقريباً ثلثين مفرش الحرارة.
  - pred: ممكن يتحمل عجينة أقل من مبردات أمد بتاعة "علاق الكلبس ولف الرفعة" أو مباردات إنتل بتاعة "الدبوس الأربعة الضافع".
- Franco: `ma3 en lesa bader enna n7add etjahat fe columbia elbritania, o'gorman rakez 3ala wogood ertebat ben elmatar we el7`
  - ref : ديدان الحلق ممكن يكون ليها دور في تسهيل العدوى عن طريق تدمير جذور الكرمات.
  - pred: مع إن لسه بدر إننا نحدد اتجاهات في كولومبيا البريطانية، أجورمان راكز على وجود ارتباط بين المطار والحالة المعلومات المتعلمة المناقية المعلومات المناقية المعلومات المناقية المعلومات المناقية المعل
- Franco: `english time level 2`
  - ref : English Time Level 2
  - pred: إنجليش تيمي لفيل 20 من اللي 20 من اللي 20 م
- Franco: `3amlet burger men dod el da7'en w delwa2ty motawfer fe aktar men 1000 supermarket fe beljeeka w holanda w almanya.`
  - ref : اتعرض في 2013، كان بتمن 330,000 دولار.
  - pred: عملت بورجر من دود الداهن ودلوقتي متوفر في أكتر من 1000 سوبرماركة في بالجيكة وهولندا وألمانية.
- Franco: `to the school=στο σχολείο`
  - ref : to the school=στο σχολείο
  - pred: تو ثي شولتهم ثي ثي التالي المستوي المواد الموارية 
- Franco: `e7na bn2dm aktar mn mrd n2afda 3la batagwnya - khbra2 alsfr bta3tna h2dm lk bab t2dr mnk 3'ysh t2gryba alakl wal2ghany walt2alyd bta3t abna2 3mwmnta fe waldfa,`
  - ref : لو لسه ماسمعتش كفاية عشان تتواصل معانا وتبدأ في تخطيط رحلتك الحلم،
  - pred: إحنا بنقدم أكتر من مرض نقفضة على بتاجونيا - خبراء السفر بتاعتنا هقدم لك باب تقدر منك عيش تأجريبا الأكل والأغني والتقليد بتاعت أبناء عمومنتا في والدفة،
- Franco: `waß beyshbeh gazeyat 3la swaf ba3d elbakterya.`
  - ref : وAß بيشبه جزيئات على سطح بعض البكتيريا.
  - pred: والتعلي المع المعدم المعلومات المتعلمة المعلومات المتعلمة المعلومات المتعلمة المعلو
- Franco: `// da bey3mel 7ala2et za3'ar e32user-cbase 69`
  - ref : // ده بيعمل حالة ذعر E32USER-CBase 69
  - pred: // ده بيعمل حلاقة زعر إعقار إعقار إعقار إن العقور العالم العالم العالم العالم العا
- Franco: `ezzay nateb2 nezam el makafat sa7 (2)`
  - ref : إزاي نطبق نظام المكافآت صح (2)
  - pred: إزاي نظام المكافات صح (2) السياعة المعدمة المعدمة المعدمة المعدمة الم
- Franco: `da7'el eltalab howa yet3allem elly beyet2addalooh, w momken en ba3d eltalab - elly homa gameedeen fe elta3alem - yet3allamo aktar men elba2y.`
  - ref : دور الطلاب هو تعلم ما يُدرس لهم، ومن المقبول أن بعض الطلاب - الجيدون في التعلم - سيتعلمون أكثر من غيرهم.
  - pred: ده الطلب هو يتعلم اللي بيتقدلوا، وممكن إن بعض الطلب - اللي هما جميدين في التعالم - اللي هما جميدين في التعالم - المعادين المناقية المعلومات المناقية المعلومات المناقية المعلومات المناقية المعلومات المناقية المعلومات المناقية المعلومات ال
- Franco: `• 10 km/sa3a be-estekhmaal 3 kilo watt`
  - ref : • 10 كم/س باستخدام 3 كيلووات
  - pred: • 10 كم/ساعة باستخمال 3 كيلو وتتطول على المعاد المعروض المعروض المعروض
- Franco: `elpolypat wel7'alaab 3ndhom 3laqa takafeya: el7'alaab btzwd elpolypat beltaqa, welpolypat btzwd el7'alaab bmwtn w thany 2oksyd elkarbwn.`
  - ref : الزوكزانثيلا كمان بتدي الشعاب المرجانية ألوانها الزاهية.
  - pred: البوليبات والحالب عندهم علاقة تكافية: الحالب بتزود البوليبات بالطاقة، والبوليبات بتزود الحالب بموتن وثاني أكسيد الكربون.
- Franco: `w emkaneyat ebhar el3alam men 3'eer 3'er aktshaaf cryptid 3'areeb.`
  - ref : وإمكانية إبهار العالم من خلال اكتشاف كريبتيد غريب.
  - pred: وإمكانيات إبهار العالم من غير على التعلم المناقية المعروض المناقية المناقية المناقية المناقية المناقية المناقية الم

## Random incorrect segments

- Franco: `w m7tat hay2t qna elswys bnseb 96.8%.`
  - ref : ومحطات هيئة قناة السويس بنسبة 96.8%.
  - pred: ومحتات هيقت قنا السويس بنسب 96.88.
- Franco: `w shahed fel m7akma 3ezl el-ra2ees el-sabo2 trump.`
  - ref : وشهد في محاكمة عزل الرئيس السابق ترامب.
  - pred: وشهد في المحاكمة عزل الرئيس السابوق ترومب.
- Franco: `akid besabab nezamhom el nabaaty w enkhfad mostawaat el da3'6 #ecoventura_ec sora manshora men what boundaries (@whatboundaries) 3ala`
  - ref : أكيد بسبب نظامهم النباتي وانخفاض مستويات الضغط ? #ecoventura_ec صورة منشورة من What Boundaries (@whatboundaries) على
  - pred: أكيد بسبب نظامهم النباتي وانخفاض مستويات الضغط تكوفنتوراك صورة منشورة من وهات بونداريس (المنشورة من وهات بونداريس) على
- Franco: `w elly ma3roof enohom mot3'areen aktar le amrad el alb w el aw3ya el damaweya w el wafah mn el nas elly 3ayshen ma3 aktar mn shakhs",`
  - ref : واللي معروف إنهم معرضين أكتر لأمراض القلب والأوعية الدموية والوفاة من الناس اللي عايشين مع أكتر من شخص"،
  - pred: واللي معروف إنهم متعرين أكتر لأمراض القلب والأوعية الدموية والوفاه من الناس اللي عايشين مع أكتر من شخص"،
- Franco: `- rabena yewaf2hom, wallah 7aga tetfarah lama nshof el etemam bel ta3leem wel shabab kedda.`
  - ref : - ربنا يوفقهم، والله حاجة تفرح لما نشوف الاهتمام بالتعليم والشباب كده.
  - pred: - ربنا يوفقهم، والله حاجة تتفرح لما نشوف الاتمام بالتعليم والشباب كده.
- Franco: `5eta el edara el gededa elly et5argat men zaman 2a5eran, betebny 7oojja 3elmeya le 7ameya el mant2a men el bashar.`
  - ref : خطة إدارة جديدة تم إصدارها مؤخراً تبني حجة علمية لحماية المحمية بشكل أفضل من البشر.
  - pred: خطة الإدارة الجديدة اللي اتخرجت من زمان أخران، بتبني حججة علمية لحماية المنطقة من البشر.
- Franco: `3ashan ghareezat taqyeem el mo5tasha hatkoon mawgoda fe3lan,`
  - ref : لأن غريزة تقييم المشكلة هتكون موجودة بالفعل،
  - pred: عشان غريزات تقييم المختشة هتكون موجودة فعلاً،
- Franco: `qesm el-handasa el-tebya el-7eyaweya, ba3d ma 3amal fe monazamat 2okhra 7awal el-3alam.`
  - ref : باستخدام محفز كهربائي موضوع على اللسان والذي يستجيب لمستشعر حركة مثبت على المريض. مكن هذا التطبيق المرضى من الحفاظ على التوازن دون المعدات بعد عدة أسابيع من الاستخدام.
  - pred: قسم الهندسة الطبية الحيوية، بعد ما عمل في منظمات أخرى حوال العالم.
- Franco: `2adra mada 3ala enaha ttfa3al kimyaia bytsama taf3oleyat.`
  - ref : قدرة مادة على إنها تتفاعل كيميائياً بتسمى تفاعلية.
  - pred: قدرة مادة على إنها تتفاعل كيميائية بيتسمى تفعوليات.
- Franco: `بس نادراً ممكن يحصل، لو الكويكبات اتجمعت على المحور البصري، خصوصاً عند أو قريب من النقطة العقدية مباشرة ورا العدسة، ممكن يحصل انخفاض شديد في الرؤية.`
  - ref : ومع ذلك، نادراً ما يحدث، إذا تجمعت الكويكبات على المحور البصري، خاصة عند أو بالقرب من النقطة العقدية مباشرة خلف العدسة، يمكن أن يكون هناك انخفاض شديد في الرؤية.
  - pred: بس نادراً ممكن يحصل، لو الكويكبات اتجمعت على المحور البصري، خصوصاً عند أو قريب من النقطة العقدية مباشرة ورا العدسة، ممكن يحصل انخفاض شديد في الرحية.
- Franco: `ma3 enna la2ena magmo3at soghayara men vclh we wjlh 3ala anwa3 mokhtalafa men el-nabatat ghyr el-mazro3a khlal mawseem el-nomo,`
  - ref : مع إننا لقينا مجموعات صغيرة من في سي إل إتش ودبليو جي إل إتش على أنواع مختلفة من النباتات غير المزروعة خلال موسم النمو،
  - pred: مع إننا لاقينا مجموعات صغيرة من فكله ووجله على أنواع مختلفة من النباتات غير المزروعة خلال موسيم النمو،
- Franco: `w fe el-nehya el-khaleya el-mansoga bet5ale2 sajada fareda men nafsa.`
  - ref : 7، 257 - 267
  - pred: وفي النهاية الخالية المنصوجة بتخلق سجادة فريدة من نفسة.
- Franco: `yemken ana mesh sa3eed awy, bas ana rady w rady belly 2asmy 7'ayro rabena.`
  - ref : يمكن أنا مش سعيد أوي، بس أنا راضي وراضي باللي قسمهولي ربنا.
  - pred: يمكن أنا مش سعيد أوي، بس أنا رادي ورادي باللي أسمي حيروا ربنا.
- Franco: `elmadafen 7awaleen elmodon elhendyia elkebeera malyana w elmoshkela di momken tetfagem law makhfednash kamia elzabala elly ben3melha.`
  - ref : المدافن حوالين المدن الهندية الكبيرة مليانة و المشكلة دي ممكن تتفاقم لو ماخفضناش كمية الزبالة اللي بنعملها.
  - pred: المدفن حوالين المدون الهندية الكبيرة مليانة والمشكلة دي ممكن تتفجم لو مخفيدناش كامية الزبالة اللي بنعملها.
- Franco: `ba3d so2oot el-dawla el-serbeya w est5demet momtelakat el-dayer men el-fallahin el-magaareen.`
  - ref : بعد سقوط الدولة الصربية واستخدمت ممتلكات الدير من قبل الفلاحين المجاورين.
  - pred: بعد سقوط الدولة السربية واستخدمت ممتلكات الدائر من الفلاهين المجارين.
