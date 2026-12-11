---
title: "म्यूचुअल फंड क्या है: यूनिट, NAV और इसकी आंतरिक संरचना"
slug: "what-is-a-mutual-fund-nav"
description: "म्यूचुअल फंड किस प्रकार पूँजी एकत्र करता है, स्वामित्व को यूनिटों में बाँटता है, शुद्ध परिसंपत्ति मूल्य (NAV) निकालता है और देखरेख को प्रबंधन से अलग रखता है।"
canonical: "https://markets.fundyourfreedom.in/hi/guides/what-is-a-mutual-fund-nav/"
lang: "hi"
domain: "concepts"
track: "Mutual Fund Basics"
level: "foundation"
prerequisites: []
also_covers: ["शुद्ध परिसंपत्ति मूल्य (NAV) की व्याख्या", "म्यूचुअल फंड यूनिट और AUM", "AMC, ट्रस्टी और कस्टोडियन की संरचना"]
terminal_section: "मार्गदर्शिकाएँ"
terminal_anchor: "/guides/"
last_reviewed: "2026-12-10"
---

# म्यूचुअल फंड क्या है: यूनिट, NAV और इसकी आंतरिक संरचना

*इस मार्गदर्शिका के अंत तक आप समझ जाएँगे कि म्यूचुअल फंड पूँजी को यूनिटों में कैसे जोड़ता है, NAV की गणना कैसे होती है और ट्रस्ट संरचना आपके स्वामित्व की सुरक्षा कैसे करती है।*

सुबह की चाय पीते हुए तुषार अपने खाते के विवरण को देखता है। "इस म्यूचुअल फंड का NAV ₹20 है, जबकि एक अन्य फंड ₹200 पर है," वह कहता है। "₹20 वाला फंड बहुत सस्ता है, इसलिए इसमें बढ़ने की अधिक संभावना होगी।" रितु अपने कप को रोकती है। "फंड किसी कंपनी का शेयर नहीं होता, तुषार। ₹20 केवल यह बताता है कि आज इसके एक टुकड़े का मूल्य क्या है, यह नहीं कि वह कोई सस्ता सौदा है।"

