# Error analysis: final_1m_lstm_charword

Development split (own split), greedy decoding. Details below are on aligned dev SEGMENTS.

Document level (300 docs): CER=0.1426 (no diacritics 0.1413) WER=0.2368 exact=0.0000
Segment level (5000 segs): CER=0.0859 (no diacritics 0.0844) WER=0.1868 exact=0.3316

## Breakdown (segments)

| subset | n | CER | exact |
|---|---|---|---|
| contains digits (as letters or numbers) | 4445 | 0.0833 | 0.3120 |
| contains a standalone number token | 316 | 0.0820 | 0.2658 |
| no digits | 555 | 0.1229 | 0.4883 |
| has word not in word-vocab (count<5) | 4619 | 0.0880 | 0.2996 |
| all words in vocab | 381 | 0.0388 | 0.7192 |
| len <= 30 chars | 782 | 0.0892 | 0.6151 |
| 31-80 | 2094 | 0.0891 | 0.3768 |
| >80 | 2124 | 0.0841 | 0.1827 |

## Most frequent character errors (reference -> predicted)

- `ا` -> `أ`: 169
- `ا` -> `إ`: 144
- `ا` -> `ة`: 116
- `ا` -> `ي`: 107
- `ي` -> `ا`: 97
- `و` -> `ي`: 81
- `ا` -> `م`: 80
- `ى` -> `ي`: 73
- `ا` -> `و`: 68
- `ه` -> `ة`: 68
- `أ` -> `ا`: 66
- `ي` -> `و`: 60
- `ض` -> `د`: 59
- `أ` -> `إ`: 59
- `ة` -> `ت`: 56
- `ص` -> `س`: 55
- `ل` -> `ن`: 54
- `ا` -> `د`: 54
- `٠` -> `0`: 54
- `م` -> `ل`: 53
- `ت` -> `ل`: 53
- `ا` -> `ن`: 53
- `ه` -> `ا`: 52
- `ل` -> `م`: 52
- `ي` -> `ت`: 51

Most often missed (deleted): `ا`:1533, ` `:1033, `ي`:730, `ل`:605, `ت`:476, `و`:414, `م`:367, `ن`:350, `ة`:310, `ه`:303, `ر`:249, `ب`:249
Most often spurious (inserted): `ا`:958, `ي`:522, ` `:458, `ل`:359, `و`:265, `ت`:263, `ب`:234, `م`:223, `ن`:185, `ة`:140, `ه`:134, `د`:128

## Worst segments (highest per-segment CER; may include misalignments)

- Franco: `tm el estirja3 fe 6 febrayer 2011, mn http://www.freep.com/legacy/jobspage/toolkit/politics.htm mackay, d.`
  - ref : com/ed/workplacesurvival/a/politics.
  - pred: تم الاسترجاع في 6 فبراير 2011، من http://www.freep.com/legacy/jobspage/toolkit/politics.htm mackay، د.
- Franco: `kemekmel ghaezy,`
  - ref : كحافظ للأكل،
  - pred: كمكمل غير من المناطق الغذائية،
- Franco: `el-fawda wala el-mogtama3?" (1967). 3eed melado howa 3'etta watanyeh,`
  - ref : بعد تحقيق استمر 18 شهراً،
  - pred: الفوضى ولا المجتمع؟" (1967). عيد ميلاده هو عطة وطنية،
- Franco: `howa mekmel ghaezy met3ale2 bel mawad el 7afeza, w beyetm el eshara leeh be e211 w beyeb2a seyghtoh el kemya2eya c6h5coona.`
  - ref : أو ممكن يكون ليه ريحة بسيطة من البنزالدهايد.
  - pred: هو مكمل غائزي متعلق بالمواد الحافظة، وبيتم الإشارة ليه بـ E211 وبيبقى صيغته الكيميائية C6H5COONA.
- Franco: `elsharika di "metek" di sharika mqawlat kbyra, wby2olw enha kant shghala kways fe elsd mn zaman, wdah elly 5lany mst3rba aktar.`
  - ref : يعني إزاي فجأة كده يطلعوا يقولوا إن في مشاكل في التصميم؟
  - pred: الشركة دي "متيك" دي شركة مقاولات كبيرة، وبيقولوا إنها كانت شغالة كويس في السد من زمان، وده اللي خلاني مستعربة أكتر.
- Franco: `w elma3had el3aly lel5edma el2ijtema3eya bewezaret elta3leem el3aly.`
  - ref : وجامعتي مدينة السادات وأسيوط،
  - pred: والمعهد العالي للخدمة الاجتماعية بوزارة التعليم العالي.
