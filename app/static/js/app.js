const UI_STRINGS = {
  'hi-IN': {
    billPreview: (t) => `Bill total ${t} rupees. Confirm karein.`,
    billSaved: (t) => `Bill saved! Total ₹${t}.`,
    expenseSaved: (t) => `Expense saved: ₹${t}.`,
    wakeAck: 'Haan boliye, main sun raha hoon.',
    wakeIdle: 'Wake word: Say "Hello..."',
    billCancelled: 'Bill cancel kar diya gaya.',
    placeholder: 'Tap mic or say "5 chai aur 3 samosa becha", then "Confirm"',
    chip1Label: '+ 5 Chai, 3 Samosa',
    chip1Phrase: '5 chai aur 3 samosa becha',
    chip2Label: '+ 2L Milk ₹65',
    chip2Phrase: '2 litre doodh 65 rupye kharida',
    chip3Label: 'Aaj ka hisaab?',
    chip3Phrase: 'Aaj ka hisaab bata',
    notUnderstood: "Samajh nahi aaya. Try: '5 chai aur 3 samosa becha' ya '2 litre doodh 65 rupye kharida'.",
    navDashboard: 'Dashboard', navBilling: 'Voice Billing', navExpenses: 'Expenses & History',
    navInventory: 'Inventory', navInsights: 'Insights & Buying', navReports: 'Reports',
    navAdvisor: 'AI Advisor', navSettings: 'Settings',
    kpiSales: "Aaj ki Bikri", kpiExpenses: "Aaj ka Kharcha", kpiProfit: "Anumanit Munafa",
    kpiTarget: "Rozana Target", kpiSameDay: "Aaj ki kharidari",
    billingTitle: "Voice Billing Counter", billingSub: "Bol kar bill banayein. Confirm ke bina save nahi hoga.",
    btnConfirm: "Confirm & Save", btnCancel: "Cancel", micTap: "Bolne ke liye mic dabayein",
    micListening: "Sun raha hoon... Poora bolein (rokne ke liye tap karein)",
    inputPlaceholder: "Ya yahan type karein (e.g. 5 chai aur 3 samosa becha)...", parseBtn: "Bhejein",
    dash7DayTitle: "7-Din ki Bikri", dashTopTitle: "Sabse Zyada Bikne Wale Items", dashRecentTitle: "Haal ke Bills & Kharch",
    dashVerdictTitle: "Aaj ka Munafa Verdict", btnViewAll: "Sab Dekhein",
    expLogTitle: "Kharcha / Kharidari Likhein", lblIngredient: "Samaan", lblUnit: "Unit", lblQty: "Matra", lblPriceUnit: "Rate (₹)",
    btnPreviewExp: "Kharcha Preview & Confirm", expPriceAlertsTitle: "Rate Badhne ke Alerts", txHistoryTitle: "Sabhi Transactions",
    invStockTitle: "Stock aur Restock Alerts", invRecipesTitle: "Khane ki Recipes",
    procTitle: "Kal ke liye kya kharidein?", btnReadAloud: "Sunayein", procRecsTitle: "Kharidne ki Salah",
    dayCalcTitle: "Kisi bhi Din ka Hisaab", repTitle: "Vyapar Report", repSub: "Date range chunein, CSV download ya print karein.",
    btnGenerate: "Report Banayein", advTitle: "VoiceDhanda Business Advisor",
    advSub: "Aapke asli sales aur stock data par adharit salah.", advWelcome: "Aaj ki kamai, milk stock, ya kal ki kharidari ke bare mein poochein.",
    btnAsk: "Poochein", askEarn: "Aaj kitni kamai hui?", askBuy: "Kal kya kharidna hai?", askWhy: "Munafa kam kyun hai?", askMilk: "Kitna doodh bacha hai?",
    setProfileTitle: "Dukaan ki Jankari", lblBizName: "Dukaan ka Naam", lblCity: "Shehar", lblTarget: "Rozana Target (₹)", lblLang: "Bhasha",
    restockedMsg: (ing, qty, unit) => `${ing} restock ho gaya: ab ${qty} ${unit} hai.`,
    openedView: (v) => `${v} khul gaya.`,
    addedIngredient: (n, q, u) => `${n} (${q} ${u}) saman mein jod diya.`,
    recipeSaved: (f, q, i) => `Recipe save hui: ${f} mein ${q} ${i}.`,
    targetUpdated: (t) => `Daily target ₹${t} set ho gaya.`,
    menuAdded: (n, p) => `Menu mein ${n} ₹${p} par jod diya.`,
    removedItem: (n) => `${n} hata diya.`,
    updatedItem: (n, q) => `${n} ab ${q} ho gaya.`,
    menuRemoved: (n) => `${n} menu se hata diya.`,
    recipeRemoved: (f, i) => `${f} recipe se ${i} hata diya.`,
    confirmAction: (d) => `${d} Confirm karein ya cancel?`,
    actionFailed: 'Yeh kaam poora nahi ho saka. Kripya item ka naam check karein.',
  },
  'ta-IN': {
    billPreview: (t) => `பில் மொத்தம் ${t} ரூபாய். உறுதிப்படுத்த Confirm சொல்லவும்.`,
    billSaved: (t) => `பில் சேமிக்கப்பட்டது! மொத்தம் ₹${t}.`,
    expenseSaved: (t) => `செலவு சேமிக்கப்பட்டது: ₹${t}.`,
    wakeAck: 'சொல்லுங்கள், நான் கேட்கிறேன்.',
    wakeIdle: 'Wake word: "Hello..." எனச் சொல்லவும்',
    billCancelled: 'பில் ரத்து செய்யப்பட்டது.',
    placeholder: 'மைக்கைத் தட்டி "5 டீ, 3 சமோசா" எனச் சொல்லவும், பிறகு "Confirm" சொல்லவும்',
    chip1Label: '+ 5 டீ, 3 சமோசா',
    chip1Phrase: '5 டீ 3 சமோசா',
    chip2Label: '+ 2L பால் ₹65',
    chip2Phrase: '2 litre doodh 65 rupye kharida',
    chip3Label: 'இன்றைய கணக்கு?',
    chip3Phrase: 'இன்றைய கணக்கு',
    notUnderstood: "புரியவில்லை. '5 டீ 3 சமோசா' அல்லது 'leamon soda' என முயற்சிக்கவும்.",
    navDashboard: 'முகப்பு', navBilling: 'குரல் பில்லிங்', navExpenses: 'செலவு & வரலாறு',
    navInventory: 'சரக்கு', navInsights: 'ஆலோசனை & கொள்முதல்', navReports: 'அறிக்கைகள்',
    navAdvisor: 'AI ஆலோசகர்', navSettings: 'அமைப்புகள்',
    kpiSales: 'இன்றைய விற்பனை', kpiExpenses: 'இன்றைய செலவு', kpiProfit: 'மதிப்பிடப்பட்ட லாபம்',
    kpiTarget: 'தினசரி இலக்கு', kpiSameDay: 'இன்றைய கொள்முதல்',
    billingTitle: 'குரல் பில்லிங் கவுண்டர்', billingSub: 'பொருட்களைச் சொல்லுங்கள். உறுதிப்படுத்திய பிறகே சேமிக்கப்படும்.',
    btnConfirm: 'உறுதிப்படுத்தி சேமி', btnCancel: 'ரத்து செய்', micTap: 'பேச மைக்கைத் தட்டவும்',
    micListening: 'கேட்கிறது... முழுமையாகப் பேசுங்கள் (நிறுத்த தட்டவும்)',
    inputPlaceholder: 'அல்லது இங்கே தட்டச்சு செய்யவும் (எ.கா. 5 டீ 3 சமோசா)...', parseBtn: 'அனுப்பு',
    dash7DayTitle: '7-நாள் விற்பனை போக்கு', dashTopTitle: 'அதிகம் விற்பனையானவை', dashRecentTitle: 'சமீபத்திய பரிவர்த்தனைகள்',
    dashVerdictTitle: 'இன்றைய லாப முடிவு', btnViewAll: 'அனைத்தையும் பார்',
    expLogTitle: 'செலவு / கொள்முதல் பதிவு', lblIngredient: 'பொருள்', lblUnit: 'அலகு', lblQty: 'அளவு', lblPriceUnit: 'விலை (₹)',
    btnPreviewExp: 'செலவை சரிபார்த்து சேமி', expPriceAlertsTitle: 'விலை உயர்வு எச்சரிக்கை', txHistoryTitle: 'பரிவர்த்தனை வரலாறு',
    invStockTitle: 'சரக்கு & இருப்பு எச்சரிக்கை', invRecipesTitle: 'உணவு → பொருட்கள் செய்முறை',
    procTitle: 'நாளை என்ன வாங்க வேண்டும்?', btnReadAloud: 'ஒலிக்கவும்', procRecsTitle: 'வாங்க வேண்டியவை',
    dayCalcTitle: 'குறிப்பிட்ட நாள் கணக்கு & ஆலோசனை', repTitle: 'வணிக செயல்திறன் அறிக்கை', repSub: 'தேதியைத் தேர்ந்தெடுத்து CSV அல்லது Print எடுக்கவும்.',
    btnGenerate: 'உருவாக்கு', advTitle: 'VoiceDhanda வணிக ஆலோசகர்',
    advSub: 'உங்கள் விற்பனை மற்றும் இருப்பு தரவுகளின் அடிப்படையில் பதில் அளிக்கிறது.', advWelcome: 'இன்றைய வருமானம், பால் இருப்பு, அல்லது நாளைய கொள்முதல் பற்றி கேளுங்கள்.',
    btnAsk: 'கேள்', askEarn: 'இன்று எவ்வளவு வருமானம்?', askBuy: 'நாளை என்ன வாங்க வேண்டும்?', askWhy: 'லாபம் ஏன் குறைவு?', askMilk: 'எவ்வளவு பால் உள்ளது?',
    setProfileTitle: 'கடை விவரம்', lblBizName: 'கடை பெயர்', lblCity: 'நகரம்', lblTarget: 'தினசரி இலக்கு (₹)', lblLang: 'மொழி',
    restockedMsg: (ing, qty, unit) => `${ing} இருப்பு சேர்க்கப்பட்டது: தற்போது ${qty} ${unit}.`,
    openedView: (v) => `${v} திறக்கப்பட்டது.`,
    addedIngredient: (n, q, u) => `பொருள் சேர்க்கப்பட்டது: ${n} (${q} ${u}).`,
    recipeSaved: (f, q, i) => `செய்முறை சேமிக்கப்பட்டது: ${f} - ${q} ${i}.`,
    targetUpdated: (t) => `தினசரி இலக்கு ₹${t} என மாற்றப்பட்டது.`,
    menuAdded: (n, p) => `மெனுவில் ${n} ₹${p} சேர்க்கப்பட்டது.`,
    removedItem: (n) => `${n} நீக்கப்பட்டது.`,
    updatedItem: (n, q) => `${n} எண்ணிக்கை ${q} ஆக மாற்றப்பட்டது.`,
    menuRemoved: (n) => `மெனுவில் இருந்து ${n} நீக்கப்பட்டது.`,
    recipeRemoved: (f, i) => `${f} செய்முறையிலிருந்து ${i} நீக்கப்பட்டது.`,
    confirmAction: (d) => `${d} உறுதிப்படுத்த Confirm அல்லது ரத்து சொல்லவும்.`,
    actionFailed: 'செயல்படுத்த முடியவில்லை. பொருளின் பெயரைச் சரிபார்க்கவும்.',
  },
  'kn-IN': {
    billPreview: (t) => `ಬಿಲ್ ಒಟ್ಟು ${t} ರೂಪಾಯಿ. ದೃಢೀಕರಿಸಲು Confirm ಹೇಳಿ.`,
    billSaved: (t) => `ಬಿಲ್ ಉಳಿಸಲಾಗಿದೆ! ಒಟ್ಟು ₹${t}.`,
    expenseSaved: (t) => `ಖರ್ಚು ಉಳಿಸಲಾಗಿದೆ: ₹${t}.`,
    wakeAck: 'ಹೇಳಿ, ನಾನು ಕೇಳುತ್ತಿದ್ದೇನೆ.',
    wakeIdle: 'Wake word: "Hello..." ಎಂದು ಹೇಳಿ',
    billCancelled: 'ಬಿಲ್ ರದ್ದುಗೊಳಿಸಲಾಗಿದೆ.',
    placeholder: 'ಮೈಕ್ ಒತ್ತಿ "5 ಚಹಾ, 3 ಸಮೋಸಾ" ಎಂದು ಹೇಳಿ, ನಂತರ "Confirm" ಹೇಳಿ',
    chip1Label: '+ 5 ಚಹಾ, 3 ಸಮೋಸಾ',
    chip1Phrase: '5 ಚಹಾ 3 ಸಮೋಸಾ',
    chip2Label: '+ 2L ಹಾಲು ₹65',
    chip2Phrase: '2 litre doodh 65 rupye kharida',
    chip3Label: 'ಇಂದಿನ ಲೆಕ್ಕ?',
    chip3Phrase: 'ಇಂದಿನ ಲೆಕ್ಕ',
    notUnderstood: "ಅರ್ಥವಾಗಲಿಲ್ಲ. '5 ಚಹಾ 3 ಸಮೋಸಾ' ಅಥವಾ '2 litre doodh 65 rupye kharida' ಪ್ರಯತ್ನಿಸಿ.",
    navDashboard: 'ಡ್ಯಾಶ್‌ಬೋರ್ಡ್', navBilling: 'ಧ್ವನಿ ಬಿಲ್ಲಿಂಗ್', navExpenses: 'ಖರ್ಚು ಮತ್ತು ಇತಿಹಾಸ',
    navInventory: 'ದಾಸ್ತಾನು', navInsights: 'ಸಲಹೆ ಮತ್ತು ಖರೀದಿ', navReports: 'ವರದಿಗಳು',
    navAdvisor: 'AI ಸಲಹೆಗಾರ', navSettings: 'ಸೆಟ್ಟಿಂಗ್‌ಗಳು',
    kpiSales: 'ಇಂದಿನ ಮಾರಾಟ', kpiExpenses: 'ಇಂದಿನ ಖರ್ಚು', kpiProfit: 'ಅಂದಾಜು ಲಾಭ',
    kpiTarget: 'ದೈನಂದಿನ ಗುರಿ', kpiSameDay: 'ಇಂದಿನ ಖರೀದಿ',
    billingTitle: 'ಧ್ವನಿ ಬಿಲ್ಲಿಂಗ್ ಕೌಂಟರ್', billingSub: 'ವಸ್ತುಗಳನ್ನು ಹೇಳಿ. ದೃಢೀಕರಿಸುವ ಮೊದಲು ಉಳಿಸುವುದಿಲ್ಲ.',
    btnConfirm: 'ದೃಢೀಕರಿಸಿ ಮತ್ತು ಉಳಿಸಿ', btnCancel: 'ರದ್ದುಮಾಡಿ', micTap: 'ಮಾತನಾಡಲು ಮೈಕ್ ಒತ್ತಿ',
    micListening: 'ಕೇಳುತ್ತಿದೆ... ಪೂರ್ತಿ ಮಾತನಾಡಿ (ನಿಲ್ಲಿಸಲು ಒತ್ತಿ)',
    inputPlaceholder: 'ಅಥವಾ ಇಲ್ಲಿ ಟೈಪ್ ಮಾಡಿ (ಉದಾ. 5 ಚಹಾ 3 ಸಮೋಸಾ)...', parseBtn: 'ಕಳುಹಿಸಿ',
    dash7DayTitle: '7-ದಿನದ ಮಾರಾಟ ಪ್ರವೃತ್ತಿ', dashTopTitle: 'ಹೆಚ್ಚು ಮಾರಾಟವಾಗುವ ವಸ್ತುಗಳು', dashRecentTitle: 'ಇತ್ತೀಚಿನ ವಹಿವಾಟುಗಳು',
    dashVerdictTitle: 'ಇಂದಿನ ಲಾಭದ ತೀರ್ಪು', btnViewAll: 'ಎಲ್ಲ ನೋಡಿ',
    expLogTitle: 'ಖರ್ಚು / ಖರೀದಿ ದಾಖಲಿಸಿ', lblIngredient: 'ಪದಾರ್ಥ', lblUnit: 'ಘಟಕ', lblQty: 'ಪ್ರಮಾಣ', lblPriceUnit: 'ದರ (₹)',
    btnPreviewExp: 'ಖರ್ಚು ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಉಳಿಸಿ', expPriceAlertsTitle: 'ಬೆಲೆ ಏರಿಕೆ ಎಚ್ಚರಿಕೆಗಳು', txHistoryTitle: 'ವಹಿವಾಟು ಇತಿಹಾಸ',
    invStockTitle: 'ದಾಸ್ತಾನು ಮತ್ತು ಮರುಪೂರಣ ಎಚ್ಚರಿಕೆ', invRecipesTitle: 'ಆಹಾರ → ಪದಾರ್ಥ ಪಾಕವಿಧಾನ',
    procTitle: 'ನಾಳೆ ಏನು ಖರೀದಿಸಬೇಕು?', btnReadAloud: 'ಓದಿ ಹೇಳಿ', procRecsTitle: 'ಶಿಫಾರಸು ಮಾಡಿದ ಖರೀದಿಗಳು',
    dayCalcTitle: 'ನಿರ್ದಿಷ್ಟ ದಿನದ ಲೆಕ್ಕ ಮತ್ತು ಸಲಹೆ', repTitle: 'ವ್ಯಾಪಾರ ವರದಿ', repSub: 'ದಿನಾಂಕ ಆಯ್ಕೆಮಾಡಿ CSV ಡೌನ್‌ಲೋಡ್ ಅಥವಾ Print ಮಾಡಿ.',
    btnGenerate: 'ರಚಿಸಿ', advTitle: 'VoiceDhanda ವ್ಯಾಪಾರ ಸಲಹೆಗಾರ',
    advSub: 'ನಿಮ್ಮ ನೈಜ ಮಾರಾಟ ಮತ್ತು ದಾಸ್ತಾನು ಆಧಾರಿತ ಉತ್ತರಗಳು.', advWelcome: 'ಇಂದಿನ ಗಳಿಕೆ, ಹಾಲು ದಾಸ್ತಾನು, ಅಥವಾ ನಾಳೆಯ ಖರೀದಿ ಬಗ್ಗೆ ಕೇಳಿ.',
    btnAsk: 'ಕೇಳಿ', askEarn: 'ಇಂದು ಎಷ್ಟು ಗಳಿಸಿದೆ?', askBuy: 'ನಾಳೆ ಏನು ಖರೀದಿಸಬೇಕು?', askWhy: 'ಲಾಭ ಏಕೆ ಕಡಿಮೆ?', askMilk: 'ಎಷ್ಟು ಹಾಲು ಉಳಿದಿದೆ?',
    setProfileTitle: 'ವ್ಯಾಪಾರ ವಿವರ', lblBizName: 'ಅಂಗಡಿ ಹೆಸರು', lblCity: 'ನಗರ', lblTarget: 'ದೈನಂದಿನ ಗುರಿ (₹)', lblLang: 'ಭಾಷೆ',
    restockedMsg: (ing, qty, unit) => `${ing} ಮರುಪೂರಣವಾಗಿದೆ: ಈಗ ${qty} ${unit} ಇದೆ.`,
    openedView: (v) => `${v} ತೆರೆಯಲಾಗಿದೆ.`,
    addedIngredient: (n, q, u) => `ಪದಾರ್ಥ ಸೇರಿಸಲಾಗಿದೆ: ${n} (${q} ${u}).`,
    recipeSaved: (f, q, i) => `ಪಾಕವಿಧಾನ ಉಳಿಸಲಾಗಿದೆ: ${f} - ${q} ${i}.`,
    targetUpdated: (t) => `ದೈನಂದಿನ ಗುರಿ ₹${t} ಗೆ ನವೀಕರಿಸಲಾಗಿದೆ.`,
    menuAdded: (n, p) => `ಮೆನುಗೆ ${n} ₹${p} ಸೇರಿಸಲಾಗಿದೆ.`,
    removedItem: (n) => `${n} ತೆಗೆದುಹಾಕಲಾಗಿದೆ.`,
    updatedItem: (n, q) => `${n} ಪ್ರಮಾಣ ${q} ಆಗಿದೆ.`,
    menuRemoved: (n) => `ಮೆನುವಿನಿಂದ ${n} ತೆಗೆದುಹಾಕಲಾಗಿದೆ.`,
    recipeRemoved: (f, i) => `${f} ಪಾಕವಿಧಾನದಿಂದ ${i} ತೆಗೆದುಹಾಕಲಾಗಿದೆ.`,
    confirmAction: (d) => `${d} ದೃಢೀಕರಿಸಲು Confirm ಅಥವಾ ರದ್ದು ಹೇಳಿ.`,
    actionFailed: 'ಪೂರ್ಣಗೊಳಿಸಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ. ಹೆಸರನ್ನು ಪರಿಶೀಲಿಸಿ.',
  },
  'te-IN': {
    billPreview: (t) => `బిల్ మొత్తం ${t} రూపాయలు. Confirm చెప్పండి.`,
    billSaved: (t) => `బిల్ సేవ్ అయింది! మొత్తం ₹${t}.`,
    expenseSaved: (t) => `ఖర్చు సేవ్ అయింది: ₹${t}.`,
    wakeAck: 'చెప్పండి, వింటున్నాను.',
    wakeIdle: 'Wake word: "Hello..." అని చెప్పండి',
    billCancelled: 'బిల్లు రద్దు చేయబడింది.',
    placeholder: 'మైక్ నొక్కి "5 టీ, 3 సమోసా" అని చెప్పండి, తర్వాత "Confirm" చెప్పండి',
    chip1Label: '+ 5 టీ, 3 సమోసా',
    chip1Phrase: '5 టీ 3 సమోసా',
    chip2Label: '+ 2L పాలు ₹65',
    chip2Phrase: '2 litre doodh 65 rupye kharida',
    chip3Label: 'ఈ రోజు లెక్క?',
    chip3Phrase: 'ఈ రోజు లెక్క',
    notUnderstood: "అర్థం కాలేదు. '5 టీ 3 సమోసా' ప్రయత్నించండి.",
    navDashboard: 'డాష్‌బోర్డ్', navBilling: 'వాయిస్ బిల్లింగ్', navExpenses: 'ఖర్చులు & చరిత్ర',
    navInventory: 'స్టాక్', navInsights: 'సలహాలు & కొనుగోలు', navReports: 'నివేదికలు',
    navAdvisor: 'AI సలహాదారు', navSettings: 'సెట్టింగ్స్',
    kpiSales: 'ఈ రోజు అమ్మకాలు', kpiExpenses: 'ఈ రోజు ఖర్చు', kpiProfit: 'అంచనా లాభం',
    kpiTarget: 'రోజువారీ లక్ష్యం', kpiSameDay: 'ఈ రోజు కొనుగోలు',
    billingTitle: 'వాయిస్ బిల్లింగ్ కౌంటర్', billingSub: 'ఐటమ్స్ చెప్పండి. నిర్ధారించే వరకు సేవ్ కాదు.',
    btnConfirm: 'నిర్ధారించి సేవ్ చేయి', btnCancel: 'రద్దు చేయి', micTap: 'మాట్లాడటానికి మైక్ నొక్కండి',
    micListening: 'వింటున్నాను... పూర్తిగా మాట్లాడండి (ఆపడానికి నొక్కండి)',
    inputPlaceholder: 'లేదా ఇక్కడ టైప్ చేయండి (ఉదా. 5 టీ 3 సమోసా)...', parseBtn: 'పంపు',
    dash7DayTitle: '7-రోజుల అమ్మకాలు', dashTopTitle: 'ఎక్కువగా అమ్ముడయ్యేవి', dashRecentTitle: 'ఇటీవలి లావాదేవీలు',
    dashVerdictTitle: 'నేటి లాభం తీర్పు', btnViewAll: 'అన్నీ చూడండి',
    expLogTitle: 'ఖర్చు నమోదు చేయండి', lblIngredient: 'పదార్థం', lblUnit: 'యూనిట్', lblQty: 'పరిమాణం', lblPriceUnit: 'ధర (₹)',
    btnPreviewExp: 'ఖర్చు సేవ్ చేయండి', expPriceAlertsTitle: 'ధర పెరుగుదల హెచ్చరికలు', txHistoryTitle: 'లావాదేవీ చరిత్ర',
    invStockTitle: 'స్టాక్ & రీస్టాక్ హెచ్చరికలు', invRecipesTitle: 'వంటకం → పదార్థాలు',
    procTitle: 'రేపు ఏమి కొనాలి?', btnReadAloud: 'వినండి', procRecsTitle: 'కొనుగోలు సిఫార్సులు',
    dayCalcTitle: 'నిర్దిష్ట రోజు లెక్క & సలహా', repTitle: 'వ్యాపార నివేదిక', repSub: 'తేదీ ఎంచుకుని CSV లేదా Print తీసుకోండి.',
    btnGenerate: 'రూపొందించు', advTitle: 'VoiceDhanda వ్యాపార సలహాదారు',
    advSub: 'మీ అమ్మకాలు మరియు స్టాక్ ఆధారంగా సమాధానాలు.', advWelcome: 'నేటి ఆదాయం, పాలు స్టాక్, లేదా రేపటి కొనుగోలు గురించి అడగండి.',
    btnAsk: 'అడుగు', askEarn: 'ఈ రోజు ఎంత సంపాదించాను?', askBuy: 'రేపు ఏమి కొనాలి?', askWhy: 'లాభం ఎందుకు తగ్గింది?', askMilk: 'పాలు ఎంత మిగిలాయి?',
    setProfileTitle: 'వ్యాపార వివరాలు', lblBizName: 'షాప్ పేరు', lblCity: 'నగరం', lblTarget: 'రోజువారీ లక్ష్యం (₹)', lblLang: 'భాష',
    restockedMsg: (ing, qty, unit) => `${ing} రీస్టాక్ అయింది: ఇప్పుడు ${qty} ${unit}.`,
    openedView: (v) => `${v} తెరవబడింది.`,
    addedIngredient: (n, q, u) => `పదార్థం జోడించబడింది: ${n} (${q} ${u}).`,
    recipeSaved: (f, q, i) => `వంటకం సేవ్ అయింది: ${f} - ${q} ${i}.`,
    targetUpdated: (t) => `రోజువారీ లక్ష్యం ₹${t} కు మార్చబడింది.`,
    menuAdded: (n, p) => `మెనూలో ${n} ₹${p} జోడించబడింది.`,
    removedItem: (n) => `${n} తొలగించబడింది.`,
    updatedItem: (n, q) => `${n} పరిమాణం ${q} కు మార్చబడింది.`,
    menuRemoved: (n) => `మెనూ నుండి ${n} తొలగించబడింది.`,
    recipeRemoved: (f, i) => `${f} వంటకం నుండి ${i} తొలగించబడింది.`,
    confirmAction: (d) => `${d} Confirm లేదా Cancel చెప్పండి.`,
    actionFailed: 'పూర్తి చేయలేకపోయాము. పేరును తనిఖీ చేయండి.',
  },
  'en-IN': {
    billPreview: (t) => `Bill total is ${t} rupees. Say confirm or tap Confirm.`,
    billSaved: (t) => `Bill saved! Total ₹${t}.`,
    expenseSaved: (t) => `Expense saved: ₹${t}.`,
    wakeAck: 'Yes, I am listening.',
    wakeIdle: 'Wake word: Say "Hello..."',
    billCancelled: 'Bill rejected and cleared.',
    placeholder: 'Tap mic or say "5 chai and 3 samosa", then "Confirm"',
    chip1Label: '+ 5 Chai, 3 Samosa',
    chip1Phrase: '5 chai and 3 samosa',
    chip2Label: '+ 2L Milk ₹65',
    chip2Phrase: '2 litre milk 65 bought',
    chip3Label: "Today's Summary?",
    chip3Phrase: 'today profit summary',
    notUnderstood: "Didn't catch that. Try '5 chai and 3 samosa sold'.",
    navDashboard: 'Dashboard', navBilling: 'Voice Billing', navExpenses: 'Expenses & History',
    navInventory: 'Inventory', navInsights: 'Insights & Buying', navReports: 'Reports',
    navAdvisor: 'AI Advisor', navSettings: 'Settings',
    kpiSales: "Today's Sales", kpiExpenses: "Today's Expenses", kpiProfit: 'Estimated Profit',
    kpiTarget: 'Daily Target', kpiSameDay: 'Same-day purchases',
    billingTitle: 'Voice Billing Counter', billingSub: 'Speak items & quantities. Nothing saves until confirmed.',
    btnConfirm: 'Confirm & Save', btnCancel: 'Cancel', micTap: 'Tap microphone to speak',
    micListening: 'Listening... Speak your full sentence (tap to stop)',
    inputPlaceholder: 'Type voice command fallback (e.g. 2 tea, 1 samosa)...', parseBtn: 'Parse',
    dash7DayTitle: '7-Day Sales Trend', dashTopTitle: 'Top Selling Items', dashRecentTitle: 'Recent Transactions',
    dashVerdictTitle: 'End-of-Day Verdict', btnViewAll: 'View All',
    expLogTitle: 'Log Purchase / Expense', lblIngredient: 'Ingredient', lblUnit: 'Unit', lblQty: 'Quantity', lblPriceUnit: 'Price per unit (₹)',
    btnPreviewExp: 'Preview & Confirm Expense', expPriceAlertsTitle: 'Ingredient Price Alerts', txHistoryTitle: 'Transaction History',
    invStockTitle: 'Ingredient Stock & Restock Alerts', invRecipesTitle: 'Food → Ingredient Recipes',
    procTitle: 'What should I buy tomorrow?', btnReadAloud: 'Read Aloud', procRecsTitle: 'Recommended Purchases',
    dayCalcTitle: 'Particular Day Calculation & Advice', repTitle: 'Business Performance Report', repSub: 'Filter by date range, export CSV, or print summary.',
    btnGenerate: 'Generate', advTitle: 'VoiceDhanda Business Advisor',
    advSub: 'Answers using your observed sales, stock, and price history — never invents numbers.', advWelcome: "Ask me anything about today's earnings, top-selling items, milk stock, or tomorrow's buying plan.",
    btnAsk: 'Ask', askEarn: 'How much did I earn today?', askBuy: 'What should I buy tomorrow?', askWhy: 'Why is my profit lower?', askMilk: 'How much milk do I have left?',
    setProfileTitle: 'Business Profile', lblBizName: 'Business Name', lblCity: 'City', lblTarget: 'Daily Earning Target (₹)', lblLang: 'Preferred Language',
    restockedMsg: (ing, qty, unit) => `Restocked ${ing}: now ${qty} ${unit}.`,
    openedView: (v) => `Opened ${v}.`,
    addedIngredient: (n, q, u) => `Added ingredient ${n} (${q} ${u}).`,
    recipeSaved: (f, q, i) => `Recipe saved: ${f} uses ${q} ${i}.`,
    targetUpdated: (t) => `Daily target updated to ₹${t}.`,
    menuAdded: (n, p) => `Added ${n} at ₹${p} to menu.`,
    removedItem: (n) => `Removed ${n}.`,
    updatedItem: (n, q) => `Updated ${n} to ${q}.`,
    menuRemoved: (n) => `Removed ${n} from menu.`,
    recipeRemoved: (f, i) => `Removed ${i} from ${f} recipe.`,
    confirmAction: (d) => `${d} Say Confirm to proceed or Cancel to reject.`,
    actionFailed: 'Could not complete that action. Please check the item name.',
  },
  'bn-IN': {
    billPreview: (t) => `বিল মোট ${t} টাকা। নিশ্চিত করতে Confirm বলুন।`,
    billSaved: (t) => `বিল সেভ হয়েছে! মোট ₹${t}।`,
    expenseSaved: (t) => `খরচ সেভ হয়েছে: ₹${t}।`,
    wakeAck: 'হ্যাঁ বলুন, আমি শুনছি।',
    wakeIdle: 'Wake word: "Hello..." বলুন',
    billCancelled: 'বিল বাতিল করা হয়েছে।',
    placeholder: 'মাইকে ট্যাপ করে "5 চা, 3 সমোসা" বলুন, তারপর "Confirm" বলুন',
    chip1Label: '+ 5 চা, 3 সমোসা',
    chip1Phrase: '5 chai aur 3 samosa becha',
    chip2Label: '+ 2L দুধ ₹65',
    chip2Phrase: '2 litre doodh 65 rupye kharida',
    chip3Label: 'আজকের হিসাব?',
    chip3Phrase: 'today profit summary',
    notUnderstood: "বুঝতে পারিনি। '5 chai aur 3 samosa' চেষ্টা করুন।",
    navDashboard: 'ড্যাশবোর্ড', navBilling: 'ভয়েস বিলিং', navExpenses: 'খরচ ও ইতিহাস',
    navInventory: 'ইনভেন্টরি', navInsights: 'পরামর্শ ও কেনাকাটা', navReports: 'রিপোর্ট',
    navAdvisor: 'AI উপদেষ্টা', navSettings: 'সেটিংস',
    kpiSales: 'আজকের বিক্রি', kpiExpenses: 'আজকের খরচ', kpiProfit: 'আনুমানিক লাভ',
    kpiTarget: 'দৈনিক লক্ষ্য', kpiSameDay: 'আজকের কেনাকাটা',
    billingTitle: 'ভয়েস বিলিং কাউন্টার', billingSub: 'আইটেম বলুন। নিশ্চিত না করা পর্যন্ত সেভ হবে না।',
    btnConfirm: 'নিশ্চিত ও সেভ', btnCancel: 'বাতিল', micTap: 'কথা বলতে মাইক চাপুন',
    micListening: 'শুনছি... পুরো কথা বলুন (থামাতে চাপুন)',
    inputPlaceholder: 'অথবা এখানে টাইপ করুন (যেমন 5 চা 3 সমোসা)...', parseBtn: 'পাঠান',
    dash7DayTitle: '৭-দিনের বিক্রির ধারা', dashTopTitle: 'সেরা বিক্রিত আইটেম', dashRecentTitle: 'সাম্প্রতিক লেনদেন',
    dashVerdictTitle: 'আজকের লাভের হিসাব', btnViewAll: 'সব দেখুন',
    expLogTitle: 'খরচ / কেনাকাটা লিখুন', lblIngredient: 'উপাদান', lblUnit: 'একক', lblQty: 'পরিমাণ', lblPriceUnit: 'দাম (₹)',
    btnPreviewExp: 'খরচ যাচাই ও সেভ', expPriceAlertsTitle: 'দাম বৃদ্ধির সতর্কতা', txHistoryTitle: 'লেনদেনের ইতিহাস',
    invStockTitle: 'স্টক ও রিস্টক সতর্কতা', invRecipesTitle: 'খাবার → উপাদান রেসিপি',
    procTitle: 'আগামীকাল কী কিনবেন?', btnReadAloud: 'শুনুন', procRecsTitle: 'কেনার পরামর্শ',
    dayCalcTitle: 'নির্দিষ্ট দিনের হিসাব ও পরামর্শ', repTitle: 'ব্যবসার রিপোর্ট', repSub: 'তারিখ বেছে নিয়ে CSV বা Print নিন।',
    btnGenerate: 'তৈরি করুন', advTitle: 'VoiceDhanda ব্যবসায়িক উপদেষ্টা',
    advSub: 'আপনার আসল বিক্রি ও স্টকের তথ্যের ওপর ভিত্তি করে উত্তর।', advWelcome: 'আজকের আয়, দুধের স্টক, বা আগামীকালের কেনাকাটা সম্পর্কে জিজ্ঞাসা করুন।',
    btnAsk: 'জিজ্ঞাসা', askEarn: 'আজ কত আয় হয়েছে?', askBuy: 'কাল কী কিনব?', askWhy: 'লাভ কম কেন?', askMilk: 'কতটা দুধ আছে?',
    setProfileTitle: 'দোকানের তথ্য', lblBizName: 'দোকানের নাম', lblCity: 'শহর', lblTarget: 'দৈনিক লক্ষ্য (₹)', lblLang: 'ভাষা',
    restockedMsg: (ing, qty, unit) => `${ing} রিস্টক হয়েছে: এখন ${qty} ${unit}।`,
    openedView: (v) => `${v} খোলা হয়েছে।`,
    addedIngredient: (n, q, u) => `উপাদান যোগ হয়েছে: ${n} (${q} ${u})।`,
    recipeSaved: (f, q, i) => `রেসিপি সেভ হয়েছে: ${f} - ${q} ${i}।`,
    targetUpdated: (t) => `দৈনিক লক্ষ্য ₹${t} সেট হয়েছে।`,
    menuAdded: (n, p) => `মেনুতে ${n} ₹${p} যোগ হয়েছে।`,
    removedItem: (n) => `${n} সরানো হয়েছে।`,
    updatedItem: (n, q) => `${n} এখন ${q} হয়েছে।`,
    menuRemoved: (n) => `মেনু থেকে ${n} সরানো হয়েছে।`,
    recipeRemoved: (f, i) => `${f} রেসিপি থেকে ${i} সরানো হয়েছে।`,
    confirmAction: (d) => `${d} নিশ্চিত করতে Confirm অথবা বাতিল বলুন।`,
    actionFailed: 'কাজটি সম্পন্ন করা যায়নি। নামটি পরীক্ষা করুন।',
  },
  'mr-IN': {
    billPreview: (t) => `बिल एकूण ${t} रुपये. खात्री करण्यासाठी Confirm म्हणा.`,
    billSaved: (t) => `बिल सेव्ह झाले! एकूण ₹${t}.`,
    expenseSaved: (t) => `खर्च सेव्ह झाला: ₹${t}.`,
    wakeAck: 'हो बोला, मी ऐकत आहे.',
    wakeIdle: 'Wake word: "Hello..." म्हणा',
    billCancelled: 'बिल रद्द केले आहे.',
    placeholder: 'माइक दाबून "5 चहा, 3 समोसा" म्हणा, नंतर "Confirm" म्हणा',
    chip1Label: '+ 5 चहा, 3 समोसा',
    chip1Phrase: '5 chai aur 3 samosa becha',
    chip2Label: '+ 2L दूध ₹65',
    chip2Phrase: '2 litre doodh 65 rupye kharida',
    chip3Label: 'आजचा हिशोब?',
    chip3Phrase: 'today profit summary',
    notUnderstood: "समजले नाही. '5 chai aur 3 samosa' वापरून पहा.",
    navDashboard: 'डॅशबोर्ड', navBilling: 'व्हॉइस बिलिंग', navExpenses: 'खर्च आणि इतिहास',
    navInventory: 'साठा', navInsights: 'सल्ला आणि खरेदी', navReports: 'अहवाल',
    navAdvisor: 'AI सल्लागार', navSettings: 'सेटिंग्ज',
    kpiSales: 'आजची विक्री', kpiExpenses: 'आजचा खर्च', kpiProfit: 'अंदाजे नफा',
    kpiTarget: 'दैनिक लक्ष्य', kpiSameDay: 'आजची खरेदी',
    billingTitle: 'व्हॉइस बिलिंग काउंटर', billingSub: 'वस्तू सांगा. खात्री केल्याशिवाय सेव्ह होणार नाही.',
    btnConfirm: 'खात्री करा आणि सेव्ह करा', btnCancel: 'रद्द करा', micTap: 'बोलण्यासाठी माइक दाबा',
    micListening: 'ऐकत आहे... पूर्ण बोला (थांबवण्यासाठी दाबा)',
    inputPlaceholder: 'किंवा येथे टाइप करा (उदा. 5 चहा 3 समोसा)...', parseBtn: 'पाठवा',
    dash7DayTitle: '७-दिवसांची विक्री', dashTopTitle: 'सर्वाधिक विकले जाणारे पदार्थ', dashRecentTitle: 'अलीकडील व्यवहार',
    dashVerdictTitle: 'आजचा नफा अंदाज', btnViewAll: 'सर्व पहा',
    expLogTitle: 'खर्च / खरेदी नोंदवा', lblIngredient: 'साहित्य', lblUnit: 'एकक', lblQty: 'प्रमाण', lblPriceUnit: 'दर (₹)',
    btnPreviewExp: 'खर्च तपासून सेव्ह करा', expPriceAlertsTitle: 'भाववाढ इशारे', txHistoryTitle: 'व्यवहारांचा इतिहास',
    invStockTitle: 'साठा आणि रीस्टॉक इशारे', invRecipesTitle: 'पदार्थ → साहित्य पाककृती',
    procTitle: 'उद्या काय खरेदी करावे?', btnReadAloud: 'ऐका', procRecsTitle: 'खरेदी शिफारसी',
    dayCalcTitle: 'विशिष्ट दिवसाचा हिशोब आणि सल्ला', repTitle: 'व्यवसाय अहवाल', repSub: 'तारीख निवडून CSV किंवा Print काढा.',
    btnGenerate: 'तयार करा', advTitle: 'VoiceDhanda व्यवसाय सल्लागार',
    advSub: 'तुमच्या प्रत्यक्ष विक्री आणि साठ्यावर आधारित सल्ला.', advWelcome: 'आजची कमाई, दुधाचा साठा किंवा उद्याच्या खरेदीबद्दल विचारा.',
    btnAsk: 'विचारा', askEarn: 'आज किती कमाई झाली?', askBuy: 'उद्या काय खरेदी करू?', askWhy: 'नफा कमी का आहे?', askMilk: 'दूध किती शिल्लक आहे?',
    setProfileTitle: 'व्यवसाय माहिती', lblBizName: 'दुकानाचे नाव', lblCity: 'शहर', lblTarget: 'दैनिक लक्ष्य (₹)', lblLang: 'भाषा',
    restockedMsg: (ing, qty, unit) => `${ing} रीस्टॉक झाले: आता ${qty} ${unit} आहे.`,
    openedView: (v) => `${v} उघडले आहे.`,
    addedIngredient: (n, q, u) => `साहित्य जोडले: ${n} (${q} ${u}).`,
    recipeSaved: (f, q, i) => `पाककृती सेव्ह झाली: ${f} - ${q} ${i}.`,
    targetUpdated: (t) => `दैनिक लक्ष्य ₹${t} सेट केले आहे.`,
    menuAdded: (n, p) => `मेनूमध्ये ${n} ₹${p} जोडले.`,
    removedItem: (n) => `${n} काढले आहे.`,
    updatedItem: (n, q) => `${n} आता ${q} झाले आहे.`,
    menuRemoved: (n) => `मेनूमधून ${n} काढले आहे.`,
    recipeRemoved: (f, i) => `${f} पाककृतीमधून ${i} काढले आहे.`,
    confirmAction: (d) => `${d} खात्री करण्यासाठी Confirm किंवा रद्द म्हणा.`,
    actionFailed: 'ही क्रिया पूर्ण होऊ शकली नाही. नाव तपासा.',
  },
};

