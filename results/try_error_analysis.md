# Error analysis: try

Development split (own split), greedy decoding. Details below are on aligned dev SEGMENTS.

Document level (5 docs): CER=2.9922 (no diacritics 2.9975) WER=3.4326 exact=0.0000
Segment level (5000 segs): CER=1.7066 (no diacritics 1.7110) WER=2.1457 exact=0.0000

## Breakdown (segments)

| subset | n | CER | exact |
|---|---|---|---|
| contains digits (as letters or numbers) | 4488 | 1.7080 | 0.0000 |
| contains a standalone number token | 359 | 1.6517 | 0.0000 |
| no digits | 512 | 1.6838 | 0.0000 |
| has word not in word-vocab (count<5) | 4605 | 1.6968 | 0.0000 |
| all words in vocab | 395 | 1.9144 | 0.0000 |
| len <= 30 chars | 734 | 2.2082 | 0.0000 |
| 31-80 | 2145 | 1.7458 | 0.0000 |
| >80 | 2121 | 1.6546 | 0.0000 |

## Most frequent character errors (reference -> predicted)

- `ي` -> `ل`: 10535
- `ي` -> `ا`: 9606
- `م` -> `ل`: 7799
- `و` -> `ل`: 7409
- `م` -> `ا`: 7059
- `ن` -> `ا`: 6420
- `ن` -> `ل`: 6344
- `ت` -> `ا`: 5947
- `ر` -> `ل`: 5525
- `ت` -> `ل`: 5470
- `ة` -> `ا`: 5396
- `و` -> `ا`: 5305
- `ب` -> `ل`: 5292
- `ر` -> `ا`: 4475
- `د` -> `ل`: 4398
- `ب` -> `ا`: 4303
- `ع` -> `ل`: 3915
- `ع` -> `ا`: 3901
- `ف` -> `ل`: 3705
- `ك` -> `ل`: 3284
- `س` -> `ل`: 3172
- `د` -> `ا`: 3161
- `ه` -> `ل`: 2941
- `ك` -> `ا`: 2933
- `ة` -> `ل`: 2687

Most often missed (deleted): `ة`:74, `ي`:66, `م`:45, `ت`:42, `.`:40, `و`:35, `د`:33, `ر`:31, `ع`:30, `ن`:27, `ب`:25, `،`:22
Most often spurious (inserted): `ا`:150872, `ل`:143635, ` `:48056, `ي`:27

## Worst segments (highest per-segment CER; may include misalignments)

- Franco: `3?`
  - ref : 3؟
  - pred: الللللي اللللي اللللي اللللي ا
- Franco: `😍📚🤩`
  - ref : 😍📚🤩
  - pred: الللللي اللللي اللللي اللللي ا
- Franco: `w ah,`
  - ref : وآه،
  - pred: الا الللا الللا الللا الللا ال
- Franco: `auden`
  - ref : أودن
  - pred: الا الللا الللا الللا الللا ال
- Franco: `2esawy,`
  - ref : قصص،
  - pred: الا الللا اللال اللال اللال ال
- Franco: `ekle.`
  - ref : إكل.
  - pred: الا الللا الللا الللا الللا ال
- Franco: `إيه.`
  - ref : إيه.
  - pred: اللللاي اللللي اللللي اللللي ا
- Franco: `momken yebtedoo masharee3 saghyra, we yed3emo el-eqtesad el-mahaly;`
  - ref : وتمول مشاريع محددة،
  - pred: الا الالا الالا اللا اللا اللا اللا اللا اللا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللا
- Franco: `w k7a,`
  - ref : وكحة،
  - pred: الا الللا الللا الللا الللا ال
- Franco: `.....`
  - ref : .....
  - pred: الللال للللل الللل الللل الللل
- Franco: `geel,`
  - ref : جِيل،
  - pred: الال الللا الللا الللا الللا ا
- Franco: `w fool,`
  - ref : وفول،
  - pred: الا الللا الللا اللال الللا ال
- Franco: `(swt)`
  - ref : (صوت)
  - pred: الال اللللا الللا الللا الللا 
- Franco: `momken yeta7mal 3ajeena a2al men mobaradat amd beta3et "3ala2 el-kelbes w laf el-rafe3a" aw mobaradat intel beta3et "el-daboos el-arba3a el-daaf3".`
  - ref : مبرد AMD بيلمس تقريباً ثلثين مفرش الحرارة.
  - pred: الا الالا الالا اللا اللا اللا اللا اللا اللا اللا اللا اللا اللا اللا اللا اللا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا
- Franco: `selsel men el3ameleyat elbe2eya elly bey3'amel feha elkay2anat el7aya eldaye2a 3ala tahleel elmawad el2akla elqabla lelta7'leel fe gheyab el2oksajeen,`
  - ref : هناك العديد من تقنيات الهضم اللاهوائي المختلفة،
  - pred: الا الالا الالا اللا اللا اللا اللا اللا اللا اللا اللا اللا اللا اللا اللا اللا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا ا

