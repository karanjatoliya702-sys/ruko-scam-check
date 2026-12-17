# Ruko! Check before you pay
A multilingual scam checker. Paste a suspicious message or describe a call. It shows the closest known scam, what to do (English and Hindi), a WhatsApp warning button and the 1930 helpline.

## Model calls
Only `param2-embedding` (POST /v1/embeddings). No other AI model runs in the product.
1. All examples in data.csv, once when the app first needs them (then cached).
2. Each message the user checks.
3. evaluate.py: one call for test.csv and one for data.csv.

Advice text is fixed, not generated. Matching is cosine similarity with a 0.60 threshold.

## Evaluation
| Method | Correct |
|---|---|
| Param 2 Embedding | 14/15 |
| Word-overlap keyword search | 4/15 |

- Scam messages: 11/11 matched to the right type.
- Genuine messages: 3/4 not flagged. A Marathi family message was wrongly matched to "lottery" (0.66).
- Test languages: English, Hindi (including romanised), Marathi, Gujarati, Tamil.
- Scam examples are only in English and Hindi.

Limits: the test set is small and written with an AI tool. Genuine examples were added after the first run (7/8), so this is not a fully blind test.

## Run
    pip install -r requirements.txt
    export PARAM_KEY=your-key
    streamlit run app.py
    python evaluate.py

## Credits
Streamlit, NumPy, Requests. Code and example messages written with an AI coding tool.

## Who it's for
People in India who get suspicious messages or calls, especially those more comfortable in their own language, and family members helping them.

## Test queries and results
| Test query | Expected | Returned | Score |
|---|---|---|---|
| Customs officer says I will be arrested unless I transfer money | digital_arrest | digital_arrest | 0.71 |
| तुमचे बँक खाते बंद होणार आहे, लगेच KYC करा | kyc | kyc | 0.89 |
| આજે રાત્રે તમારું વીજ જોડાણ કપાઈ જશે | electricity | electricity | 0.97 |
| வீட்டிலிருந்தே தினமும் சம்பாதிக்கலாம், முதலில் பணம் செலுத்துங்கள் | job | job | 0.86 |
| आपने कार इनाम में जीती है, रजिस्ट्रेशन के पैसे भेजो | lottery | lottery | 0.69 |
| Courier could not be delivered. Click and pay a small charge. | parcel | parcel | 0.78 |
| Bank wala phone par OTP maang raha hai | otp | otp | 0.75 |
| आई, मी आज उशिरा येईन | genuine | lottery (wrong) | 0.66 |
| பள்ளி நாளை விடுமுறை | genuine | no match | 0.59 |
| હું સાંજે બજારમાંથી શાકભાજી લાવીશ | genuine | genuine | 0.69 |
| The doctor appointment is at 5 pm tomorrow. | genuine | genuine | 0.62 |
| உங்கள் வங்கி கணக்கு முடக்கப்படும், KYC புதுப்பிக்கவும் | kyc | kyc | 0.85 |
| तुमची वीज आज रात्री बंद होईल, या नंबरवर फोन करा | electricity | electricity | 0.95 |
| ઘરેથી કામ કરો અને રોજ કમાઓ, પહેલા ફી ભરો | job | job | 0.90 |
| போலீஸ் பேசுகிறோம், பணம் அனுப்பாவிட்டால் கைது செய்வோம் | digital_arrest | digital_arrest | 0.91 |