function tStr(key, ...args) {
  const lang = state.vendor?.language || 'hi-IN';
  const pack = UI_STRINGS[lang] || UI_STRINGS['hi-IN'];
  const val = pack[key] || UI_STRINGS['hi-IN'][key];
  return typeof val === 'function' ? val(...args) : val;
}

const VIEW_TITLES = {
  dashboard: ['Dashboard', "Today's overview • Demo Mode"],
  billing: ['Voice Billing', 'Confirm-before-save • Deterministic totals'],
  expenses: ['Expenses & History', 'Purchase logs, price alerts & audit trail'],
  inventory: ['Inventory & Recipes', 'Recipe-linked stock & restock alerts'],
  insights: ['Insights & Procurement', "Tomorrow's buying plan & day-by-day advice"],
  reports: ['Business Reports', 'Date-range analytics, CSV export & print'],
  assistant: ['AI Business Advisor', 'Ask questions grounded in your business data'],
  settings: ['Settings & Demo', 'Business profile, menu items & API status'],
};

const state = {
  currentView: 'dashboard',
  isRecording: false,
  userWantsListening: false,
  handsFree: false,
  wakeActiveUntil: 0,
  silenceTimer: null,
  noSpeechTimer: null,
  recordInterval: null,
  recordSeconds: 0,
  latestTranscript: '',
  isSpeaking: false,
  currentAudio: null,
  selectedDate: new Date().toISOString().slice(0, 10),
  vendor: null,
  summary: null,
  pendingBill: null,
  lastSpokenText: '',
  procurementSummary: '',
  onboardingStep: 1,
  apiStatus: { gemini: false, weather: false, sarvam: false, wispr: false },
  recognition: null,
};

