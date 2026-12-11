# Error analysis: m2_screen_lstm_onehot

Development split (own split), greedy decoding. Details below are on aligned dev SEGMENTS.

Document level (300 docs): CER=0.6805 (no diacritics 0.6805) WER=0.9345 exact=0.0000
Segment level (5000 segs): CER=0.6943 (no diacritics 0.6945) WER=0.9635 exact=0.0002

## Breakdown (segments)

| subset | n | CER | exact |
|---|---|---|---|
| contains digits (as letters or numbers) | 4462 | 0.6937 | 0.0002 |
| contains a standalone number token | 310 | 0.7219 | 0.0000 |
| no digits | 538 | 0.7038 | 0.0000 |
| has word not in word-vocab (count<5) | 4639 | 0.6961 | 0.0000 |
| all words in vocab | 361 | 0.6530 | 0.0028 |
| len <= 30 chars | 786 | 0.6529 | 0.0013 |
| 31-80 | 2140 | 0.6773 | 0.0000 |
| >80 | 2074 | 0.7060 | 0.0000 |

## Most frequent character errors (reference -> predicted)

- ` ` -> `ل`: 1958
- `ا` -> `ل`: 1571
- `ي` -> `ل`: 1408
- `ن` -> `ل`: 1375
- ` ` -> `ا`: 1293
- `ا` -> `ي`: 1174
- `ي` -> `ا`: 1080
- ` ` -> `م`: 1030
- `ت` -> `ل`: 978
- `و` -> `ل`: 958
- ` ` -> `ت`: 940
- `ر` -> `ل`: 929
- `ا` -> `م`: 916
- `م` -> `ا`: 886
- `ب` -> `ل`: 853
- `م` -> `ل`: 836
- `ا` -> `ت`: 831
- `و` -> `ا`: 810
- `ا` -> `ع`: 802
- ` ` -> `ح`: 748
- `ي` -> `م`: 747
- `ب` -> `ا`: 736
- `ا` -> ` `: 697
- ` ` -> `ع`: 686
- `ع` -> `ا`: 686

Most often missed (deleted): ` `:4184, `ا`:3810, `ي`:3037, `و`:2221, `ن`:2116, `ة`:2036, `ل`:1864, `ر`:1803, `م`:1749, `ت`:1741, `ب`:1474, `د`:1244
Most often spurious (inserted): `ا`:5265, `ل`:4545, `م`:2797, ` `:2350, `ت`:2212, `ي`:1948, `ع`:1612, `و`:1511, `ب`:1336, `ح`:1199, `ن`:1070, `س`:1006

## Worst segments (highest per-segment CER; may include misalignments)

- Franco: `be2alam james morrow`
  - ref : بقلم جيمس مورو
  - pred: بالمالك المستوى مش مستوى موسوق موسوق موسوق
- Franco: `m7'n mntga`
  - ref : مهن منتجة
  - pred: مع ناس من المناطق المناسبة
- Franco: `kol fe nafs el wa2t 7awaly el dohr`
  - ref : اشرب ماء كتير
  - pred: كل في نفس الوقت اللي بيحصل فيها،
- Franco: `fe 7awaze3 shamsya mokhtalafa momken el-sherekat testefed menha.`
  - ref : في حوافز شمسية مختلفة ممكن الشركات تستفيد منها.
  - pred: في حاجة تشكل من المواد الممكنة الممكنة تتحت تتحدد تتحدد تتحدد تتحدد تتحدد تتحدد تتحدد تتحدد تتحدد تتحدد تتحدد تت
- Franco: `sa7by: 3andak 7a2 walla.`
  - ref : صاحبي: عندك حق والله.
  - pred: ساعة عندهم حاجة ولا اللي عايز يعرفوا العلاج والع
- Franco: `mathyw rwgers.`
  - ref : ماثيو روجرز.
  - pred: متوسيقية واستخدام السياسة.
- Franco: `argoon te7tfel belthakrah elsab3een le awel tafe3'ol nawawy motasalsal men 3mel el ensan`
  - ref : أرجون تحتفل بالذكرى السبعين لأول تفاعل نووي متسلسل من صنع الإنسان
  - pred: أنا بس بتتعلم التعليم اللي بتتعلم على التواصل اللي مش مش متحدة للناس اللي من الناس اللي بناخدها للناس اللي بناخدها للناس اللي بناخدها للناس اللي بناخد
- Franco: `21)`
  - ref : 21)
  - pred: 1999.