- Franco: `"shabab el naharda mensaqemeen ben elly 3and'hom foras aswa2,`
  - ref : بس في السنين اللي بعدها،
  - pred: "شباب النهاردة منسقمين بين اللي عندهم فرص أسوأ،
- Franco: `re7lat el mo3amara beta3etna 3ala gozour galapagos kanat moqadema men yakhot ecoventura.`
  - ref : دلوقتي، لازم نروح نشوف بنفسنا وناخد صورنا.
  - pred: رحلات المغامرة بتاعتنا على جزر جالاباجوس كانت مقدمة من ياخوت إيكوفنتورا.
- Franco: `- el wahda el khamesa 3ashr: tl5ees el worsha`
  - ref : عن مركز كمبيوتك للتدريب
  - pred: - الوحدة الخامسة عشر: تلخيص الورشة
- Franco: `7ata fe el-amaken elly momken mayekonsh feha el-3ilaj el-modad lel-fayrosat el-raj3ia motah.`
  - ref : بما في ذلك أولئك الذين يستخدمون الواقي الذكري،
  - pred: حتى في الأماكن اللي ممكن ميكونش فيها العلاج المضاد للفيروسات الرجعية متاحة.
- Franco: `elkatb: linda ross`
  - ref : قول رقم عضويتك
  - pred: الكاتب: ليندا روس
- Franco: `btndmeg el fonon fel manhag el derasy bklmo m3 mobadara a+ llmadares;`
  - ref : ما هي أكثر الطرق فعالية لتعزيز الإبداع،
  - pred: بتندمج الفنون في المنهج الدراسي بالكامل مع مبادرة A+ للمدارس؛
- Franco: `[el-soltet el-abaweya] w-sababt 7o2o2 el-7orya w-el-mowatana bedon taghyer.`
  - ref : 1، 16، بر؛ 1، 2، 3؛ ديج. 4، 5، 11؛ ماكيلد.
  - pred: [السلطة الأبوية] وسببت حقوق الحرية والمواطنة بدون تغيير.
- Franco: `etna7'at 3amal bergonzi, zay ma howa el7al m3 keteer mn zmala2o, l gheeroh.`
  - ref : تم نسب عمل بيرجونزي، كما هو الحال مع العديد من زملائه، إلى آخرين.
  - pred: تم نهج عمل برغونزي، كما هو الحال مع العديد من زملاؤه، إلى آخر العديد من زملاؤه، إلى آخر المناخ المتحدة المتحدة المتحدة المتحدة الم
- Franco: `be-3am el-3am, byet7'at el-mazare3 el-argentineen ma byet7'asab 7'amsa w-nos ratel men terkiz el-mobidat el-zera3eya lel-feddan,`
  - ref : انخفض استخدام المبيدات الزراعية في البداية، ثم ارتفع مرة أخرى،
  - pred: بشكل عام، يتم تحديث المزارع الأرجنتين ما يتم حسابها ونص رطل من تركيز المبيدات الزراعية للفدان،

## Random incorrect segments

- Franco: `el mnte2a de bshhd hazat ardyya gawya kol kam sana.`
  - ref : المنطقة دي بتشهد هزات أرضية قوية كل كام سنة.
  - pred: المنطقة دي بشهد هزات أرضية قوية كل كام سنة.
- Franco: `el derasa di mamola men mktab ab7'6 el bahriya w el mo2assa el watanya lel 3oloum, bed3am men korsi el ostazeya el mamno7 lel prof. koratkar men mo2assa john a.`
  - ref : الدراسة دي ممولة من مكتب أبحاث البحرية والمؤسسة الوطنية للعلوم، بدعم من كرسي الأستاذية الممنوح للبروفيسور كوراتكار من مؤسسة جون أ.
  - pred: الدراسة دي ممولة من مكتب أبحاث البحرية والمؤسسة الوطنية للعلوم، بدعم من كرسي الأستاذية الممنح للبروفيسور البروفيسور والمؤسسة الوطنية للعلوم المتحدة الممنحة للبروفيسور والمؤسسة الوطنية للعلوم المتحدة الممنحة للبروفيسور وال كوراتكر من مؤسسة جون أ.
- Franco: `- betty adamo fe mo2abelah ma3 podcast emotion immau`
  - ref : - بيتي أدامو في مقابلة مع بودكاست إيموشن إيماو
  - pred: - بيتي آدامو في مقابلة مع بودكاست إيموشن إيماوشن إيماوشن إيماويوون إيماويو