function formatCurrency(amount) {
  const num = Math.round(Number(amount || 0));
  return '₹' + num.toLocaleString('en-IN');
}

function showToast(message, type = 'info') {
  const container = document.getElementById('toast-container');
  const el = document.createElement('div');
  el.className = `toast ${type}`;
  el.textContent = message;
  container.appendChild(el);
  setTimeout(() => el.remove(), 3200);
}

async function api(method, path, body = null) {
  const opts = { method, headers: { 'Content-Type': 'application/json' } };
  if (body !== null) opts.body = JSON.stringify(body);
  const resp = await fetch(path, opts);
  if (!resp.ok) throw new Error((await resp.text()) || `HTTP ${resp.status}`);
  return resp.json();
}

function refreshIcons() {
  if (window.lucide && typeof window.lucide.createIcons === 'function') {
    window.lucide.createIcons();
  }
}

// ============ NAVIGATION & SHELL ============
function enterWorkspace(initialView = 'dashboard', showGuide = false) {
  document.getElementById('landing-view').classList.add('hidden');
  document.getElementById('app-shell').classList.remove('hidden');
  if (showGuide) {
    document.getElementById('guided-demo-card').classList.remove('hidden');
  }
  switchView(initialView);
}

function backToLanding() {
  document.getElementById('app-shell').classList.add('hidden');
  document.getElementById('landing-view').classList.remove('hidden');
}