- Franco: `w dah momken ykoon sa3b shwaya 3ashan ehna ben7eb el la7ma!`
  - ref : وده ممكن يكون صعب شوية عشان إحنا بنحب اللحمة!
  - pred: وده ممكن يكون عندهم عشان يحصل على الألمان اللي عايزة الأمراض اللي عايزة تعرف الأمراض اللي عايزة تعرف الأ
- Franco: `f law 5'alet farshet asnanak tanshef fel hawa tool ellyl,`
  - ref : فلو خليت فرشاة أسنانك تنشف في الهوا طول الليل،
  - pred: في الحالة التحديدية في الأول في الوقت اللي بتستخدم الولايات اللي بتستخدم الولايات اللي بتستخدم الولاي
- Franco: `we no2at lel mona2asha 2o3'n el 2era2a 3ashan te7faz el tafkeer 3aly el mostawa;`
  - ref : ونقاط للمناقشة أثناء القراءة عشان تحفز التفكير عالي المستوى؛
  - pred: والنهاردة المناخ المناخية المناخية التانية عشان تحفظ المواضيع المستوى المستوى المستوى المستوى المستوى المستوى المستوى المستوى المستوى المس
- Franco: `3oqood,`
  - ref : عقود،
  - pred: عشان يوفقه،
- Franco: `- momken kman t7eb tdam 3anaser fe morakabat sha2e3a (mesh fe shaklha elna2y):`
  - ref : - ممكن كمان تحب تضم عناصر في مركبات شائعة (مش في شكلها النقي):
  - pred: - ممكن تكون معاهم عن المركز المركز في المركز المحترفين الناس اللي بيحصل للناس اللي بين الناس اللي بين الناس اللي بين الناس اللي بين ال
- Franco: `mesh hat5od wa2t tawel 3ashan tekteb kalema shokr aw 3amal gameed, we dah momken ye3ni ketir lelly byshtaghlo beged tool elnahar.`
  - ref : مش هتاخد وقت طويل عشان تكتب كلمة شكر أو عمل جيد، وده ممكن يعني كتير بالنسبة للي بيشتغلوا بجد طول اليوم.
  - pred: مش هتحسن الحكومة اللي بتتكون عن العمل العالمي والتعليم اللي بتتحت العالم اللي بتتحرك بالناس اللي بتتحدد على الناس اللي بتتحدد على الناس اللي بتتحدد على الناس اللي بتتحدد على الناس اللي بتتحدد على الناس اللي بتتحدد عل
- Franco: `bema en welaayat missouri bt3tbr elhayawanat de mn elhayawanat elbrya w bt5do' lelwaze2.`
  - ref : بينما تعتبر ولاية ميزوري هذه الحيوانات من الحيوانات البرية وتخضع للوائح.
  - pred: بما اللي بتستخدم النهاردة النهاردة النهاردة بتتعلم الواحد بيتكلم على الواحد اللي بتتحدد على الواحد اللي بتتحدد على الواحد اللي بتتحدد على الواحد اللي 

## Random incorrect segments

- Franco: `eldokor btngzib lllawn elzahya, wmmken ngreha bwr2 ahmar w abyad.`
  - ref : الذكور بتنجذب للألوان الزاهية، وممكن نغريها بورق أحمر وأبيض.
  - pred: الدكتور بين اللي بيحصل للناس واللي بيحصل في المرض دي.
- Franco: `davison we hong et3awenow fe mashro3 mobtaker bey7awel y7addad soklouk el-mostakhdemen mn 3eyna soghayara mn el-nashat 3al enternet,`
  - ref : ديفيسون وهونج تعاونوا فى مشروع مبتكر بيحاول يحدد سلوك المستخدمين من عينة صغيرة من النشاط على الإنترنت،
  - pred: دي كان فيه كويس ومش مش مش مش مش مش مش مش مش مش مش مش عايز يعملوا من الموضوع المناخي المتحدة التانية،
- Franco: `2antam le game3a wisconsin-madison fe 1983 we ba2a ostaz fe kolyet el-teb be game3a wisconsin,`
  - ref : انضم إلى جامعة ويسكونسن-ماديسون في عام 1983 وأصبح أستاذًا في كلية الطب بجامعة ويسكونسن،
  - pred: أنا مش مش معاهم من المستوى المستوى البيئي في البيت التاني بتاع التوسيقين والتوسيقي،
- Franco: `3adaan bet2dar ted5ol 3al raawetr men 2'abel ketaba http://192.168.0.1 aw http://192.168.1.1 fe el-mota5'5 el-beta3'k.`
  - ref : عادةً بتقدر تدخل على الراوتر من خلال كتابة http://192.168.0.1 أو http://192.168.1.1 في المتصفح بتاعك.
  - pred: عشان تحت الأساسية الأساسية اللي بتتكون على المواقع المتحدة بتاعته بالتعليم المتحدة بتاعتها.
