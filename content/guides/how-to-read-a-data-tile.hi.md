---
title: "डेटा टाइल कैसे पढ़ें: नवीन आँकड़ा, झुकाव और पर्सेन्टाइल"
slug: "how-to-read-a-data-tile"
description: "आर्थिक डैशबोर्ड कार्ड पर दिखने वाला मूल्य, बदलाव, पर्सेन्टाइल रैंक और व्याख्या रेखा क्या बताते हैं, और इनमें से कोई भी अकेले भविष्य का अनुमान क्यों नहीं लगा सकता।"
canonical: "https://markets.fundyourfreedom.in/hi/guides/how-to-read-a-data-tile/"
lang: "hi"
domain: "data"
track: "Reading Economic Data"
level: "foundation"
prerequisites: []
also_covers: ["नवीन आँकड़ा, झुकाव और पर्सेन्टाइल", "आर्थिक डैशबोर्ड कार्ड पढ़ना", "संकेतक संदर्भ बनाम संकेत"]
terminal_section: "सभी टाइलें"
terminal_anchor: "/economy/"
last_reviewed: "2026-12-10"
---

# डेटा टाइल कैसे पढ़ें: नवीन आँकड़ा, झुकाव और पर्सेन्टाइल

*इस मार्गदर्शिका के अंत तक, आप किसी डेटा टाइल के चारों भागों—नवीन आँकड़ा, अल्पकालिक बदलाव, ऐतिहासिक पर्सेन्टाइल और सारांश टिप्पणी—को बीते संदर्भ और भविष्य की निश्चितता के बीच भ्रमित हुए बिना समझना सीख जाएँगे।*

देव अपने पटल पर डैशबोर्ड टाइल को देखता है। "मुख्य महँगाई 5.2% पर है, पिछले महीने से 0.4% कम, और 60वें पर्सेन्टाइल पर बैठी है," वह कहता है। मीरा आगे झुकती है। "क्या इसका अर्थ है कि मूल्य शांत हो रहे हैं, या हम केवल एक गर्म महीने की तुलना और भी गर्म वर्ष से कर रहे हैं?"

एक अकेला डेटा कार्ड पटल की तीन इंच के स्थान में चार अलग-अलग सुराग समेटे रहता है। इन्हें एक साथ पढ़ने के लिए यह जानना आवश्यक है कि प्रत्येक परत क्या नापती है—और उसकी सीमा कहाँ समाप्त होती है।

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="डेटा टाइल की संरचना">
  <title>डेटा टाइल की संरचना</title>
  <desc>एक मानक डेटा टाइल के चार घटक कैसे एक अकेले कच्चे आँकड़े के ऊपर संदर्भ की परतें जोड़ते हैं।</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="how-to-read-a-data-tile-hi__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="how-to-read-a-data-tile-hi__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#3730A3" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#3730A3" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="how-to-read-a-data-tile-hi__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="how-to-read-a-data-tile-hi__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="how-to-read-a-data-tile-hi__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="how-to-read-a-data-tile-hi__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#how-to-read-a-data-tile-hi__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#how-to-read-a-data-tile-hi__blurShadow)"/>
  </g>

  <g id="how-to-read-a-data-tile-hi__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="172" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">डेटा टाइल की संरचना</text>
    <text x="960" y="226" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.40s;"><rect x="200" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><circle cx="375" cy="362" r="32" fill="#0F766E"/><text x="375" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">1</text><text x="375" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">ताज़ा आँकड़ा</text><text x="375" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">वस्तुस्थिति: अंतिम दर्ज</text><text x="375" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">अवधि के अंत में यह पैमाना</text><text x="375" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">कहाँ खड़ा था।</text></g><line x1="556" y1="580" x2="584" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.60s;"/><polygon points="584,580 572,571 572,589" fill="#64748B" class="svga-late" style="animation-delay:0.60s;"/><g class="svga-btn" style="animation-delay:0.75s;"><rect x="590" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#3730A3" stroke-width="3"/><circle cx="765" cy="362" r="32" fill="#3730A3"/><text x="765" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">2</text><text x="765" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">डेल्टा और तीर</text><text x="765" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">रुझान: ठीक पिछली रिलीज़</text><text x="765" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">की तुलना में बदलाव और</text><text x="765" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">गति।</text></g><line x1="946" y1="580" x2="974" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.95s;"/><polygon points="974,580 962,571 962,589" fill="#64748B" class="svga-late" style="animation-delay:0.95s;"/><g class="svga-btn" style="animation-delay:1.10s;"><rect x="980" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><circle cx="1155" cy="362" r="32" fill="#C2410C"/><text x="1155" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">3</text><text x="1155" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">पर्सेन्टाइल रैंक</text><text x="1155" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">मानक: पुराने इतिहास के</text><text x="1155" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">सापेक्ष यह स्तर कितना</text><text x="1155" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">ऊँचा या नीचा है।</text></g><line x1="1336" y1="580" x2="1364" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:1.30s;"/><polygon points="1364,580 1352,571 1352,589" fill="#64748B" class="svga-late" style="animation-delay:1.30s;"/><g class="svga-btn" style="animation-delay:1.45s;"><rect x="1370" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#DC2626" stroke-width="3"/><circle cx="1545" cy="362" r="32" fill="#DC2626"/><text x="1545" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">4</text><text x="1545" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">सारांश टैग</text><text x="1545" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">दौर: सहज भाषा में</text><text x="1545" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">निष्कर्ष कि स्थिति ऊँची</text><text x="1545" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">है, तटस्थ है या सुस्त है।</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">एक मानक डेटा टाइल के चार घटक कैसे एक अकेले कच्चे आँकड़े के ऊपर संदर्भ की परतें जोड़ते हैं।</figcaption>