function switchView(viewName) {
  state.currentView = viewName;
  document.querySelectorAll('.view-panel').forEach((p) => p.classList.remove('active'));
  const target = document.getElementById(`view-${viewName}`);
  if (target) target.classList.add('active');

  document.querySelectorAll('.nav-link, .mnav-btn').forEach((btn) => {
    btn.classList.toggle('active', btn.dataset.view === viewName);
  });

  const [title, sub] = VIEW_TITLES[viewName] || ['VoiceDhanda', ''];
  const viewKeyMap = {
    dashboard: 'navDashboard', billing: 'navBilling', expenses: 'navExpenses',
    inventory: 'navInventory', insights: 'navInsights', reports: 'navReports',
    assistant: 'navAdvisor', settings: 'navSettings',
  };
  document.getElementById('view-title').textContent = tStr(viewKeyMap[viewName]) || title;
  const isDemo = state.vendor ? Number(state.vendor.is_demo) !== 0 : true;
  const resolvedSub = viewName === 'dashboard'
    ? (isDemo ? "Today's overview • Demo Mode" : `Today's overview • ${state.vendor?.shop_name || 'Live Stall'}`)
    : sub;
  document.getElementById('topbar-subtitle').textContent = resolvedSub;

  if (viewName === 'dashboard') loadDashboard();
  if (viewName === 'expenses') loadExpensesAndHistory();
  if (viewName === 'inventory') loadInventory();
  if (viewName === 'insights') loadInsightsAndProcurement();
  if (viewName === 'reports') loadReports();
  if (viewName === 'settings') loadSettings();
  refreshIcons();
}

// ============ VOICE / TTS / OFFLINE ============
function initSpeechRecognition() {
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SR) {
    document.getElementById('mic-status').textContent = 'Voice unavailable in this browser — use text input below';
    return;
  }
  const recognition = new SR();
  recognition.continuous = true;
  recognition.interimResults = true;
  recognition.lang = state.vendor?.language || 'hi-IN';

  recognition.onstart = () => {
    state.isRecording = true;
    state.latestTranscript = '';
    state.recordSeconds = 0;
    const isActiveListen = !state.handsFree || Date.now() < state.wakeActiveUntil || Boolean(state.pendingBill);
    document.getElementById('mic-button').classList.toggle('recording', isActiveListen);
    document.getElementById('topbar-mic-btn')?.classList.toggle('recording', isActiveListen);
    document.getElementById('audio-bars').classList.toggle('hidden', !isActiveListen);
    document.getElementById('mic-status').textContent = state.handsFree
      ? (isActiveListen ? 'Awake! Speak item, Confirm, or Cancel...' : `🟢 Mic Active — ${tStr('wakeIdle')}`)
      : tStr('micListening');
    clearInterval(state.recordInterval);
    clearTimeout(state.noSpeechTimer);
    if (!state.handsFree) {
      // Turn off tap-to-speak automatically after 3 seconds if no one speaks
      state.noSpeechTimer = setTimeout(() => {
        if (!state.latestTranscript && !state.handsFree && (state.isRecording || state.userWantsListening)) {
          state.userWantsListening = false;
          try { recognition.stop(); } catch (_) {}
          document.getElementById('mic-status').textContent = 'No speech detected (3s) — tap mic to try again';
        }
      }, 3000);
    }
    state.recordInterval = setInterval(() => {
      if (!state.handsFree || Date.now() < state.wakeActiveUntil) {
        state.recordSeconds += 1;
        document.getElementById('mic-timer').textContent = `${state.recordSeconds}s`;
      } else {
        document.getElementById('mic-timer').textContent = '';
      }
    }, 1000);
  };

  recognition.onresult = (event) => {
    if (state.isSpeaking) return;
    let transcript = '';
    // Accumulate high-confidence results to filter out noisy shop background chatter
    for (let i = 0; i < event.results.length; i++) {
      const res = event.results[i];
      const alt = res[0];
      if (res.isFinal && typeof alt.confidence === 'number' && alt.confidence > 0 && alt.confidence < 0.45) {
        continue;
      }
      transcript += alt.transcript + ' ';
    }
    const clean = transcript.trim();
    if (!clean || clean.length < 2) return;
    clearTimeout(state.noSpeechTimer);
    state.latestTranscript = clean;

    const lowerClean = clean.toLowerCase();
    const hasWake = WAKE_REGEX.test(lowerClean);
    const shouldShow =
      !state.handsFree ||
      Date.now() < state.wakeActiveUntil ||
      Boolean(state.pendingBill) ||
      hasWake;
    if (shouldShow) {
      document.getElementById('transcript-text').textContent = clean;
    } else if (state.handsFree) {
      document.getElementById('mic-status').textContent = `🟢 Hearing: "${clean.slice(0, 32)}" — ${tStr('wakeIdle')}`;
    }

    // Wake up faster (600ms) if user said just the wake word in hands-free mode
    const isWakeOnly = state.handsFree && hasWake && !clean.replace(WAKE_REGEX, '').trim();
    clearTimeout(state.silenceTimer);
    state.silenceTimer = setTimeout(() => {
      const toProcess = state.latestTranscript;
      state.latestTranscript = '';
      if (!state.handsFree && state.isRecording) {
        state.userWantsListening = false;
        try { recognition.stop(); } catch (_) {}
      } else if (state.handsFree && state.isRecording) {
        // Restart recognition after processing so the next wake-word session starts with clean results
        try { recognition.stop(); } catch (_) {}
      }
      if (toProcess) {
        if (state.handsFree) handleHandsFreeSpeech(toProcess);
        else handleTranscript(toProcess);
      }
    }, isWakeOnly ? 600 : 2200);
  };

  recognition.onerror = (event) => {
    clearTimeout(state.silenceTimer);
    clearInterval(state.recordInterval);
    if (event.error === 'no-speech' && (state.handsFree || state.userWantsListening)) return;
    state.isRecording = false;
    document.getElementById('mic-button').classList.remove('recording');
    document.getElementById('topbar-mic-btn')?.classList.remove('recording');
    document.getElementById('audio-bars').classList.add('hidden');
    document.getElementById('mic-timer').textContent = '';
    if (event.error === 'not-allowed' || event.error === 'service-not-allowed') {
      state.handsFree = false;
      state.userWantsListening = false;
      updateHandsFreeUI();
      document.getElementById('mic-status').textContent = 'Browser mic blocked/unavailable — use Wispr key or type below';
      showToast('Microphone unavailable in this browser — type below', 'error');
    } else if (event.error === 'network') {
      state.userWantsListening = false;
      document.getElementById('mic-status').textContent = 'Speech service unreachable — type below or add Wispr key';
      showToast('Browser speech service unreachable — type command below', 'info');
    } else {
      document.getElementById('mic-status').textContent = tStr('micTap');
    }
  };

  recognition.onend = () => {
    state.isRecording = false;
    clearInterval(state.recordInterval);
    document.getElementById('mic-button').classList.remove('recording');
    document.getElementById('topbar-mic-btn')?.classList.remove('recording');
    document.getElementById('audio-bars').classList.add('hidden');
    document.getElementById('mic-timer').textContent = '';
    if ((state.handsFree || state.userWantsListening) && !state.isSpeaking) {
      setTimeout(() => {
        if ((state.handsFree || state.userWantsListening) && !state.isRecording && !state.isSpeaking) {
          startRecognitionSafe();
        }
      }, 250);
    } else {
      document.getElementById('mic-status').textContent = tStr('micTap');
    }
  };

  state.recognition = recognition;
}

function startRecognitionSafe() {
  if (!state.recognition) return;
  state.recognition.lang = state.vendor?.language || 'hi-IN';
  try { state.recognition.start(); } catch (_) {}
}

function updateHandsFreeUI() {
  const btn = document.getElementById('btn-handsfree');
  if (!btn) return;
  btn.classList.toggle('btn-primary', state.handsFree);
  btn.classList.toggle('btn-outline', !state.handsFree);
  btn.querySelector('span').textContent = `Hands-Free: ${state.handsFree ? 'ON' : 'OFF'}`;
}

function toggleHandsFree() {
  state.handsFree = !state.handsFree;
  state.wakeActiveUntil = 0;
  updateHandsFreeUI();
  if (state.handsFree) {
    showToast('Hands-Free ON: Say "Hello" before your command', 'success');
    if (!state.isRecording) startRecognitionSafe();
  } else {
    if (state.isRecording && state.recognition) {
      try { state.recognition.stop(); } catch (_) {}
    }
    showToast('Hands-Free OFF', 'info');
  }
}

