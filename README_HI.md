
# AgriSmart AI – सेटअप

## जरूरी बात
यह वेबसाइट का एकीकृत शुरुआती संस्करण है: फ्रंटएंड, Flask बैकएंड, SQLAlchemy डेटाबेस मॉडल, किसान लॉगिन, एडमिन दृश्य, REST API और तीन भाषाओं का भाषा-स्विचर शामिल है।

**MobileNetV2 PlantVillage मॉडल इंटीग्रेशन शामिल है।** पहली crop scan पर इंटरनेट उपलब्ध होने पर लगभग 28 MB के trained model weights Hugging Face से अपने-आप डाउनलोड होंगे। डाउनलोड पूरा होने के बाद मॉडल स्थानीय `app/models/crop_disease_model.keras` फ़ाइल से लोड होगा। यह PlantVillage के 38 classes और 14 crops तक सीमित है। मॉडल की upstream validation accuracy को वास्तविक खेतों की accuracy न मानें; स्थानीय खेत की तस्वीरों पर अलग से परीक्षण जरूरी है।

## Windows पर चलाएँ
1. Python 3.11 इंस्टॉल करें: https://www.python.org/downloads/
2. ZIP extract करें और इस फोल्डर में Command Prompt खोलें।
3. Python 3.11 या 3.12 इस्तेमाल करें। पहली scan के समय इंटरनेट चालू रखें ताकि pretrained model डाउनलोड हो सके।
4. चलाएँ:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   copy .env.example .env
   python -c "from app import create_app; from app import db; a=create_app(); a.app_context().push(); print('Database ready')"
   python wsgi.py
   ```
5. ब्राउज़र में `http://127.0.0.1:5000` खोलें।

## Admin बनाना
पहले सामान्य किसान अकाउंट रजिस्टर करें। फिर उसी Python environment में चलाएँ:
```
python make_admin.py your-email@example.com
```
यह उस अकाउंट को admin बना देगा। इसे केवल अपने कंप्यूटर/सर्वर पर चलाएँ।

## मॉडल की supported फसलें
Apple, Blueberry, Cherry, Corn, Grape, Orange, Peach, Bell Pepper, Potato, Raspberry, Soybean, Squash, Strawberry और Tomato। बीमारी/healthy की सटीक class list `app/models/class_names.json` और आसान पढ़ने योग्य विवरण `MODEL_INFO.md` में है। Unsupported crop या दूसरे crop जैसी तस्वीर पर मॉडल uncertain परिणाम देगा।

Model source: https://github.com/codebyash-21/MobileNetV2-trained-on-PlantVillage (MIT repository license; model weights hosted by the repository author on Hugging Face).

## API
- `GET /api/health`
- `GET /api/me` (login जरूरी)
- `GET /api/scans` (login जरूरी)
- `GET /api/admin/farmers` (admin जरूरी)

## Free deployment
`render.yaml` Render Blueprint का उदाहरण है। Render के free tier, database की अवधि/सीमाएँ और sleep/usage शर्तें बदल सकती हैं; deploy करने से पहले वर्तमान शर्तें जाँचें। Hosting account, Git repository और deployment की अनुमति उपयोगकर्ता को स्वयं देनी होगी।