- Franco: `ya rab dayman nshof 7ewet aktar belta3leem, we khososan fe elmnate2 elreefya elly me7taga da3m aktar.`
  - ref : يارب دايماً نشوف اهتمام أكتر بالتعليم، وخصوصًا في المناطق الريفية اللي محتاجة دعم أكتر.
  - pred: يا رب يا رب يوم المناطق المناطق المناطقية والمناطق المناطقية المتحدة المتحدة.
- Franco: `2 moz gheir nathig mqashoor w mota2a3 m3'abayat`
  - ref : 2 موز غير ناضج مقشر ومقطع مكعبات
  - pred: وهو مش مش مش مش مش مش مش عايز على العيال،
- Franco: `- m3rfa ma heya "el afkaar el kbeera" fe el ryadyaat w lma heya mhma`
  - ref : - معرفة ما هي "الأفكار الكبيرة" في الرياضيات ولماذا هي مهمة
  - pred: - معرفة إن الأرض اللي بيحصل في الموضوع ده من المدينة
- Franco: `thobat daraja el-7araara w el-roomoosa w mostawa el-daw2 bysa3ed el-nabateat tenmo bshakl sa7y w gawy, w by2odi le ma7aseel a3la gawda w aktar entageya.`
  - ref : ثبات درجة الحرارة والرطوبة ومستوى الضوء بيساعد النباتات تنمو بشكل صحي وقوي، وبيؤدي لمحاصيل أعلى جودة وأكتر إنتاجية.
  - pred: تحت الأرض اللي بتتحدد على الأساسية والموسوق والموسوق والموسوق والموسيقي والموسيقي والموضوع ده ويحصل في التعليم.
- Franco: `فيه بعض التقارير عن البيانات الكروموسومية لنيلومبو نوتشيفيرا.`
  - ref : هناك بعض التقارير عن البيانات الكروموسومية لنيلومبو نوتشيفيرا.
  - pred: في عايز تحدي التعليم المستخدم الموضوع الموضوع والموضوع ده.
- Franco: `"syt 1926 wagad john d.`
  - ref : "صيف 1926 وجد جون د.
  - pred: "تحسين الشهور ده.
- Franco: `bs elly yday2ak en fe nas btftkr en el-erhab da 7al 3shan t5rs el-afwah elly msh 3agbha.`
  - ref : بس اللي يضايقك إن فيه ناس بتفكر إن الإرهاب ده حل عشان تخرس الأفواه اللي مش عاجبها.
  - pred: بس لو اللي بيحصل في الحرارة الأخبار اللي عندهم حاجة تحت الموضوع المحترف.
- Franco: `bs men elmohem nala7ez en 3ashan n2alel elmokhtara de, momken nest5dem hawa2 5aregy (badal elhawa2 elma3ad tadwero) fe an2emat eltakyeef beta3'hom.`
  - ref : بس من المهم نلاحظ إن عشان نقلل المخاطرة دي، ممكن نستخدم هواء خارجي (بدل الهواء المعاد تدويره) في أنظمة التكييف بتاعتهم.
  - pred: بس مش مش من المواد المناسبة للمناطق المختلفة في المناطق المختلفة في المناطق المعدلة في المعادن المتحدة بتاعتها.
- Franco: `3aks galtat eldam fe elawrada el3ame2a,`
  - ref : بعكس جلطات الدم في الأوردة العميقة،
  - pred: عشان تستخدم في الأوراق العامة،
- Franco: `y3ny hyb2a fe est7'yar gdeed fe magal el petrol, w da hyfeed el balad w ywfr foras shoghl.`
  - ref : يعني هيبقى في استثمار جديد في مجال البترول، وده هيفيد البلد ويوفر فرص شغل.
  - pred: يعني إيه اللي بيحصل في البيت في مجال التعليم والتعليم والبيئة والبروتون.
- Franco: `ah fe3lan, ana mot7amessa 3ashan kent fee zyara le2ora el fekhar wel khazaf fee el gamalya elnaharda, we shoft tataworat kbeera hnak.`
  - ref : آه فعلا، أنا متحمسة عشان كنت في زيارة لقرية الفخار والخزف في الجمالية النهاردة، وشفت تطورات كبيرة هناك.
  - pred: أو عندنا نقل إن الأحداث المستخدمة والمستخدم المستخدم والمستخدم المحترفين والمحافظة والمحترفين بتاعهم.