म्यूचुअल फंड किसी रियायती वस्तु की तरह नहीं बिकता। प्रति यूनिट मूल्य को कंपनी के शेयर भाव जैसा समझना फंड के लेखांकन वाले हिस्से और उसके वास्तविक अंतर्निहित मूल्य के बीच भ्रम पैदा करता है।

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="म्यूचुअल फंड पूँजी का जीवन-चक्र">
  <title>म्यूचुअल फंड पूँजी का जीवन-चक्र</title>
  <desc>म्यूचुअल फंड ट्रस्ट संरचना के माध्यम से निवेशकों की पूँजी कैसे आगे बढ़ती है और यूनिट तथा NAV बनाती है।</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="what-is-a-mutual-fund-nav-hi__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="what-is-a-mutual-fund-nav-hi__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#3730A3" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#3730A3" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="what-is-a-mutual-fund-nav-hi__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="what-is-a-mutual-fund-nav-hi__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="what-is-a-mutual-fund-nav-hi__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="what-is-a-mutual-fund-nav-hi__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#what-is-a-mutual-fund-nav-hi__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#what-is-a-mutual-fund-nav-hi__blurShadow)"/>
  </g>

  <g id="what-is-a-mutual-fund-nav-hi__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="172" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">म्यूचुअल फंड पूँजी का जीवन-चक्र</text>
    <text x="960" y="226" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.40s;"><rect x="200" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><circle cx="375" cy="362" r="32" fill="#0F766E"/><text x="375" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">1</text><text x="375" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">पूँजी एकत्रीकरण</text><text x="375" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">निवेशक एक साझे ट्रस्ट</text><text x="375" y="545" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">योजना में धन जमा करते हैं</text><text x="375" y="575" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">और अपनी पूँजी के अनुपात</text><text x="375" y="605" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">में यूनिट प्राप्त करते</text><text x="375" y="635" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">हैं।</text></g><line x1="556" y1="580" x2="584" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.60s;"/><polygon points="584,580 572,571 572,589" fill="#64748B" class="svga-late" style="animation-delay:0.60s;"/><g class="svga-btn" style="animation-delay:0.75s;"><rect x="590" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#3730A3" stroke-width="3"/><circle cx="765" cy="362" r="32" fill="#3730A3"/><text x="765" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">2</text><text x="765" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">स्वतंत्र अभिरक्षा</text><text x="765" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">प्रतिभूतियाँ एक स्वतंत्र</text><text x="765" y="545" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">कस्टोडियन के पास सुरक्षित</text><text x="765" y="575" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">रहती हैं, जबकि AMC निवेश</text><text x="765" y="605" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">निर्णयों का प्रबंधन करती</text><text x="765" y="635" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">है।</text></g><line x1="946" y1="580" x2="974" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.95s;"/><polygon points="974,580 962,571 962,589" fill="#64748B" class="svga-late" style="animation-delay:0.95s;"/><g class="svga-btn" style="animation-delay:1.10s;"><rect x="980" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><circle cx="1155" cy="362" r="32" fill="#C2410C"/><text x="1155" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">3</text><text x="1155" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">पोर्टफोलियो का</text><text x="1155" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">मूल्यांकन</text><text x="1155" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">बाज़ार बंद होने पर कुल</text><text x="1155" y="573" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">परिसंपत्तियों का</text><text x="1155" y="603" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">मूल्यांकन किया जाता है और</text><text x="1155" y="633" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">शुद्ध संपत्ति निकालने के</text><text x="1155" y="663" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">लिए परिचालन देनदारियों को</text><text x="1155" y="693" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">घटाया जाता है।</text></g><line x1="1336" y1="580" x2="1364" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:1.30s;"/><polygon points="1364,580 1352,571 1352,589" fill="#64748B" class="svga-late" style="animation-delay:1.30s;"/><g class="svga-btn" style="animation-delay:1.45s;"><rect x="1370" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#DC2626" stroke-width="3"/><circle cx="1545" cy="362" r="32" fill="#DC2626"/><text x="1545" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">4</text><text x="1545" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">NAV निर्धारण</text><text x="1545" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">दिन का आधिकारिक प्रति</text><text x="1545" y="545" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">यूनिट मूल्य तय करने के</text><text x="1545" y="575" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">लिए शुद्ध परिसंपत्तियों</text><text x="1545" y="605" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">को कुल बकाया यूनिटों से</text><text x="1545" y="635" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">भाग दिया जाता है।</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">म्यूचुअल फंड ट्रस्ट संरचना के माध्यम से निवेशकों की पूँजी कैसे आगे बढ़ती है और यूनिट तथा NAV बनाती है।</figcaption>
</figure>

## पूँजी का संचयन और यूनिट जारी करना

**म्यूचुअल फंड एक निवेश ट्रस्ट है जो प्रतिभूतियों की एक साझी टोकरी खरीदने के लिए हज़ारों व्यक्तियों से धन एकत्र करता है।** जब आप ₹10,000 निवेश करते हैं, तो आप शेयरों या ऋणपत्रों की कोई अलग छोटी टोकरी नहीं खरीद रहे होते। इसके स्थान पर, आपका धन एक बड़े समूह में सम्मिलित हो जाता है जिसे प्रबंधनाधीन परिसंपत्तियाँ (AUM) कहा जाता है।

किसका कितना अंश है, यह निश्चित करने के लिए फंड इस सामूहिक पूँजी को समान भागों में बाँटता है जिन्हें **यूनिट** कहा जाता है। योजना के भीतर प्रत्येक यूनिट का हर संपत्ति और नकद शेष पर समान अधिकार होता है। यदि कुल 5,000 यूनिट जारी करने वाले फंड में से आपके पास 500 यूनिट हैं, तो पूरी सामूहिक टोकरी में आपका स्वामित्व ठीक दसवाँ भाग है (*केवल उदाहरणार्थ*)।

---

## शुद्ध परिसंपत्ति मूल्य (NAV) की गणना कैसे होती है