## Random incorrect segments

- Franco: `w magma3 elmahakem,`
  - ref : ومجمع المحاكم،
  - pred: الا الالا اللال اللال الالا اللال الالا الل
- Franco: `kaman fezyayeen ashba7 el mawad w el fezyayeen el nazareen,`
  - ref : كمان فيزيائيين اشباه الموصلات والفيزيائيين النظرين،
  - pred: الا الالا الالا اللا اللا اللا اللا اللا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال 
- Franco: `feedeo baset w sahel 3an koob nebooton liltf'aal:`
  - ref : فيديو بسيط و سهل عن كوكب نبتون للأطفال:
  - pred: الا الالا الالا اللا اللا اللا اللال الالا اللال الالا اللال الالا اللال الالا اللال الا
- Franco: `ya3ny el sokar yerga3 yetlam tany fe jerdl?`
  - ref : يعني السكر يرجع يتلم تاني في جردل؟
  - pred: الا الالا الالا اللا اللا اللا اللال الالا اللال الالا اللال الالا اللال الالا
- Franco: `el-lq7 ghyr met7'lel l-lby3.`
  - ref : اللقاح غير متاح للبيع.
  - pred: الا الالا اللا اللال اللال اللال اللال اللال اللال اللال ال
- Franco: `3ala sab'el el mith'al, el nas bet3'ber 3'an kh'ayal'ha fe el 'adab.`
  - ref : - فوائد التنمية الاقتصادية الصينية - السياحة في الولايات المتحدة
  - pred: الا الالا الالا اللا اللا اللا اللا اللا اللا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللا
- Franco: `واللي بتترجم مع مصطلحاتها المُشابهة لـ "divine" في أعداد 22:7؛`
  - ref : والتي تُترجم مع مصطلحاتها المُشابهة إلى "divine" في أعداد 22:7؛
  - pred: الا اللال اللا اللا اللا اللا اللال اللال اللال اللال اللال اللال اللال اللال اللال اللال اللال اللال اللال اللا
- Franco: `ba3d ma etkalamna 3an e7sasna tgahaha, rasmna low7at mostaw7a mn el moseeqa.`
  - ref : بعد ما اتكلمنا عن إحساسنا تجاهها، رسمنا لوحات مستوحاة من الموسيقى.
  - pred: الا الالا الالا اللا اللا اللا اللا اللا اللا اللا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا
- Franco: `el sifa el ra2eeseya le motl asperger howa 3adam el ta3atef.`
  - ref : مع إني ماعنديش المتل ده، أنا بعرض اللي الخبراء بيسموه تأثيرات "الشبح"، وهي تعبيرات أقل زخرفة لأعراض المتل.
  - pred: الا الالا الالا اللا اللا اللا اللا اللا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال 
- Franco: `akid lazma ntgnb gr3a zyada mn el-fytamynat.`
  - ref : أكيد لازم نتجنب جرعة زيادة من الفيتامينات.
  - pred: الا الالا الالا اللا اللا اللا اللال الالا اللال الالا اللال الالا اللال الالا اللا
- Franco: `el7tfal dah ma2sood beyh ela3traf bltar7 elhispanik w el latiny elamreeky elghany - tar5ohm, thaqafthom, w mosa7matohm fel baladna.`
  - ref : الاحتفال ده مقصود بيه الاعتراف بالتراث الهسبانك واللاتيني الامريكي الغني - تاريخهم، ثقافتهم، ومساهماتهم في بلدنا.
  - pred: الا الالا الالا اللا اللا اللا اللا اللا اللا اللا اللا اللا اللا اللا اللا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال 
- Franco: `elly howa mosa3ed wazeera el se7a,`
  - ref : اللي هو مساعد وزيرة الصحة،
  - pred: الا الالا الالا اللا اللال الالا اللال الالا اللال الالا اللال الالا 
- Franco: `ana ba7eb tamer 7osny mn zaman, w b7trm fano w aghany, w ba7eb ashof aflamo dayman.`
  - ref : أنا بحب تامر حسني من زمان، وبحترم فنه وأغانيه، وبحب أشوف أفلامه دايماً.
  - pred: الا الالا الالا اللا اللا اللا اللا اللا اللا اللا اللا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال 
- Franco: `w lama estegaba el-twetr betetshaghel, jehazek el-hazeemi beybda yewaff, da kalam el-doctora myers.`
  - ref : ولما استجابة التوتر بتشتغل، جهازك الهضمي بيبدأ يوقف، ده كلام الدكتورة مايرز.
  - pred: الا الالا الالا اللا اللا اللا اللا اللا اللا اللا اللا اللا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا
- Franco: `we-yer2so 2ersael mubashara le-mostakhdemeen taneen,`
  - ref : ويرسلوا رسائل مباشرة لمستخدمين تانيين،
  - pred: الا الالا الالا اللا اللا اللا اللا اللال الالا اللال الالا اللال الالا اللال الالا اللال الالا ال
