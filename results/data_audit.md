# Data audit

file: /Users/mohammed/Downloads/franco2egy_project/data/dataset.csv

- shape: (542947, 3); columns: ['ID', 'Franco', 'Egyptian']
- dtypes: {'ID': 'int64', 'Franco': 'str', 'Egyptian': 'str'}
- missing per column: {'ID': 0, 'Franco': 11, 'Egyptian': 1}
- ID unique: True
- whitespace-only/empty Franco: 11, Egyptian: 1
- duplicate full rows (Franco,Egyptian raw): 14
- duplicate normalised pairs: 14
- duplicate normalised Franco strings: 25
- Franco strings with >1 distinct Egyptian target: 2

## Lengths (characters / words)
- Franco chars  percentiles 50/90/99/99.9/max: [1993.0, 4332.0, 5015.0, 5326.1, 6805.0]
- Franco words  percentiles 50/90/99/99.9/max: [322.0, 658.0, 879.0, 937.0, 1334.0]
- Egyptian chars  percentiles 50/90/99/99.9/max: [1662.0, 3799.0, 5286.0, 5842.0, 6770.0]
- Egyptian words  percentiles 50/90/99/99.9/max: [288.0, 640.0, 887.0, 969.0, 1382.0]
- rows with equal Franco/Egyptian word counts: 0.036  (1:1 word alignment is NOT guaranteed)
- rows longer than training limits (src>160 or tgt>200 chars): 0.998