**शुद्ध परिसंपत्ति मूल्य सभी परिचालन देनदारियों और प्रबंधन शुल्कों को चुकाने के बाद एक यूनिट का सटीक बाज़ार मूल्य है।** शेयर बाज़ार में क्षण-प्रति-क्षण बदलने वाले शेयरों के विपरीत, एक ओपन-एंडेड म्यूचुअल फंड बाज़ार बंद होने के बाद प्रत्येक कारोबारी दिन के अंत में केवल एक ही NAV की गणना करता है।

लेखांकन की गणना तीन चरणों में होती है (*केवल उदाहरणार्थ*):

| मद | समूह में मूल्य |
| --- | --- |
| निवेश संग्रह की परिसंपत्तियों का कुल बाज़ार मूल्य | ₹1,05,000 |
| देनदारियाँ, लेखा-परीक्षण शुल्क और परिचालन व्यय | ₹5,000 |
| फंड की शुद्ध परिसंपत्तियाँ | **₹1,00,000** |
| निवेशकों को जारी कुल यूनिट | 5,000 यूनिट |
| **प्रति यूनिट शुद्ध परिसंपत्ति मूल्य (₹1,00,000 ÷ 5,000)** | **₹20** |

यदि आप इस दिन ₹10,000 का निवेश करते हैं, तो फंड आपको ₹20 के NAV से भाग देकर 500 यूनिट आवंटित करता है। यदि कल देनदारियाँ स्थिर रहते हुए संग्रह के शेयरों का मूल्य बढ़कर ₹1,20,000 हो जाता है, तो NAV बढ़ जाएगा, जिससे बिना कुछ किए ही आपकी 500 यूनिटों का बाज़ार मूल्य बढ़ जाएगा।

*जिज्ञासु पाठकों के लिए: अधिक खरीदारों के आने से फंड की NAV नहीं बढ़ती। नई खरीद केवल नया नकद जोड़ती है और वर्तमान NAV पर नई यूनिटें बनाती है, जिससे प्रति यूनिट मूल्य अपरिवर्तित रहता है।*

---

## तीन-स्तरीय ट्रस्ट संरचना

**भारत में म्यूचुअल फंड एक ट्रस्ट के रूप में बनाए जाते हैं ताकि आपके धन का प्रबंधन करने वाले लोग इसे भौतिक रूप से अपने पास न रख सकें।** यह कानूनी रूप से जिम्मेदारियों को अलग-अलग करके आपकी संपत्ति की रक्षा करता है:

- **प्रायोजक और ट्रस्टी बोर्ड।** प्रायोजक ट्रस्ट की स्थापना करता है। ट्रस्टियों के पास न्यासिता का दायित्व होता है; उनका एकमात्र कानूनी कार्य यह सुनिश्चित करना है कि योजना पूरी तरह से यूनिट-धारकों के सर्वोत्तम हित में चले।
- **एसेट मैनेजमेंट कंपनी (AMC)।** यह ट्रस्टियों द्वारा नियुक्त परिचालन कंपनी है। यहाँ पोर्टफोलियो प्रबंधक और विश्लेषक दैनिक खरीद-बिक्री के निर्णय लेते हैं।
- **कस्टोडियन।** बाज़ार नियामक के साथ पंजीकृत एक स्वतंत्र संस्था जो सभी प्रतिभूतियों और नकदी को भौतिक या इलेक्ट्रॉनिक रूप से सुरक्षित रखती है। AMC कस्टोडियन को खरीद या बिक्री का निर्देश देती है, किंतु AMC सीधे उस तिजोरी में हाथ डालकर आपकी संपत्ति नहीं निकाल सकती।

---

## जहाँ NAV और फंड की कार्यप्रणाली भ्रम में डालती है