function toggleRecording() {
  if (state.apiStatus.wispr) {
    toggleWisprRecording();
    return;
  }
  if (!state.recognition) {
    showToast('Use the text box below if browser voice is unavailable', 'info');
    return;
  }
  if (state.isRecording || state.userWantsListening) {
    state.userWantsListening = false;
    clearTimeout(state.silenceTimer);
    const pendingText = state.latestTranscript;
    state.latestTranscript = '';
    try { state.recognition.stop(); } catch (_) {}
    if (pendingText) handleTranscript(pendingText);
  } else {
    state.userWantsListening = true;
    startRecognitionSafe();
  }
}

async function toggleWisprRecording() {
  if (state.isRecording && state.mediaRecorder) {
    state.mediaRecorder.stop();
    return;
  }
  try {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: { sampleRate: 16000, channelCount: 1 } });
    const chunks = [];
    const recorder = new MediaRecorder(stream);
    recorder.ondataavailable = (e) => { if (e.data.size > 0) chunks.push(e.data); };
    recorder.onstop = async () => {
      state.isRecording = false;
      document.getElementById('mic-button').classList.remove('recording');
      document.getElementById('audio-bars').classList.add('hidden');
      document.getElementById('mic-status').textContent = 'Transcribing via Wispr Flow...';
      stream.getTracks().forEach((t) => t.stop());
      const formData = new FormData();
      formData.append('file', new Blob(chunks, { type: 'audio/webm' }), 'audio.webm');
      try {
        const resp = await fetch('/api/transcribe', { method: 'POST', body: formData });
        const data = await resp.json();
        document.getElementById('mic-status').textContent = 'Tap microphone to speak';
        if (data.text) handleTranscript(data.text);
        else showToast(data.error || 'Wispr transcription empty', 'info');
      } catch (_) {
        document.getElementById('mic-status').textContent = 'Tap microphone to speak';
        showToast('Wispr transcribe failed', 'error');
      }
    };
    state.mediaRecorder = recorder;
    state.isRecording = true;
    document.getElementById('mic-button').classList.add('recording');
    document.getElementById('topbar-mic-btn')?.classList.add('recording');
    document.getElementById('audio-bars').classList.remove('hidden');
    document.getElementById('mic-status').textContent = 'Listening (Wispr Flow)... Tap to stop';
    recorder.start();
  } catch (_) {
    showToast('Microphone permission denied', 'error');
  }
}

// Note: Do NOT use \b after Unicode scripts (Tamil/Hindi/Kannada/Telugu/Bengali/Marathi) because \b fails on non-ASCII characters.
const WAKE_REGEX = /(?:^|\s)(?:(?:hey|hi|ok|okay|hello|hallo|a|हे|ஹே|ಹೇ|హే|হে)\s+)?(?:hello|hallo|halo|हेलो|ஹலோ|ஹலோவ்|அலோ|ಹಲೋ|హలో|হ্যালো|हॅलो|suno|सुनो|கேளு|dhanda|dhandha|danda|धंधा|दंधा|தந்தா|ದಂಧಾ|దంధా|ধান্দা|धंदा)(?=$|[\s,!?.।])/i;

function isConfirmPhrase(lower) {
  if (/\b(confirm|confirmed|conform|conformed|haan|ha|yes|ok|okay|save|theek|thik|done)\b/.test(lower)) return true;
  const nativeConfirm = [
    'कन्फर्म', 'कंफर्म', 'कनफर्म', 'हाँ', 'हां', 'ठीक', 'सेव',
    'கன்ஃபார்ம்', 'கன்பார்ம்', 'உறுதி', 'ஆம்', 'ஆமா', 'ஆமாம்', 'சரி', 'சேமி', 'ஓகே', 'பில் போடு',
    'ಕನ್ಫರ್ಮ್', 'ದೃಢೀಕರಿಸಿ', 'ಹೌದು', 'ಸರಿ', 'ಉಳಿಸಿ',
    'కన్ఫర్మ్', 'నిర్ధారించు', 'అవును', 'సరే', 'సేవ్',
    'কনফার্ম', 'হ্যাঁ', 'ঠিক', 'সেভ', 'নিশ্চিত',
    'खात्री', 'हो', 'सेव्ह',
  ];
  return nativeConfirm.some((w) => lower.includes(w));
}

function isCancelPhrase(lower) {
  if (/\b(cancel|cancelled|reject|rejected|delete|discard|clear|nahi|na|no|ruko|mat|stop|hatao|hatayo|chodo)\b/.test(lower)) return true;
  const nativeCancel = [
    'कैंसल', 'नहीं', 'रद्द', 'रिजेक्ट', 'हटाओ', 'छोड़ो', 'बंद करो',
    'ரத்து', 'வேண்டாம்', 'வேணாம்', 'கேன்சல்', 'நிராகரி', 'நீக்கு', 'நிறுத்து',
    'ರದ್ದು', 'ಬೇಡ', 'ಕ್ಯಾನ್ಸಲ್', 'ತಿರಸ್ಕರಿಸು', 'ತೆಗೆದುಹಾಕು',
    'రద్దు', 'వద్దు', 'తిరస్కరించు',
    'বাতিল', 'না', 'বাদ দাও',
    'नको', 'नाकार', 'काढून टाका',
  ];
  return nativeCancel.some((w) => lower.includes(w));
}

function handleHandsFreeSpeech(rawText) {
  const lower = rawText.toLowerCase().trim();
  const hasWakeWord = WAKE_REGEX.test(lower);
  const inWakeWindow = Date.now() < state.wakeActiveUntil;

  // While a draft bill/expense is open, stay awake without requiring the wake word again
  // so the vendor can add missed items, edit quantities, Confirm, or Reject/Cancel naturally.
  if (state.pendingBill) {
    const wakeMatchPending = rawText.match(WAKE_REGEX);
    const cmdText = wakeMatchPending
      ? rawText.slice(wakeMatchPending.index + wakeMatchPending[0].length).trim() || rawText
      : rawText;
    handleTranscript(cmdText);
    return;
  }
  if (!hasWakeWord && !inWakeWindow) {
    document.getElementById('mic-status').textContent = `🟢 Mic Active — ${tStr('wakeIdle')}`;
    return;
  }
  const wakeMatch = rawText.match(WAKE_REGEX);
  const stripped = wakeMatch ? rawText.slice(wakeMatch.index + wakeMatch[0].length).trim() : rawText.trim();
  if (!stripped) {
    state.wakeActiveUntil = Date.now() + 15000;
    document.getElementById('mic-button').classList.add('recording');
    document.getElementById('topbar-mic-btn')?.classList.add('recording');
    document.getElementById('audio-bars').classList.remove('hidden');
    document.getElementById('mic-status').textContent = 'Awake! Speak your command...';
    speak(tStr('wakeAck'));
    return;
  }
  state.wakeActiveUntil = 0;
  handleTranscript(stripped);
}

async function speak(text) {
  if (!text) return;
  const lang = state.vendor?.language || 'hi-IN';
  state.lastSpokenText = text;
  state.isSpeaking = true;
  // Pause/abort recognition while TTS speaks so the mic never picks up its own speaker output
  if (state.isRecording && state.recognition) {
    try { state.recognition.abort(); } catch (_) {}
  }
  const onDone = () => {
    clearTimeout(state.speakSafetyTimer);
    state.isSpeaking = false;
    if ((state.handsFree || state.userWantsListening) && !state.isRecording) {
      setTimeout(() => startRecognitionSafe(), 300);
    }
  };
  clearTimeout(state.speakSafetyTimer);
  state.speakSafetyTimer = setTimeout(onDone, 10000);

  try {
    if (state.currentAudio) {
      state.currentAudio.pause();
      state.currentAudio = null;
    }
    const ttsUrl = `/api/tts?text=${encodeURIComponent(text.slice(0, 200))}&lang=${encodeURIComponent(lang)}`;
    const resp = await fetch(ttsUrl);
    if (resp.ok) {
      const blob = await resp.blob();
      const audioUrl = URL.createObjectURL(blob);
      const audio = new Audio(audioUrl);
      state.currentAudio = audio;
      audio.onended = () => { URL.revokeObjectURL(audioUrl); onDone(); };
      audio.onerror = () => { URL.revokeObjectURL(audioUrl); onDone(); };
      await audio.play();
      return;
    }
  } catch (_) {}

  if (!window.speechSynthesis) { onDone(); return; }
  window.speechSynthesis.cancel();
  const utt = new SpeechSynthesisUtterance(text);
  utt.lang = lang;
  const voices = window.speechSynthesis.getVoices();
  const baseLang = lang.split('-')[0].toLowerCase();
  const match = voices.find((v) => v.lang.toLowerCase().startsWith(baseLang));
  if (match) utt.voice = match;
  utt.onend = onDone;
  utt.onerror = onDone;
  window.speechSynthesis.speak(utt);
}

// ============ CORE BILLING & PARSE ============
async function handleTranscript(transcript) {
  document.getElementById('transcript-text').textContent = transcript;
  const lower = transcript.toLowerCase().trim();

  if (state.pendingBill) {
    if (/\b(cancel last|remove last|last item)\b/.test(lower)) {
      if (state.pendingBill.items.length > 1) {
        const removed = state.pendingBill.items.pop();
        renderReceipt(state.pendingBill.items, state.pendingBill.mode);
        const msg = tStr('removedItem', removed.name);
        showToast(msg, 'info');
        speak(msg);
      } else {
        cancelPendingBill();
      }
      return;
    }
    const changeMatch = lower.match(/(?:change|update|make)\s+([a-z_\s]+?)\s+(?:to\s+)?(\d+)/);
    if (changeMatch) {
      const targetName = changeMatch[1].trim().replace(/\s+/g, '_');
      const newQty = Number(changeMatch[2]);
      const found = state.pendingBill.items.find(
        (it) => it.name.toLowerCase().includes(targetName) || targetName.includes(it.name.toLowerCase())
      );
      if (found && newQty > 0) {
        found.qty = newQty;
        renderReceipt(state.pendingBill.items, state.pendingBill.mode);
        const msg = tStr('updatedItem', found.name, newQty);
        showToast(msg, 'success');
        speak(msg);
        return;
      }
    }
    if (isConfirmPhrase(lower)) {
      await confirmPendingBill();
      return;
    }
    if (isCancelPhrase(lower)) {
      cancelPendingBill();
      return;
    }
  }

  try {
    const lang = document.getElementById('global-lang-select')?.value || state.vendor?.language || 'hi-IN';
    const parsed = await api('POST', '/api/parse', { transcript, language: lang });
    if (parsed.intent === 'bill' && parsed.items?.length) {
      if (state.currentView !== 'billing') switchView('billing');
      if (state.pendingBill && state.pendingBill.mode === 'bill') {
        // Merge newly spoken missed items into the existing draft bill instead of replacing it
        for (const newItem of parsed.items) {
          const existing = state.pendingBill.items.find(
            (it) => it.name.toLowerCase() === newItem.name.toLowerCase()
          );
          if (existing) existing.qty = Number(existing.qty) + Number(newItem.qty);
          else state.pendingBill.items.push(newItem);
        }
        state.pendingBill.transcript += ` + ${transcript}`;
      } else {
        state.pendingBill = { items: parsed.items, transcript, mode: 'bill' };
      }
      renderReceipt(state.pendingBill.items, 'bill');
      const total = state.pendingBill.items.reduce((sum, i) => sum + Number(i.qty) * Number(i.price), 0);
      speak(tStr('billPreview', Math.round(total)));
    } else if (parsed.intent === 'expense' && parsed.items?.length) {
      if (state.currentView !== 'billing') switchView('billing');
      if (state.pendingBill && state.pendingBill.mode === 'expense') {
        for (const newItem of parsed.items) {
          const existing = state.pendingBill.items.find(
            (it) => it.name.toLowerCase() === newItem.name.toLowerCase()
          );
          if (existing) existing.qty = Number(existing.qty) + Number(newItem.qty);
          else state.pendingBill.items.push(newItem);
        }
        state.pendingBill.transcript += ` + ${transcript}`;
      } else {
        state.pendingBill = { items: parsed.items, transcript, mode: 'expense' };
      }
      renderReceipt(state.pendingBill.items, 'expense');
      const total = state.pendingBill.items.reduce((sum, i) => sum + Number(i.qty) * Number(i.price), 0);
      speak(tStr('billPreview', Math.round(total)));
    } else if (parsed.intent === 'restock' && parsed.items?.length) {
      const rItem = parsed.items[0];
      queueActionConfirm('restock', rItem, `Restock ${rItem.ingredient} (+${rItem.qty})`);
    } else if (parsed.intent === 'navigate' && parsed.view) {
      switchView(parsed.view);
      const viewKeyMap = {
        dashboard: 'navDashboard', billing: 'navBilling', expenses: 'navExpenses',
        inventory: 'navInventory', insights: 'navInsights', reports: 'navReports',
        assistant: 'navAdvisor', settings: 'navSettings',
      };
      const localizedView = tStr(viewKeyMap[parsed.view]) || parsed.view;
      const msg = tStr('openedView', localizedView);
      showToast(msg, 'info');
      speak(msg);
    } else if (parsed.intent === 'add_ingredient' && parsed.items?.length) {
      const ing = parsed.items[0];
      queueActionConfirm('add_ingredient', ing, `Add ingredient: ${ing.name} (${ing.current_stock || 5} ${ing.unit || 'kg'})`);
    } else if (parsed.intent === 'add_recipe' && parsed.items?.length) {
      const rec = parsed.items[0];
      queueActionConfirm('add_recipe', rec, `Save recipe: ${rec.food} uses ${rec.qty_per_unit} ${rec.ingredient}`);
    } else if (parsed.intent === 'remove_recipe' && parsed.items?.length) {
      const rec = parsed.items[0];
      queueActionConfirm('remove_recipe', rec, `Remove ${rec.ingredient} from ${rec.food} recipe`);
    } else if (parsed.intent === 'remove_menu' && parsed.items?.length) {
      const targetName = parsed.items[0].name.toLowerCase();
      queueActionConfirm('remove_menu', { name: targetName }, `Remove menu item: ${targetName}`);
    } else if (parsed.intent === 'setup' && parsed.items?.length) {
      const sItem = parsed.items[0];
      if (sItem.type === 'target') {
        queueActionConfirm('setup_target', sItem, `Set daily target to ₹${sItem.daily_target}`);
      } else if (sItem.type === 'menu') {
        queueActionConfirm('setup_menu', sItem, `Add menu item: ${sItem.name} (₹${sItem.price})`);
      }
    } else if (parsed.intent === 'query') {
      const msg = parsed.response_text || 'Check today summary.';
      showFeedback(msg);
      speak(msg);
    } else {
      const helpMsg = tStr('notUnderstood');
      showFeedback(helpMsg);
      speak(helpMsg);
      showToast('Could not parse command', 'info');
    }
  } catch (_) {
    showToast('Server error while parsing', 'error');
  }
}