</figure>

## नवीन आँकड़ा: वस्तुस्थिति की एक झलक

**डेटा टाइल पर दिखने वाला मुख्य आँकड़ा आपको बताता है कि दर्ज किए गए एक समय-बिंदु पर कोई संकेतक कहाँ स्थित है।** चाहे यह महँगाई का आँकड़ा हो, विनिर्माण गतिविधि का पैमाना हो, या ऋण वृद्धि की संख्या, यह प्राथमिक आँकड़ा केवल थर्मामीटर का पाठ्यांक है (*केवल उदाहरण के लिए*)। यह केवल यही उत्तर देता है कि सबसे हालिया प्रकाशित अवधि में क्या हुआ, इससे अधिक कुछ नहीं।

क्योंकि आर्थिक आँकड़ों को जुटाने और सत्यापित करने में समय लगता है, इसलिए यह झलक सदा पीछे देखने वाली होती है। जब कोई कार्ड 5.2% की खुदरा महँगाई दिखाता है, तो यह नहीं बताता कि आज सुबह आप किराना दुकान पर क्या भुगतान कर रहे हैं। यह दर्ज करता है कि बीते हुए पूरे महीने के दौरान मूल्यों का क्या व्यवहार रहा।

---

## झुकाव और डेल्टा: दिशा और गति

**तीर के साथ दिखने वाली छोटी गौण संख्या नवीन आँकड़े और पिछली अवधि के बीच का अंतर दर्शाती है।** "−0.4%" के साथ 5.2% का पाठ्यांक यह बताता है कि पिछली बार यह आँकड़ा 5.6% था (5.2 − 5.6 = −0.4)। यह डेल्टा गति प्रदान करता है: क्या पैमाना गति पकड़ रहा है, धीमा हो रहा है, या समतल हो रहा है?

| टाइल का घटक | उदाहरण पाठ्यांक | यह क्या उत्तर देता है |
| --- | --- | --- |
| नवीन आँकड़ा | 5.2% | आज संख्या कहाँ खड़ी है |
| डेल्टा (बदलाव) | −0.4% | स्थिति ही में यह किस दिशा में बढ़ा |
| पर्सेन्टाइल रैंक | 60वाँ पर्सेन्टाइल | ऐतिहासिक रूप से यह स्तर कितना सामान्य है |
| सारांश टैग | तटस्थ / मध्यम | यह संख्या किस काल को दर्शाती है |

नीचे की ओर जाता डेल्टा आपको बताता है कि दर धीमी हुई है, यह नहीं कि मूल्य गिर गए हैं। यदि कोई सूचकांक 5.6% की दर से बढ़ता है और फिर 5.2% की दर से बढ़ता है, तो मूल्य अभी भी बढ़ रहे हैं, बस थोड़ी धीमी गति से।

---

## पर्सेन्टाइल रैंक: ऐतिहासिक पैमाना

**पर्सेन्टाइल रैंक नवीन संख्या को उसके अपने पुराने इतिहास के सापेक्ष 0 से 100 के पैमाने पर रखती है।** यदि कोई संकेतक पाँच-वर्षीय अवलोकन अवधि में 60वें पर्सेन्टाइल पर है, तो इसका अर्थ है कि उस अवधि के लगभग 60% दर्ज पाठ्यांक 5.2% से कम या उसके बराबर थे, जबकि लगभग 40% अधिक थे।