- **NAV मूल्यांकन का पैमाना नहीं है।** ₹10 के NAV वाला फंड ₹100 के NAV वाले फंड से सस्ता नहीं होता। यदि दोनों फंड समान पोर्टफोलियो रखते हैं और 10% बढ़ते हैं, तो किसी भी फंड में ₹10,000 का निवेश ठीक ₹1,000 का ही लाभ देगा।
- **AUM प्रबंधक की कुशलता नहीं दर्शाता।** ₹50,000 करोड़ का प्रबंधन करने वाले फंड ने निवेशकों का भारी विश्वास अर्जित किया है, किंतु बड़ा आकार बाज़ार भाव को प्रभावित किए बिना छोटी कंपनियों के शेयरों की खरीद-बिक्री को कठिन बना सकता है।
- **NAV बाज़ार मूल्य से बदलता है, फंड यूनिटों की माँग और आपूर्ति से नहीं।** यदि एक ही दोपहर में 100,000 लोग म्यूचुअल फंड में निवेश करते हैं, तो भी NAV में एक पैसे की भी वृद्धि नहीं होती। फंड जमा हुए नए नकद के अनुपात में केवल नई यूनिटें जारी कर देता है।
- **दैनिक NAV दो सत्रों के बीच के उतार-चढ़ाव को छिपा लेता है।** क्योंकि NAV दिन में केवल एक बार घोषित होता है, यह केवल यह बताता है कि फंड की संपत्तियाँ किस भाव पर बंद हुईं। यह सुबह के व्यापार के दौरान आए बड़े उतार-चढ़ावों के बारे में कुछ नहीं बताता।

---

## चाय के समय पर वापसी

तुषार अपनी बहीखाता डायरी नीचे रखता है। "तो यदि मैं ₹10,000 निवेश करता हूँ, तो ₹20 पर 500 यूनिट मिलना ठीक वही वृद्धि देगा जो ₹200 पर 50 यूनिट मिलने से मिलेगी, बशर्ते दोनों पोर्टफोलियो का प्रदर्शन समान रहे।" रितु मुस्कुराती है। "सटीक। आप पोर्टफोलियो का एक अंश खरीद रहे हैं, कोई रियायती वस्तु नहीं।"

---

## याद रखने योग्य एक प्रश्न

*जब मैं किसी फंड का NAV देखता हूँ, तो क्या मैं पोर्टफोलियो की अंतर्निहित परिसंपत्ति वृद्धि का मूल्यांकन कर रहा हूँ, या यूनिट के छोटे आकार को ही निवेश का मूल्य मान बैठता हूँ?*

**सीधी बात:** म्यूचुअल फंड का NAV दिन के अंत में किसी साझे पोर्टफोलियो के प्रति यूनिट लेखांकन मूल्य को मापता है, यह नहीं कि वह पोर्टफोलियो कल कितनी गति से बढ़ सकता है।

---

## अपनी समझ परखें

**1. यदि फंड A का NAV ₹15 है और फंड B का NAV ₹150 है, तो कौन सा कथन गणितीय रूप से उचित है?**

- **A.** फंड A अधिक सस्ता है और इसमें फंड B की तुलना में ऊपर जाने की अधिक संभावना है।
- **B.** दोनों फंडों में ₹30,000 का निवेश समान रुपये की वृद्धि देगा यदि उनके पोर्टफोलियो 8% बढ़ते हैं।
- **C.** फंड B का मूल्यांकन अधिक हो चुका है और इसमें गिरावट का जोखिम अधिक है।
- **D.** समान निवेश राशि के लिए फंड A, फंड B की तुलना में कम यूनिटें आवंटित करेगा।

<details><summary>उत्तर देखें</summary>

**B. दोनों फंडों में ₹30,000 का निवेश समान रुपये की वृद्धि देगा यदि उनके पोर्टफोलियो 8% बढ़ते हैं।** — NAV केवल प्रति यूनिट लेखांकन का एक भाग है। 8% की दर से बढ़ने वाले पोर्टफोलियो में ₹30,000 का निवेश ₹2,400 का ही लाभ देगा, चाहे वह ₹15 पर 2,000 यूनिट के रूप में हो या ₹150 पर 200 यूनिट के रूप में।

</details>

**2. म्यूचुअल फंड के NAV पर क्या प्रभाव पड़ता है जब नए निवेशकों का एक बड़ा समूह योजना में ₹500 करोड़ जमा करता है?**