- Franco: `fel ma3mel, byt3mel da el tahfeez 3adyan bostekhdam handasa mo3akkada w ghalya aw kokteelat men el mawad el kemyaweya.`
  - ref : لهذه الاهتزازات ترددات محددة فريدة لأنسجة مختلفة وتقاس بالهرتز (هرتز) على سبيل المثال للعظام حوالي 970 هرتز.
  - pred: في المعمل، يتم ذلك التحفيز عادةً باستخدام هندسة معقدة وغالية أو كوكتيلات من المواد الكيميائية.
- Franco: `ygeb en mkwnat motakh elqyma elthateya el3amma tfee belshrt`
  - ref : يجب أن تفي مكونات متجه القيمة الذاتية العامة بالشرط ____________________________________________________________...
  - pred: يجب أن يجب أن يجب أن يكون مكونات متاحة القيمة الذاتية العامة طفي بالشرطة
- Franco: `lanno kotal el t3'eya betetrasem bekhotut wa7da wa7da lama ben3aleg beyanat el rasam el daw2y,`
  - ref : لأن كتل التعبئة بتترسم بخطوط واحدة واحدة لما بنعالج بيانات الرسم الضوئي،
  - pred: لأن كتل التوعية بتترسم بخطوط واحدة واحدة لما بنعالج بيانات الرسم الضوئي،
- Franco: `momken masakenat el-wag3 el-motawafra bel-7'arjeya kaman tes3ad abl ma te7'sol 3ala el-mosada el-tebya.`
  - ref : قد تساعد مسكنات الألم المتاحة بدون وصفة طبية أيضًا قبل الحصول على المساعدة الطبية.
  - pred: ممكن مسكنات الوقع المتاحة بالحرجة كمان تساعد قبل ما تحصل على المساعدة الطبية.
- Franco: `wahm 7aga kman, mtgosh 3ala ba3d, elgosa de 7aga w7sha wglat.`
  - ref : وأهم حاجة كمان، متجسوش على بعض، الجوسسة دي حاجة وحشة وغلط.
  - pred: وأهم حاجة كمان، متغوش على بعض، الجوسة دي حاجة وحشة وغلط.
- Franco: `wa7da men a7adth el teqniat elly etba3et fa3alietha hya tab5at el mobile.`
  - ref : واحدة من أحدث التقنيات اللي أثبتت فاعليتها هي تطبيقات الموبايل.
  - pred: واحدة من أحدث التقنيات اللي اتبعتت فاعليتها هي طبخات الموبايل.
- Franco: `kman bet2all mn el-dohon el-gameela w betzood el-dohon el-say2a zy ma el-dohon el-mot7wla bet3'mel.`
  - ref : كمان بتقلل من الدهون الجيدة وبتزود الدهون السيئة زي ما الدهون المتحولة بتعمل.
  - pred: كمان بتقلل من الدهون الجميلة وبتزود الدهون السيئة زي ما الدهون المتحولة بتعمل.
- Franco: `zy ma 2'al shabreetz we 2'adam kelrman,`
  - ref : زي ما قال شبريتس وآدم كيلرمان،
  - pred: زي ما قال شابريتز وقدم كيلرمان،
- Franco: `= el-mokabel el-3akesy lel-a`
  - ref : = المقابل العكسي ل أ
  - pred: = المقابل العكسي للأسفل
- Franco: `ketir mn regalna 2alu enohom shafou el 7asan w el ragel dol belzabt 3ala gabhet el motamaredeen fe kol ma3raka mn yorktown le antietam.`
  - ref : كتير من رجالنا قالوا انهم شافوا الحصان والراجل دول بالظبط على جبهة المتمردين في كل معركة من يوركتاون لانتييتام.
  - pred: كتير من رجالنا قالوا إنهم شافوا الحسن والراجل دول بالظبط على جبهة المتمردين في كل معركة من يوركتاون لأنتيتام.
- Franco: `wfa2 feha nas aked haykoon lehom dawr mohem fe tatweer elta3leem.`
  - ref : وفاز فيها ناس أكيد هيكون ليهم دور مهم في تطوير التعليم.
  - pred: وفاء فيها ناس أكيد هيكون ليهم دور مهم في تطوير التعليم.
- Franco: `w bey6alebou be2eghad 7al lelmoshkila di.`
  - ref : وبيطالبوا بإيجاد حل للمشكلة دي.
  - pred: وبيطلبوا بإجهاض حل للمشكلة دي.