बिना पर्सेन्टाइल के, कच्चे आँकड़े भ्रम में डालते हैं। किसी अस्थिरता पैमाने पर 16 का पाठ्यांक तब तक कम लगता है जब तक आप यह न जान लें कि इसकी सामान्य सीमा 10 से 30 है। ऋण वृद्धि में 7% का पाठ्यांक तब तक ऊँचा लगता है जब तक आपको पता न चले कि कई वर्षों की मध्यिका 11% है। पर्सेन्टाइल मनमाने पैमानों को हटाकर यह स्पष्ट करता है कि आज का आँकड़ा सामान्य है या असामान्य।

*जिज्ञासुओं के लिए: पर्सेन्टाइल रैंक पूरी तरह से अवलोकन अवधि पर निर्भर करती है। कोई पाठ्यांक शांत तीन-वर्षीय खिड़की में 80वें पर्सेन्टाइल पर हो सकता है, फिर भी पंद्रह वर्षों के उतार-चढ़ाव भरे चक्र में 45वें पर्सेन्टाइल पर आ सकता है।*

---

## सारांश पंक्ति: सहज भाषाई संदर्भ

**कार्ड के निचले भाग में दी गई संक्षिप्त पंक्ति स्तर और पर्सेन्टाइल के मेल को एक सरल भाषाई नाम में बदल देती है।** आपको तीन कच्चे आँकड़ों को समझने के लिए जूझने देने के बजाय, सारांश पंक्ति यह इंगित करती है कि परिस्थितियाँ तंग हैं, सहायक हैं, ऊँची हैं या सुस्त हैं।

यह टिप्पणी एक व्याख्यात्मक सहायता है, कोई भविष्य बताने वाला सूत्र नहीं। यह आपको मानसिक गणना से बचाने के लिए वर्तमान स्थिति को संक्षेप में प्रस्तुत करती है, जिससे आपको एक दृष्टि में यह देखने में सहायता मिलती है कि संकेतक किसी चरम क्षेत्र में है या अपने ऐतिहासिक मध्य के निकट है।

---

## डेटा टाइल आपको क्या नहीं बता सकती

- **वर्तमान वास्तविकता के रूप में दिखने वाली देरी।** आर्थिक आँकड़े हफ़्तों या महीनों के विलंब से आते हैं, जिसका अर्थ है कि एक टाइल उन परिस्थितियों को दर्शाती है जो आँकड़ा प्रकाशित होने से बहुत पहले ही बन रही थीं।
- **अवलोकन अवधि की विकृति।** असामान्य रूप से मंदी वाले तीन वर्षों पर आकलित 90वाँ पर्सेन्टाइल ऐतिहासिक रूप से चरम दिखाई देगा, भले ही वह पूरे आर्थिक चक्र में एक साधारण स्तर का प्रतिनिधित्व करता हो।
- **धीमी गति को गिरावट समझ लेना।** वृद्धि या महँगाई की टाइल पर नकारात्मक बदलाव ऊपर की ओर एक छोटा कदम दिखाता है, संकुचन या गिरते मूल्य स्तरों में बदलाव नहीं।
- **अलग-थलग पाठ्यांक।** एक टाइल अर्थव्यवस्था का केवल एक अंग दिखाती है; ऋण माँग की जाँच किए बिना ब्याज दरों या मुद्रा आपूर्ति को देखना एक अधूरा चित्र बनाता है।

---

## पटल पर वापसी

मीरा देव के पटल पर 60वें पर्सेन्टाइल के निशान को छूती है। "तो 5.2% पाँच-वर्षीय मध्यिका से थोड़ा ऊपर है, और ऋण 0.4% का अर्थ केवल यह है कि मूल्य पिछले महीने की तुलना में धीमी गति से बढ़े, यह नहीं कि सामान सस्ता हो गया।" देव सिर हिलाता है। "कार्ड हमें बताता है कि गाड़ी कहाँ है, यह नहीं कि आगे सड़क कहाँ मुड़ती है।"

---

## याद रखने योग्य एक प्रश्न

*जब मैं इस डेटा टाइल को देखता हूँ, तो क्या मैं यह पढ़ रहा हूँ कि पिछले महीने कोई संकेतक कहाँ था, या यह मान बैठता हूँ कि यह मुझे बताता है कि आगे क्या होगा?*

**सीधी बात:** एक डेटा टाइल आपको स्पष्ट ऐतिहासिक निर्देशांक देती है—स्तर, दिशा और सापेक्ष स्थिति—किंतु यह मोड़ के बिंदुओं, नीतिगत परिवर्तनों या अप्रत्याशित आपूर्ति के झटकों का अनुमान नहीं लगा सकती।

