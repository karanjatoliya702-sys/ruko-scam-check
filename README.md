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