function queueActionConfirm(actionType, payload, previewLabel) {
  if (state.currentView !== 'billing') switchView('billing');
  state.pendingBill = {
    mode: 'action',
    actionType,
    payload,
    items: [{ name: previewLabel, qty: 1, price: Number(payload.price || 0) }],
    transcript: previewLabel,
  };
  renderReceipt(state.pendingBill.items, 'action');
  const promptMsg = tStr('confirmAction', previewLabel);
  showFeedback(promptMsg);
  speak(promptMsg);
}

function renderReceipt(items, mode = 'bill') {
  document.getElementById('receipt-empty').classList.add('hidden');
  document.getElementById('receipt-card').classList.remove('hidden');
  document.getElementById('receipt-type-label').textContent =
    mode === 'bill'
      ? 'BILL PREVIEW — CONFIRM TO SAVE'
      : mode === 'expense'
        ? 'EXPENSE PREVIEW — CONFIRM TO SAVE'
        : 'ACTION PREVIEW — CONFIRM TO EXECUTE';

  if (mode === 'action') {
    document.getElementById('receipt-items').innerHTML = items
      .map((item) => `<div class="receipt-row"><strong>${item.name}</strong></div>`)
      .join('');
    document.getElementById('receipt-grand-total').textContent = items[0]?.price ? formatCurrency(items[0].price) : 'Confirm?';
    refreshIcons();
    return;
  }

  const grandTotal = items.reduce((sum, i) => sum + Number(i.qty || 0) * Number(i.price || 0), 0);
  document.getElementById('receipt-items').innerHTML = items
    .map((item, idx) => {
      const lineTotal = Number(item.qty || 0) * Number(item.price || 0);
      const unitStr = item.unit ? ` ${item.unit}` : '';
      return `
        <div class="receipt-row">
          <span>${item.name} × ${item.qty}${unitStr}</span>
          <div style="display:flex;align-items:center;gap:6px;">
            <strong>${formatCurrency(lineTotal)}</strong>
            <button class="icon-btn" type="button" onclick="adjustPendingQty(${idx}, -1)" title="Decrease">-</button>
            <button class="icon-btn" type="button" onclick="adjustPendingQty(${idx}, 1)" title="Increase">+</button>
          </div>
        </div>
      `;
    })
    .join('');
  document.getElementById('receipt-grand-total').textContent = formatCurrency(grandTotal);
  refreshIcons();
}

window.adjustPendingQty = function (idx, delta) {
  if (!state.pendingBill) return;
  const item = state.pendingBill.items[idx];
  if (!item) return;
  item.qty = Number(item.qty) + delta;
  if (item.qty <= 0) state.pendingBill.items.splice(idx, 1);
  if (state.pendingBill.items.length === 0) {
    cancelPendingBill();
    return;
  }
  renderReceipt(state.pendingBill.items, state.pendingBill.mode);
};

function showFeedback(text) {
  document.getElementById('response-text').textContent = text;
  document.getElementById('advisor-feedback-box').classList.remove('hidden');
}

async function confirmPendingBill() {
  if (!state.pendingBill) return;

  if (state.pendingBill.mode === 'action') {
    const { actionType, payload } = state.pendingBill;
    document.getElementById('receipt-card').classList.add('hidden');
    document.getElementById('receipt-empty').classList.remove('hidden');
    state.pendingBill = null;
    try {
      let msg = '';
      if (actionType === 'restock') {
        const res = await api('POST', '/api/restock', { ingredient: payload.ingredient, qty: payload.qty });
        msg = tStr('restockedMsg', res.ingredient, res.current_stock, res.unit);
        await refreshGlobalBadges();
        if (state.currentView === 'inventory') await loadInventory();
      } else if (actionType === 'add_ingredient') {
        const saved = await api('POST', '/api/ingredients', {
          name: payload.name,
          unit: payload.unit || 'kg',
          current_stock: Number(payload.current_stock || 5),
          min_stock: 2.0,
        });
        msg = tStr('addedIngredient', saved.name, saved.current_stock, saved.unit);
        if (state.currentView === 'inventory') await loadInventory();
      } else if (actionType === 'add_recipe') {
        await api('POST', '/api/recipes', {
          food: payload.food,
          ingredient: payload.ingredient,
          qty_per_unit: Number(payload.qty_per_unit),
        });
        msg = tStr('recipeSaved', payload.food, payload.qty_per_unit, payload.ingredient);
        if (state.currentView === 'inventory') await loadInventory();
      } else if (actionType === 'remove_recipe') {
        await api('DELETE', `/api/recipes?food=${encodeURIComponent(payload.food)}&ingredient=${encodeURIComponent(payload.ingredient)}`);
        msg = tStr('recipeRemoved', payload.food, payload.ingredient);
        if (state.currentView === 'inventory') await loadInventory();
      } else if (actionType === 'remove_menu') {
        const menuList = await api('GET', '/api/menu');
        const found = menuList.find((m) => m.name.toLowerCase() === payload.name || m.name.toLowerCase().includes(payload.name));
        if (!found) throw new Error('Menu item not found');
        await api('DELETE', `/api/menu/${found.id}`);
        msg = tStr('menuRemoved', found.name);
        if (state.currentView === 'settings') await loadSettings();
      } else if (actionType === 'setup_target') {
        await api('POST', '/api/setup', { daily_target: payload.daily_target });
        await loadSetup();
        msg = tStr('targetUpdated', payload.daily_target);
      } else if (actionType === 'setup_menu') {
        await api('POST', '/api/menu', { name: payload.name, price: payload.price });
        msg = tStr('menuAdded', payload.name, payload.price);
        if (state.currentView === 'settings') await loadSettings();
      }
      showToast(msg, 'success');
      showFeedback(msg);
      speak(msg);
    } catch (_) {
      const errMsg = tStr('actionFailed');
      showToast(errMsg, 'error');
      showFeedback(errMsg);
      speak(errMsg);
    }
    return;
  }

  if (state.pendingBill.mode === 'expense') {
    const saved = await api('POST', '/api/expense', {
      items: state.pendingBill.items,
      transcript: state.pendingBill.transcript,
    });
    document.getElementById('receipt-card').classList.add('hidden');
    document.getElementById('receipt-empty').classList.remove('hidden');
    state.pendingBill = null;
    let msg = tStr('expenseSaved', Math.round(saved.grand_total));
    if (saved.price_alerts?.length) {
      const a = saved.price_alerts[0];
      msg += ` Price alert: ${a.ingredient} up ${a.change_pct}%!`;
    }
    showToast(msg, 'success');
    showFeedback(msg);
    speak(msg);
    await refreshGlobalBadges();
    return;
  }

  const saved = await api('POST', '/api/bill', {
    items: state.pendingBill.items,
    transcript: state.pendingBill.transcript,
    confirmed: true,
  });
  document.getElementById('receipt-card').classList.add('hidden');
  document.getElementById('receipt-empty').classList.remove('hidden');
  state.pendingBill = null;
  const msg = tStr('billSaved', Math.round(saved.grand_total));
  showToast(msg, 'success');
  showFeedback(msg);
  speak(msg);
  await refreshGlobalBadges();
}

function cancelPendingBill() {
  state.pendingBill = null;
  document.getElementById('receipt-card').classList.add('hidden');
  document.getElementById('receipt-empty').classList.remove('hidden');
  const msg = tStr('billCancelled');
  showToast(msg, 'info');
  showFeedback(msg);
  speak(msg);
}

// ============ DATA LOADERS FOR VIEWS ============
async function checkHealth() {
  try {
    const h = await api('GET', '/api/health');
    state.apiStatus = h;
    const badge = document.getElementById('api-mode-badge');
    badge.textContent = h.gemini ? 'Gemini AI Active' : 'Fallback Mode (Zero Keys)';
    badge.className = `badge ${h.gemini ? 'badge-emerald' : 'badge-neutral'}`;
  } catch (_) {}
}

async function loadStalls() {
  try {
    const data = await api('GET', '/api/stalls');
    const stalls = data.stalls || [];
    const activeId = data.active_id || 'demo';

    const switcher = document.getElementById('stall-switcher');
    if (switcher) {
      switcher.innerHTML = stalls
        .map((s) => `<option value="${s.id}" ${s.id === activeId ? 'selected' : ''}>${s.shop_name}${s.is_demo ? '' : ' (Live)'}</option>`)
        .join('');
    }

    const list = document.getElementById('settings-stalls-list');
    if (list) {
      list.innerHTML = stalls
        .map((s) => {
          const isActive = s.id === activeId;
          const badge = s.is_demo
            ? '<span class="badge badge-amber">DEMO</span>'
            : '<span class="badge badge-emerald">LIVE</span>';
          const switchBtn = isActive
            ? '<span class="badge badge-emerald">Active</span>'
            : `<button class="btn btn-outline btn-sm" type="button" onclick="activateStall('${s.id}')">Switch</button>`;
          const delBtn = s.is_demo
            ? ''
            : `<button class="icon-btn" type="button" onclick="removeStall('${s.id}', '${s.shop_name.replace(/'/g, "\\'")}')" title="Remove Stall"><i data-lucide="trash-2"></i></button>`;
          return `<div class="list-row"><div><strong>${s.shop_name}</strong> ${badge}<div class="muted-xs">${s.city || 'India'}</div></div><div style="display:flex;align-items:center;gap:8px;">${switchBtn}${delBtn}</div></div>`;
        })
        .join('');
      refreshIcons();
    }
  } catch (_) {}
}

window.activateStall = async function (stallId) {
  await api('POST', `/api/stalls/${encodeURIComponent(stallId)}/activate`);
  state.pendingBill = null;
  document.getElementById('receipt-card')?.classList.add('hidden');
  document.getElementById('receipt-empty')?.classList.remove('hidden');
  await loadSetup();
  await loadStalls();
  await refreshGlobalBadges();
  switchView(state.currentView);
  showToast(`Switched to ${state.vendor?.shop_name || stallId}`, 'success');
};

window.removeStall = async function (stallId, shopName) {
  if (!window.confirm(`Permanently remove stall "${shopName}" and its ledger? (Demo stall stays safe)`)) return;
  await api('DELETE', `/api/stalls/${encodeURIComponent(stallId)}`);
  await loadSetup();
  await loadStalls();
  await refreshGlobalBadges();
  switchView(state.currentView);
  showToast(`Removed stall "${shopName}"`, 'info');
};

async function loadSetup() {
  try {
    const v = await api('GET', '/api/setup');
    state.vendor = v;
    document.getElementById('sidebar-shop-name').textContent = v.shop_name;
    document.getElementById('global-lang-select').value = v.language || 'hi-IN';
    const isDemo = Number(v.is_demo) !== 0;
    const demoPill = document.querySelector('.demo-pill');
    if (demoPill) {
      demoPill.textContent = isDemo ? 'DEMO DATA' : 'LIVE STALL';
      demoPill.className = `badge ${isDemo ? 'badge-amber' : 'badge-emerald'} demo-pill`;
    }
    applyLanguageUI();
  } catch (_) {}
}

function applyLanguageUI() {
  document.querySelectorAll('[data-i18n]').forEach((el) => {
    const key = el.dataset.i18n;
    const translated = tStr(key);
    if (translated) el.textContent = translated;
  });
  const placeholderEl = document.getElementById('transcript-text');
  if (placeholderEl && !state.pendingBill) {
    placeholderEl.textContent = tStr('placeholder');
  }
  const cmdInput = document.getElementById('text-command-input');
  if (cmdInput) cmdInput.placeholder = tStr('inputPlaceholder');
  const parseBtn = document.querySelector('#text-command-form button[type="submit"]');
  if (parseBtn) parseBtn.textContent = tStr('parseBtn');
  if (!state.isRecording && !state.handsFree) {
    document.getElementById('mic-status').textContent = tStr('micTap');
  }
  const chips = document.querySelectorAll('#billing-quick-chips .chip-btn');
  if (chips.length >= 3) {
    chips[0].textContent = tStr('chip1Label');
    chips[0].dataset.phrase = tStr('chip1Phrase');
    chips[1].textContent = tStr('chip2Label');
    chips[1].dataset.phrase = tStr('chip2Phrase');
    chips[2].textContent = tStr('chip3Label');
    chips[2].dataset.phrase = tStr('chip3Phrase');
  }
}