**टर्मिनल पर देखें:** [सभी टाइलें](/economy/)

---

## अपनी समझ परखें

**1. यदि कोई डेटा कार्ड −0.3% के डेल्टा के साथ खुदरा महँगाई 5.5% दिखाता है, तो यह नकारात्मक डेल्टा क्या दर्शाता है?**

- **A.** महीने के दौरान पूरी अर्थव्यवस्था में नित्य के उपभोक्ता मूल्य सीधे गिर गए।
- **B.** मूल्य बढ़ते रहे, किंतु पिछले महीने की तुलना में थोड़ी धीमी वार्षिक दर से।
- **C.** महँगाई की ऐतिहासिक पर्सेन्टाइल रैंक में ठीक तीन प्रतिशत अंकों की गिरावट आई।
- **D.** नमूने की त्रुटियों के कारण आँकड़ा जुटाने वाली संस्था ने पुराने रिकॉर्ड में 0.3% की कटौती की।

<details><summary>उत्तर देखें</summary>

**B. मूल्य बढ़ते रहे, किंतु पिछले महीने की तुलना में थोड़ी धीमी वार्षिक दर से।** — धनात्मक महँगाई दर पर नकारात्मक बदलाव का अर्थ है कि मूल्य अभी भी बढ़ रहे हैं, किंतु पिछली अवधि की तुलना में वृद्धि की गति धीमी हो गई है।

</details>

**2. पाँच-वर्षीय अवलोकन अवधि पर 80वें पर्सेन्टाइल रैंक का किसी आर्थिक पैमाने के लिए क्या अर्थ है?**

- **A.** आने वाले पाँच वर्षों में इस संकेतक के 20% और बढ़ने का अनुमान है।
- **B.** उस पाँच-वर्षीय इतिहास के अस्सी प्रतिशत महीनों में मान कम या इसके बराबर थे।
- **C.** वर्तमान पाठ्यांक अब तक दर्ज सबसे निचले स्तर से 80% अधिक है।
- **D.** यह पैमाना वर्तमान में देश के अन्य 80% क्षेत्रों से उत्तम प्रदर्शन कर रहा है।

<details><summary>उत्तर देखें</summary>

**B. उस पाँच-वर्षीय इतिहास के अस्सी प्रतिशत महीनों में मान कम या इसके बराबर थे।** — 80वाँ पर्सेन्टाइल यह इंगित करता है कि उस विशिष्ट अवलोकन अवधि के 80% ऐतिहासिक पाठ्यांक वर्तमान मान के बराबर या उससे नीचे रहे हैं।

</details>

**3. एक ही कच्चा आँकड़ा दो अलग-अलग मंचों पर दो पूरी तरह से अलग पर्सेन्टाइल रैंक क्यों दे सकता है?**

- **A.** हो सकता है कि एक मंच अलग अवलोकन अवधि या ऐतिहासिक तुलना की अलग खिड़की का उपयोग कर रहा हो।
- **B.** पर्सेन्टाइल वर्तमान में प्रचलित मानक ब्याज दरों से अपने आप गुणा हो जाते हैं।
- **C.** वित्तीय नियम सार्वजनिक एजेंसियों को पर्सेन्टाइल से दलाली शुल्क घटाने के लिए बाध्य करते हैं।
- **D.** विभिन्न मंच कानूनी रूप से गणितीय मध्यिका की विरोधी परिभाषाओं का उपयोग करने के लिए विवश हैं।

<details><summary>उत्तर देखें</summary>

**A. हो सकता है कि एक मंच अलग अवलोकन अवधि या ऐतिहासिक तुलना की अलग खिड़की का उपयोग कर रहा हो।** — पर्सेन्टाइल रैंकिंग पूरी तरह से चुने गए नमूने पर निर्भर करती है; शांत तीन-वर्षीय अवधि के मुकाबले मापना दस-वर्षीय चक्र के मुकाबले मापने से बहुत अलग दिखेगा।

</details>

---

*यह मार्गदर्शिका केवल सामान्य शैक्षिक उद्देश्य के लिए है। यह बाज़ार और आर्थिक आँकड़ों की कार्यप्रणाली समझाती है और व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है।*

### आगे पढ़ें

- **शब्दावली:** [पर्सेन्टाइल रैंक](/hi/glossary/#percentile-rank) · [अवलोकन अवधि](/hi/glossary/#lookback-window) · [डेल्टा](/hi/glossary/#delta) · [आर्थिक संकेतक](/hi/glossary/#economic-indicator) · [काल का नाम](/hi/glossary/#regime-label)