## Franco side
- rows with uppercase letters: 0.761
- rows with digits: 0.991
- digit frequency (first 200k rows): {'0': 639057, '1': 611595, '2': 6495871, '3': 9830340, '4': 198416, '5': 1359540, '6': 599125, '7': 5351986, '8': 198098, '9': 344748, '²': 317, '³': 42, '¹': 53, '٠': 6513, '١': 7345, '٢': 4878, '٣': 2362, '٤': 2111, '٥': 2452, '٦': 1854, '٧': 1756, '٨': 2162, '٩': 2740, '⁰': 3, '⁴': 11, '⁵': 9, '⁶': 4, '⁷': 4, '⁸': 3, '⁹': 1, '₀': 1, '₁': 2, '₂': 21, '₃': 9, '₄': 6, '₅': 1, '₆': 1, '①': 5, '②': 5, '③': 4, '④': 1, '⑵': 1}
- rows with leading/trailing/multiple spaces: 0.004 / 0.003
- rows with 3+ repeated letters (elongation, e.g. 'hellooo'): 0.337
- rows with non-ASCII chars: 0.235
- most frequent Franco chars (first 200k):  aeltmnosyhrbd3wkf27-g.,iz
'ال5qيjuمEو"ن0ت16رcبAMد:عpة9Bس)ك(فSهW?قDLTحج48FC،K!Hش
- non-alphanumeric Franco chars (first 200k): 	
!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~ ¡¢£¤¥¦§¨©«¬®¯°±´¶·¸»¿×÷˚˜˝˞̴ְֲִֵֶַָֹּ̝̞̩̪̯̺֑֖֣́̂̃̄̇̌͜͡־ׁ،؛؜؟ًٌٍَُِّْٓ٪٫٬ٰۖۗۙۚ۝ަިުޮँंः़ािीुूृॆेैॉॊोौ्।॥ািীুৃেো਼্ਾਿੀੇੰੱંાિીુેો્ାି୍ாிீுெேைோ்ాిీ్ಾಿೀುೆ್ംിീං්ාැිීුัิ่้๋ົ་།ིོྡྤྱླာေး်ြំះ᾽᾿ ‍‎‏‐‒–—‘’‚‛“”„‟†‡•‣․…‧‫‬‰′″‹›※‼‽⁄⁌⁕⁡⁻⁽⁾€⃣℃№℠™←↑→↓↔↕↩↪↵⇅⇆⇑⇒⇓⇧⇨∀∂∃∅∆∇∈∎∏∑−∘∙√∝∞∠∧∨∩∪∫∮∴∼≅≈≔≠≡≤≥≦≪≫⊂⊃⊆⊕⊗⊙⊝⊥⋀⋁⋄⋅⋯⌊⌋⌘⌥⏳ⓒⓘ─│▇█░▒▓■□▪▫▬▲△▶▸►▼◀◄◆◇◊○◌◎●◙◦◯◼☀☂★☆☉☎☏☑☕☛☞☧☮☯☰☺☼☽♀♂♈♉♊♋♌♍♎♏♐♑♒♓♖♠♡♣♥♦♪♫♭♮♯♻⚐⚕⚙⚠⚪⚫⚽⛵✅✈✉✋✌✍✎✏✓✔✝✨✭✯✹✽✿❀❓❖❗❚❡❤❧➔➝➞➡➢➤➥➭➽⟨⟩⠀⠁⠃⠄⠉⠊⠋⠐⠑⠓⠗⠙⠚⠛⠮⠻⧫⨀⨳⬅⬇⬛⭐、。《》「」『』【】〒〔〕〜゛・︎️（）＋，：＜～･�𞥄𞥅🆓🇦🇨🇩🇪🇫🇬🇰🇳🇴🇷🇸🇺🌅🌊🌍🌎🌏🌑🌒🌓🌔🌕🌖🌗🌘🌙🌚🌞🌟🌡🌤🌦🌧🌨🌪🌬🌱🌲🌴🌶🌷🌸🌹🌼🌾🌿🍁🍂🍃🍆🍋🍌🍎🍓🍕🍖🍗🍛🍟🍩🍪🍫🍮🍰🍲🍴🍵🍷🍹🍽🍿🎁🎂🎄🎉🎊🎒🎓🎖🎙🎤🎥🎧🎨🎬🎭🎮🎵🎶🎹🎼🏃🏄🏅🏆🏉🏔🏗🏛🏠🏡🏥🏫🏭🏰🏻🏼🏽🐂🐃🐄🐅🐇🐈🐍🐎🐐🐑🐒🐔🐘🐙🐝🐟🐢🐦🐰🐱🐲🐶🐷🐺🐻👀👁👂👄👆👇👉👊👋👌👍👏👣👨👩👫👯👶👿💌💎💕💖💗💚💛💜💝💡💧💩💪💻📄📅📖📚📜📝📞📣📩📬📰📱📷📸📺🔄🔅🔍🔒🔔🔖🔗🔥🔫🔬🔭🔴🔵🔸🔺🔻🔼🕋🕑🖊🖋🖤🖼🗄🗓🗗🗣🗨🗺😀😁😂😃😄😅😆😇😈😉😊😋😌😍😎😏😐😔😕😘😛😜😞😠😡😢😤😥😭😮😯😲😳😴😷🙁🙂🙄🙋🙌🙏🚀🚅🚆🚍🚗🚚🚢🚨🚫🛍🛑🛒🛣🛩🤍🤓🤔🤖🤗🤝🤞🤣🤧🤩🤪🤯🤲🤳🤷🤸🤾🥐🥚🥩🥰🥳🥵🦁🦄🦅🦇🦉🦌🦎🦖🦷🦸🧐🧘🧝🧠🧡🧩🧹🧼🧽🫁

## Egyptian side
- Arabic-block chars: 317889261, Latin letters: 3025504, digits: 3226386
- rows with Arabic diacritics (U+064B-0652): 0.833; tatweel: 0.137
- distinct Egyptian chars (first 200k): 3315; non-Arabic non-space chars: 	
!"#$%&'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\]^_`abcdefghijklmnopqrstuvwxyz{|}~ ¡¢£¤¥¦§¨©ª«¬®¯°±²³´µ¶·¸¹º»¼½¾¿ÀÁÂÃÄÅÆÇÈÉÊËÎÏÑÒÓÕÖ×ØÙÚÜÝÞßàáâãäåæçèéêëìíîïðñòóôõö÷øùúûüýþÿĀāăąĆćČčĐđĒēĕĖ
- rows containing Latin letters in the Egyptian target: 0.330