async function refreshGlobalBadges() {
  try {
    const inv = await api('GET', '/api/inventory');
    const low = (inv.stock || []).filter((s) => s.needs_restock);
    const banner = document.getElementById('low-stock-banner');
    if (low.length > 0) {
      document.getElementById('low-stock-banner-text').textContent =
        'Low Stock: ' + low.slice(0, 3).map((s) => `${s.ingredient} (${s.current_stock} ${s.unit})`).join(', ');
      banner.classList.remove('hidden');
    } else {
      banner.classList.add('hidden');
    }
  } catch (_) {}
}

async function loadDashboard() {
  try {
    const [summary, weekly, topItems, txs] = await Promise.all([
      api('GET', '/api/summary/today'),
      api('GET', '/api/summary/weekly'),
      api('GET', '/api/summary/top-items'),
      api('GET', '/api/transactions?type=all'),
    ]);
    state.summary = summary;
    document.getElementById('kpi-sales').textContent = formatCurrency(summary.total_sales);
    document.getElementById('kpi-bills-count').textContent = `${summary.bills_count} confirmed bills`;
    document.getElementById('kpi-expenses').textContent = formatCurrency(summary.total_expenses);
    const profitEl = document.getElementById('kpi-profit');
    profitEl.textContent = formatCurrency(summary.profit);
    profitEl.className = `kpi-value ${summary.profit >= 0 ? 'text-emerald' : 'text-red'}`;
    document.getElementById('kpi-target').textContent = formatCurrency(summary.daily_target);
    document.getElementById('kpi-target-bar').style.width = `${Math.min(100, summary.target_pct)}%`;

    const chip = document.getElementById('kpi-verdict-chip');
    chip.textContent = summary.target_met ? 'Target Met' : `${summary.target_pct}% of Target`;
    chip.className = `badge ${summary.target_met ? 'badge-emerald' : 'badge-amber'}`;

    const diff = Math.round(summary.profit - summary.daily_target);
    document.getElementById('dash-verdict-text').textContent =
      summary.profit >= summary.daily_target
        ? `Good day. Estimated profit is ${formatCurrency(summary.profit)} (${formatCurrency(diff)} above your ${formatCurrency(summary.daily_target)} target).`
        : `Estimated profit is ${formatCurrency(summary.profit)}, which is ${formatCurrency(Math.abs(diff))} below your ${formatCurrency(summary.daily_target)} daily target.`;

    const days = weekly.days || [];
    const maxSale = Math.max(1, ...days.map((d) => d.sales));
    document.getElementById('dash-weekly-chart').innerHTML = days
      .map((d) => {
        const h = Math.max(8, Math.round((d.sales / maxSale) * 100));
        return `<div class="vbar-col"><span class="vbar-val">${formatCurrency(d.sales)}</span><div class="vbar-fill" style="height:${h}%"></div><span class="vbar-lbl">${d.label}</span></div>`;
      })
      .join('');

    const maxRev = Math.max(1, ...topItems.map((t) => t.revenue));
    document.getElementById('dash-top-items').innerHTML = topItems.slice(0, 5)
      .map((t) => `<div class="hbar-row"><div class="hbar-head"><span>${t.name} (${t.qty})</span><span>${formatCurrency(t.revenue)}</span></div><div class="hbar-track"><div class="hbar-fill" style="width:${Math.round((t.revenue / maxRev) * 100)}%"></div></div></div>`)
      .join('') || '<p class="muted-sm">No sales yet.</p>';

    document.getElementById('dash-recent-tx').innerHTML = txs.slice(0, 5)
      .map((tx) => {
        const summaryStr = tx.items.map((i) => `${i.qty}× ${i.name}`).join(', ');
        return `<div class="list-row"><div><strong>${summaryStr}</strong><div class="muted-xs">${tx.type.toUpperCase()} • ${(tx.created_at || '').slice(0, 16)}</div></div><strong class="${tx.type === 'expense' ? 'text-red' : 'text-emerald'}">${tx.type === 'expense' ? '-' : '+'}${formatCurrency(tx.grand_total)}</strong></div>`;
      })
      .join('') || '<p class="muted-sm">No transactions yet.</p>';
  } catch (_) {}
}

async function loadExpensesAndHistory() {
  const type = document.getElementById('tx-filter-type').value;
  const date = document.getElementById('tx-filter-date').value;
  const product = document.getElementById('tx-filter-product').value.trim();
  const params = new URLSearchParams({ type });
  if (date) params.set('date', date);
  if (product) params.set('product', product);

  try {
    const [prices, txs] = await Promise.all([
      api('GET', '/api/prices'),
      api('GET', `/api/transactions?${params.toString()}`),
    ]);
    document.getElementById('exp-price-alerts').innerHTML = prices.length
      ? prices.map((p) => `<div class="list-row"><div><strong>${p.ingredient_name}</strong><div class="muted-xs">${formatCurrency(p.old_price)} → ${formatCurrency(p.new_price)} / ${p.unit}</div></div><span class="badge ${p.change_pct > 0 ? 'badge-red' : 'badge-emerald'}">${p.change_pct > 0 ? '▲' : '▼'} ${Math.abs(p.change_pct)}%</span></div>`).join('')
      : '<p class="muted-sm">No ingredient price changes recorded yet.</p>';

    document.getElementById('tx-history-list').innerHTML = txs.length
      ? txs.map((tx) => {
          const itemsStr = tx.items.map((i) => `${i.qty}${i.unit ? ' ' + i.unit : '×'} ${i.name}`).join(', ');
          return `<div class="list-row"><div><strong>${itemsStr}</strong><div class="muted-xs">${tx.type.toUpperCase()} • ${tx.created_at}</div></div><div style="display:flex;align-items:center;gap:10px;"><strong class="${tx.type === 'expense' ? 'text-red' : 'text-emerald'}">${tx.type === 'expense' ? '-' : '+'}${formatCurrency(tx.grand_total)}</strong><button class="icon-btn" type="button" onclick="deleteTx('${tx.type}', ${tx.id})" title="Delete"><i data-lucide="trash-2"></i></button></div></div>`;
        }).join('')
      : '<p class="muted-sm">No matching transactions found.</p>';
    refreshIcons();
  } catch (_) {}
}

window.deleteTx = async function (txType, txId) {
  if (!window.confirm(`Delete this ${txType} entry (#${txId})? This updates your ledger.`)) return;
  try {
    await api('DELETE', `/api/transactions/${txType}/${txId}`);
    showToast('Transaction deleted', 'info');
    await loadExpensesAndHistory();
  } catch (_) {
    showToast('Failed to delete transaction', 'error');
  }
};

async function loadInventory() {
  try {
    const [inv, menu] = await Promise.all([api('GET', '/api/inventory'), api('GET', '/api/menu')]);
    document.getElementById('inv-stock-list').innerHTML = (inv.stock || [])
      .map((s) => `<div class="list-row"><div><strong>${s.ingredient}</strong> <span class="badge ${s.needs_restock ? 'badge-red' : 'badge-emerald'}">${s.needs_restock ? `Restock +${s.recommended_buy} ${s.unit}` : 'OK'}</span><div class="muted-xs">Current: ${s.current_stock} ${s.unit} • Min: ${s.min_stock} • Used today: ${s.used_today} ${s.unit}</div></div><button class="btn btn-sm btn-outline" type="button" onclick="restockItem('${s.ingredient}', ${s.recommended_buy || 5}, '${s.unit}')">+ Restock</button></div>`)
      .join('');

    document.getElementById('inv-recipes-list').innerHTML = (inv.recipes || [])
      .map((r) => `<div class="list-row"><div><strong style="text-transform:capitalize;">${r.food}</strong><div class="muted-xs">${r.ingredients.map((i) => `${i.qty_per_unit} ${i.unit} ${i.ingredient}`).join(', ')}</div></div></div>`)
      .join('');

    const foodSel = document.getElementById('rec-food');
    const ingSel = document.getElementById('rec-ingredient');
    if (foodSel) {
      foodSel.innerHTML = menu.map((m) => `<option value="${m.name}">${m.name} (₹${m.price})</option>`).join('');
    }
    if (ingSel) {
      ingSel.innerHTML = (inv.stock || []).map((s) => `<option value="${s.ingredient}">${s.ingredient} (${s.unit})</option>`).join('');
    }
  } catch (_) {}
}

window.restockItem = async function (ingredient, suggestedQty, unit) {
  const qtyStr = window.prompt(`Restock ${ingredient} (${unit}): enter quantity added`, String(suggestedQty || 5));
  if (!qtyStr || Number(qtyStr) <= 0) return;
  try {
    const res = await api('POST', '/api/restock', { ingredient, qty: Number(qtyStr) });
    showToast(`Restocked ${ingredient}: now ${res.current_stock} ${res.unit}`, 'success');
    await refreshGlobalBadges();
    await loadInventory();
  } catch (_) {
    showToast('Restock failed', 'error');
  }
};

async function loadInsightsAndProcurement() {
  try {
    const [proc, fest] = await Promise.all([
      api('GET', `/api/procurement?language=${encodeURIComponent(state.vendor?.language || 'hi-IN')}`),
      api('GET', '/api/festivals'),
    ]);
    state.procurementSummary = proc.summary;
    document.getElementById('procurement-summary').textContent = proc.summary;
    const w = proc.weather || {};
    document.getElementById('procurement-meta').innerHTML = `
      <span class="badge badge-neutral">Tomorrow: ${proc.tomorrow}</span>
      <span class="badge badge-neutral">${proc.days_sampled} matching day(s) sampled</span>
      <span class="badge badge-neutral">${w.temp ?? 30}°C • ${w.condition || 'Offline default'}</span>
    `;
    document.getElementById('procurement-recs-list').innerHTML = (proc.recommendations || []).length
      ? proc.recommendations.map((r) => `<div class="list-row"><div><strong>Buy ${r.recommended_buy} ${r.unit} ${r.ingredient}</strong><div class="muted-xs">${r.reason}</div></div></div>`).join('')
      : '<p class="muted-sm">All stock levels are sufficient for tomorrow.</p>';

    document.getElementById('insights-festivals-list').innerHTML = fest.length
      ? fest.map((f) => `<div class="list-row"><strong>${f.name}</strong><span class="badge badge-amber">${f.date}</span></div>`).join('')
      : '<p class="muted-sm">No major festivals in the next 30 days.</p>';

    await loadParticularDay(document.getElementById('day-picker').value || state.selectedDate);
  } catch (_) {}
}

async function loadParticularDay(dateStr) {
  try {
    const d = await api('GET', `/api/summary/date?date=${encodeURIComponent(dateStr)}`);
    document.getElementById('particular-day-metrics').innerHTML = `
      <div class="mini-kpi"><span class="kpi-label">Sales</span><strong>${formatCurrency(d.total_sales)}</strong></div>
      <div class="mini-kpi"><span class="kpi-label">Expenses</span><strong class="text-red">${formatCurrency(d.total_expenses)}</strong></div>
      <div class="mini-kpi"><span class="kpi-label">Profit</span><strong class="${d.profit >= 0 ? 'text-emerald' : 'text-red'}">${formatCurrency(d.profit)}</strong></div>
    `;
    document.getElementById('particular-day-advice').textContent = d.advice || '';
  } catch (_) {}
}

async function loadReports() {
  const endEl = document.getElementById('rep-end');
  const startEl = document.getElementById('rep-start');
  if (!endEl.value) endEl.value = new Date().toISOString().slice(0, 10);
  if (!startEl.value) {
    const d = new Date();
    d.setDate(d.getDate() - 6);
    startEl.value = d.toISOString().slice(0, 10);
  }
  try {
    const r = await api('GET', `/api/reports?start=${startEl.value}&end=${endEl.value}`);
    document.getElementById('report-kpis').innerHTML = `
      <div class="card kpi-card"><span class="kpi-label">Period Sales</span><strong class="kpi-value">${formatCurrency(r.total_sales)}</strong></div>
      <div class="card kpi-card"><span class="kpi-label">Period Expenses</span><strong class="kpi-value text-red">${formatCurrency(r.total_expenses)}</strong></div>
      <div class="card kpi-card"><span class="kpi-label">Est. Profit</span><strong class="kpi-value ${r.profit >= 0 ? 'text-emerald' : 'text-red'}">${formatCurrency(r.profit)}</strong></div>
      <div class="card kpi-card"><span class="kpi-label">Target Met Days</span><strong class="kpi-value">${r.target_met_days} / ${r.days_count}</strong></div>
    `;
    document.getElementById('report-table-wrap').innerHTML = `
      <table class="data-table">
        <thead><tr><th>Date</th><th>Sales</th><th>Expenses</th><th>Est. Profit</th></tr></thead>
        <tbody>${r.days.map((d) => `<tr><td>${d.date}</td><td>${formatCurrency(d.sales)}</td><td>${formatCurrency(d.expenses)}</td><td class="${d.profit >= 0 ? 'text-emerald' : 'text-red'}">${formatCurrency(d.profit)}</td></tr>`).join('')}</tbody>
      </table>
    `;
  } catch (_) {}
}

async function askAssistant(question) {
  if (!question.trim()) return;
  const thread = document.getElementById('assistant-thread');
  thread.innerHTML += `<div class="chat-msg user"><p>${question}</p></div>`;
  thread.scrollTop = thread.scrollHeight;
  try {
    const lang = document.getElementById('global-lang-select')?.value || state.vendor?.language || 'en-IN';
    const res = await api('POST', '/api/assistant', { question, language: lang });
    thread.innerHTML += `<div class="chat-msg assistant"><span class="badge badge-emerald">${res.source}</span><p style="margin-top:4px;">${res.answer}</p></div>`;
    thread.scrollTop = thread.scrollHeight;
    speak(res.answer);
  } catch (_) {
    thread.innerHTML += `<div class="chat-msg assistant"><span class="badge badge-red">Error</span><p>Could not reach assistant endpoint.</p></div>`;
  }
}