- **A.** खरीदारों की भारी माँग के कारण NAV उछाल के साथ बढ़ता है।
- **B.** NAV गिर जाता है क्योंकि फंड को वर्तमान मालिकों की हिस्सेदारी घटानी पड़ती है।
- **C.** NAV अपरिवर्तित रहता है क्योंकि आने वाले नकद के ठीक अनुपात में नई यूनिटें जारी की जाती हैं।
- **D.** अगले कारोबारी दिन बाज़ार खुलने तक NAV स्थिर कर दिया जाता है।

<details><summary>उत्तर देखें</summary>

**C. NAV अपरिवर्तित रहता है क्योंकि आने वाले नकद के ठीक अनुपात में नई यूनिटें जारी की जाती हैं।** — ओपन-एंडेड फंड नकद के बदले वर्तमान NAV पर नई यूनिटें बनाते हैं। क्योंकि परिसंपत्तियाँ और यूनिटों की संख्या दोनों समान अनुपात में बढ़ती हैं, इसलिए प्रति यूनिट मूल्य पर निवेशकों के पूँजी प्रवाह का कोई प्रभाव नहीं पड़ता।

</details>

**3. म्यूचुअल फंड एसेट मैनेजमेंट कंपनी (AMC) से अलग एक स्वतंत्र कस्टोडियन की सहायता क्यों लेता है?**

- **A.** यह सुनिश्चित करने के लिए कि निवेश शोध किसी बाहरी एजेंसी द्वारा किया जाए।
- **B.** यूनिट-धारकों को न्यूनतम निश्चित प्रतिफल की गारंटी देने के लिए।
- **C.** निवेशक की परिसंपत्तियों की सुरक्षा के लिए ताकि निर्णय लेने वाले प्रबंधक प्रतिभूतियों या नकदी को सीधे न निकाल सकें।
- **D.** शेयर बाज़ार में शेयरों के दैनिक बंद भाव निर्धारित करने के लिए।

<details><summary>उत्तर देखें</summary>

**C. निवेशक की परिसंपत्तियों की सुरक्षा के लिए ताकि निर्णय लेने वाले प्रबंधक प्रतिभूतियों या नकदी को सीधे न निकाल सकें।** — कस्टोडियन भौतिक या इलेक्ट्रॉनिक प्रतिभूतियों को स्वतंत्र रूप से रखता है। यह निवेशकों की पूँजी को सुरक्षित रखता है ताकि AMC के अधिकारी पोर्टफोलियो के धन का दुरुपयोग न कर सकें।

</details>

**4. एक फंड के पास ₹2,10,000 मूल्य की परिसंपत्तियाँ हैं और ₹10,000 की देनदारियाँ हैं। यदि कुल 10,000 यूनिटें बकाया हैं, तो NAV क्या है?**

- **A.** ₹21
- **B.** ₹20
- **C.** ₹22
- **D.** ₹19

<details><summary>उत्तर देखें</summary>

**B. ₹20** — शुद्ध परिसंपत्तियाँ = परिसंपत्तियाँ (₹2,10,000) − देनदारियाँ (₹10,000) = ₹2,00,000। इसे 10,000 यूनिटों से भाग देने पर प्रति यूनिट ₹20 का NAV प्राप्त होता है।

</details>

---

*यह मार्गदर्शिका केवल सामान्य शैक्षिक उद्देश्य के लिए है। यह बाज़ार और आर्थिक आँकड़ों की कार्यप्रणाली समझाती है और व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है।*

### आगे पढ़ें

- **शब्दावली:** [शुद्ध परिसंपत्ति मूल्य (NAV)](/hi/glossary/#net-asset-value) · [प्रबंधनाधीन परिसंपत्तियाँ (AUM)](/hi/glossary/#assets-under-management) · [एसेट मैनेजमेंट कंपनी (AMC)](/hi/glossary/#asset-management-company) · [ट्रस्टी](/hi/glossary/#trustee) · [कस्टोडियन](/hi/glossary/#custodian) · [म्यूचुअल फंड यूनिट](/hi/glossary/#mutual-fund-unit)