async function loadSettings() {
  if (state.vendor) {
    document.getElementById('setup-shop-name').value = state.vendor.shop_name || '';
    document.getElementById('setup-city').value = state.vendor.city || '';
    document.getElementById('setup-target').value = state.vendor.daily_target || 2000;
    document.getElementById('setup-language').value = state.vendor.language || 'hi-IN';
  }
  const menu = await api('GET', '/api/menu');
  await loadStalls();
  document.getElementById('settings-menu-list').innerHTML = menu
    .map((m) => `<div class="list-row"><span><strong>${m.name}</strong></span><div style="display:flex;align-items:center;gap:8px;"><strong>${formatCurrency(m.price)}</strong><button class="icon-btn" type="button" onclick="deleteMenu(${m.id})" title="Delete"><i data-lucide="trash-2"></i></button></div></div>`)
    .join('');

  const s = state.apiStatus;
  document.getElementById('api-keys-status').innerHTML = `
    <div class="list-row"><span>Gemini AI</span><span class="badge ${s.gemini ? 'badge-emerald' : 'badge-neutral'}">${s.gemini ? 'Configured' : 'Key not set (Fallback active)'}</span></div>
    <div class="list-row"><span>OpenWeatherMap</span><span class="badge ${s.weather ? 'badge-emerald' : 'badge-neutral'}">${s.weather ? 'Configured' : 'Key not set (Offline defaults)'}</span></div>
    <div class="list-row"><span>Wispr Flow STT</span><span class="badge ${s.wispr ? 'badge-emerald' : 'badge-neutral'}">${s.wispr ? 'Configured' : 'Using Web Speech API'}</span></div>
    <div class="list-row"><span>Sarvam AI TTS</span><span class="badge ${s.sarvam ? 'badge-emerald' : 'badge-neutral'}">${s.sarvam ? 'Configured' : 'Using Native TTS Endpoint'}</span></div>
  `;
  refreshIcons();
}

window.deleteMenu = async function (id) {
  if (!window.confirm('Remove this menu item?')) return;
  await api('DELETE', `/api/menu/${id}`);
  showToast('Menu item removed', 'info');
  await loadSettings();
};

// ============ ONBOARDING WIZARD ============
function openOnboarding() {
  state.onboardingStep = 1;
  renderOnboardingStep();
  document.getElementById('onboarding-modal').classList.remove('hidden');
}

function renderOnboardingStep() {
  const step = state.onboardingStep;
  document.getElementById('onb-step-label').textContent = `Step ${step} of 4`;
  const body = document.getElementById('onb-body');
  if (step === 1) {
    body.innerHTML = `<div class="form-stack"><label><span>Business Name</span><input id="onb-shop" type="text" value="${state.vendor?.shop_name || 'My Tea Stall'}"></label><label><span>City</span><input id="onb-city" type="text" value="${state.vendor?.city || 'Chennai'}"></label><label><span>Preferred Language</span><select id="onb-lang"><option value="hi-IN">Hindi / Hinglish (हिन्दी)</option><option value="ta-IN">Tamil (தமிழ்)</option><option value="kn-IN">Kannada (ಕನ್ನಡ)</option><option value="te-IN">Telugu (తెలుగు)</option><option value="bn-IN">Bengali (বাংলা)</option><option value="mr-IN">Marathi (मराठी)</option><option value="en-IN">English (India)</option></select></label><label style="flex-direction:row;align-items:center;gap:8px;font-weight:500;"><input id="onb-fresh" type="checkbox" checked> <span>Start with clean ₹0 ledger (clear sample demo sales)</span></label></div>`;
    document.getElementById('onb-lang').value = state.vendor?.language || 'hi-IN';
  } else if (step === 2) {
    body.innerHTML = `<p class="muted-sm">Your shop comes pre-loaded with Chai (₹15), Coffee (₹20), Samosa (₹15), Bajji (₹10), Vada (₹12), and Lemon Soda (₹15) plus tracked ingredients (Milk, Sugar, Tea Leaves, Oil, Maida, Potatoes, Besan, Lemons, Coffee Powder).</p><p class="muted-sm" style="margin-top:8px;"><strong>You can add custom menu items, new ingredients, and recipes anytime</strong> in <em>Settings</em> / <em>Inventory</em>, or directly by voice (e.g., <em>"add ingredient ginger 3 kg"</em>, <em>"add recipe chai ginger 0.01"</em>, <em>"add menu poha 25"</em>).</p>`;
  } else if (step === 3) {
    body.innerHTML = `<div class="form-stack"><label><span>Minimum Daily Earning Target (₹)</span><input id="onb-target" type="number" value="${state.vendor?.daily_target || 2000}"></label></div>`;
  } else {
    body.innerHTML = `<p class="muted-sm">All set! You can now record voice bills, verify totals before saving, track recipe stock, and ask for tomorrow's buying plan.</p>`;
  }
  document.getElementById('btn-onb-prev').disabled = step === 1;
  document.getElementById('btn-onb-next').textContent = step === 4 ? 'Finish & Open App' : 'Next';
}

// ============ INITIALIZATION ============
document.addEventListener('DOMContentLoaded', async () => {
  refreshIcons();
  window.addEventListener('online', () => document.getElementById('offline-banner').classList.add('hidden'));
  window.addEventListener('offline', () => document.getElementById('offline-banner').classList.remove('hidden'));

  // Landing & Onboarding CTAs
  document.getElementById('btn-hero-try').addEventListener('click', () => enterWorkspace('billing', false));
  document.getElementById('btn-hero-demo').addEventListener('click', async () => { await activateStall('demo'); enterWorkspace('dashboard', true); });
  document.getElementById('btn-landing-demo').addEventListener('click', async () => { await activateStall('demo'); enterWorkspace('dashboard', true); });
  document.getElementById('btn-footer-app').addEventListener('click', () => enterWorkspace('dashboard', false));
  document.getElementById('btn-landing-setup').addEventListener('click', () => { enterWorkspace('dashboard', false); openOnboarding(); });
  document.getElementById('btn-add-stall-sidebar')?.addEventListener('click', openOnboarding);
  document.getElementById('btn-add-stall-settings')?.addEventListener('click', openOnboarding);
  document.getElementById('stall-switcher')?.addEventListener('change', (e) => activateStall(e.target.value));
  document.getElementById('btn-open-onboarding').addEventListener('click', openOnboarding);
  document.getElementById('btn-skip-onboarding').addEventListener('click', () => document.getElementById('onboarding-modal').classList.add('hidden'));
  document.getElementById('btn-onb-prev').addEventListener('click', () => { if (state.onboardingStep > 1) { state.onboardingStep -= 1; renderOnboardingStep(); } });
  document.getElementById('btn-onb-next').addEventListener('click', async () => {
    if (state.onboardingStep === 1) {
      await api('POST', '/api/stalls', {
        shop_name: document.getElementById('onb-shop').value.trim() || 'My Tea Stall',
        city: document.getElementById('onb-city').value.trim() || 'Chennai',
        language: document.getElementById('onb-lang').value,
        fresh: Boolean(document.getElementById('onb-fresh')?.checked),
      });
      await loadSetup();
      await loadStalls();
      await refreshGlobalBadges();
      switchView(state.currentView);
    } else if (state.onboardingStep === 3) {
      await api('POST', '/api/setup', { daily_target: Number(document.getElementById('onb-target').value) });
      await loadSetup();
    }
    if (state.onboardingStep < 4) {
      state.onboardingStep += 1;
      renderOnboardingStep();
    } else {
      document.getElementById('onboarding-modal').classList.add('hidden');
      loadDashboard();
    }
  });

  // Navigation
  document.querySelectorAll('.nav-link, .mnav-btn, [data-nav]').forEach((el) => {
    el.addEventListener('click', () => {
      const view = el.dataset.view || el.dataset.nav;
      if (view) switchView(view);
      if (el.dataset.phrase) handleTranscript(el.dataset.phrase);
    });
  });
  document.getElementById('btn-back-landing').addEventListener('click', backToLanding);
  document.getElementById('btn-run-guided-demo').addEventListener('click', async () => {
    await activateStall('demo');
    switchView('dashboard');
    document.getElementById('guided-demo-card').classList.remove('hidden');
  });
  document.getElementById('btn-close-guide').addEventListener('click', () => document.getElementById('guided-demo-card').classList.add('hidden'));
  document.getElementById('btn-banner-inventory').addEventListener('click', () => switchView('inventory'));

  // Global Language Selector
  document.getElementById('global-lang-select').addEventListener('change', async (e) => {
    await api('POST', '/api/setup', { language: e.target.value });
    await loadSetup();
    switchView(state.currentView);
    showToast(`Language updated to ${e.target.value}`, 'success');
  });

  // Billing controls + Global Topbar Mic
  document.getElementById('mic-button').addEventListener('click', toggleRecording);
  document.getElementById('topbar-mic-btn').addEventListener('click', toggleRecording);
  document.getElementById('btn-handsfree').addEventListener('click', toggleHandsFree);
  document.getElementById('btn-confirm-bill').addEventListener('click', confirmPendingBill);
  document.getElementById('btn-cancel-bill').addEventListener('click', cancelPendingBill);
  document.getElementById('btn-speak-again').addEventListener('click', () => speak(state.lastSpokenText));
  document.querySelectorAll('#billing-quick-chips .chip-btn').forEach((chip) => {
    chip.addEventListener('click', () => handleTranscript(chip.dataset.phrase));
  });
  document.getElementById('text-command-form').addEventListener('submit', (e) => {
    e.preventDefault();
    const inp = document.getElementById('text-command-input');
    if (inp.value.trim()) { handleTranscript(inp.value.trim()); inp.value = ''; }
  });

  // Expenses & History
  document.getElementById('manual-expense-form').addEventListener('submit', (e) => {
    e.preventDefault();
    const item = {
      name: document.getElementById('exp-name').value.trim().toLowerCase(),
      unit: document.getElementById('exp-unit').value,
      qty: Number(document.getElementById('exp-qty').value),
      price: Number(document.getElementById('exp-price').value),
    };
    state.pendingBill = { items: [item], transcript: `Manual expense: ${item.qty} ${item.unit} ${item.name}`, mode: 'expense' };
    switchView('billing');
    renderReceipt([item], 'expense');
  });
  ['tx-filter-type', 'tx-filter-date', 'tx-filter-product'].forEach((id) => {
    document.getElementById(id).addEventListener('change', loadExpensesAndHistory);
  });

  // Insights & Reports
  const dayPicker = document.getElementById('day-picker');
  dayPicker.value = state.selectedDate;
  dayPicker.addEventListener('change', (e) => loadParticularDay(e.target.value));
  document.getElementById('btn-speak-procurement').addEventListener('click', () => speak(state.procurementSummary));
  document.getElementById('btn-run-report').addEventListener('click', loadReports);
  document.getElementById('btn-print-report').addEventListener('click', () => window.print());
  document.getElementById('btn-export-csv').addEventListener('click', () => {
    const s = document.getElementById('rep-start').value;
    const e = document.getElementById('rep-end').value;
    window.open(`/api/reports/export.csv?start=${s}&end=${e}`, '_blank');
  });

  // Assistant
  document.querySelectorAll('.ask-chip').forEach((c) => c.addEventListener('click', () => askAssistant(c.dataset.q)));
  document.getElementById('assistant-form').addEventListener('submit', (e) => {
    e.preventDefault();
    const inp = document.getElementById('assistant-input');
    if (inp.value.trim()) { askAssistant(inp.value.trim()); inp.value = ''; }
  });

  // Inventory: Add Recipe & Add Ingredient
  document.getElementById('add-recipe-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    await api('POST', '/api/recipes', {
      food: document.getElementById('rec-food').value,
      ingredient: document.getElementById('rec-ingredient').value,
      qty_per_unit: Number(document.getElementById('rec-qty').value),
    });
    document.getElementById('rec-qty').value = '';
    await loadInventory();
    showToast('Recipe saved', 'success');
  });
  document.getElementById('add-ingredient-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    await api('POST', '/api/ingredients', {
      name: document.getElementById('ing-name').value.trim(),
      unit: document.getElementById('ing-unit').value,
      current_stock: Number(document.getElementById('ing-stock').value),
      min_stock: 2.0,
    });
    document.getElementById('ing-name').value = '';
    document.getElementById('ing-stock').value = '';
    await loadInventory();
    showToast('Ingredient added', 'success');
  });

  // Settings & Demo Reset
  document.getElementById('setup-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    await api('POST', '/api/setup', {
      shop_name: document.getElementById('setup-shop-name').value.trim(),
      city: document.getElementById('setup-city').value.trim(),
      daily_target: Number(document.getElementById('setup-target').value),
      language: document.getElementById('setup-language').value,
    });
    await loadSetup();
    showToast('Business profile saved', 'success');
  });
  document.getElementById('add-menu-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    await api('POST', '/api/menu', {
      name: document.getElementById('menu-name').value.trim(),
      price: Number(document.getElementById('menu-price').value),
    });
    document.getElementById('menu-name').value = '';
    document.getElementById('menu-price').value = '';
    await loadSettings();
    showToast('Menu item added', 'success');
  });
  document.getElementById('btn-reset-demo').addEventListener('click', async () => {
    if (!window.confirm('Reset all data back to the clean 14-day demo dataset?')) return;
    await api('POST', '/api/demo/reset');
    await loadSetup();
    await refreshGlobalBadges();
    await loadDashboard();
    showToast('Demo data reset successfully', 'success');
  });

  await checkHealth();
  await loadSetup();
  await loadStalls();
  await refreshGlobalBadges();
  initSpeechRecognition();
});
