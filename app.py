import os, csv
import numpy as np
import requests
import streamlit as st

URL = "https://api-3cf4b59f.bharatgen.com/v1/embeddings"
MODEL = "param2-embedding"
THRESHOLD = 0.60  # tune using evaluate.py

ADVICE = {
 "digital_arrest": ("Fake police or “digital arrest”", "Hang up. There is no such thing as a digital arrest. Do not pay or stay on video.", "फ़ोन काट दें। “डिजिटल अरेस्ट” जैसी कोई चीज़ नहीं होती। पैसे न भेजें।"),
 "kyc": ("Fake KYC or account block", "Do not click the link. Contact your bank using the number on your card.", "लिंक पर क्लिक न करें। अपने कार्ड पर लिखे नंबर से बैंक से बात करें।"),
 "electricity": ("Fake electricity disconnection", "Do not call the number in the message. Check your bill in the official app or office.", "संदेश वाले नंबर पर कॉल न करें। बिजली दफ़्तर या आधिकारिक ऐप में बिल जाँचें।"),
 "job": ("Fake job or task offer", "Do not pay any fee or deposit to get work.", "काम पाने के लिए कोई फ़ीस या जमा राशि न दें।"),
 "lottery": ("Fake lottery or prize", "You cannot win a draw you did not enter. Do not pay any “tax” or “fee”.", "जिस लॉटरी में भाग नहीं लिया, वह नहीं लग सकती। कोई शुल्क न दें।"),
 "parcel": ("Fake parcel or courier", "Do not click or pay. Check with the courier on its official website.", "क्लिक या भुगतान न करें। कूरियर की आधिकारिक वेबसाइट पर जाँचें।"),
 "otp": ("OTP or PIN theft", "Never share an OTP or PIN. You do not need a PIN to receive money.", "OTP या PIN किसी को न बताएँ। पैसे पाने के लिए PIN नहीं लगता।"),
 "genuine": ("Looks like a routine message", "This resembles a normal message, but still verify it before acting.", "यह सामान्य संदेश जैसा है, फिर भी कुछ करने से पहले जाँच लें।"),
}

def get_key():
    try:
        return st.secrets["PARAM_KEY"]
    except Exception:
        return os.environ["PARAM_KEY"]

def embed(texts, key):
    r = requests.post(URL, headers={"Authorization": f"Bearer {key}"},
                      json={"model": MODEL, "input": texts}, timeout=60)
    r.raise_for_status()
    v = np.array([d["embedding"] for d in sorted(r.json()["data"], key=lambda d: d.get("index", 0))])
    return v / np.linalg.norm(v, axis=1, keepdims=True)

def load(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))

@st.cache_resource
def index():
    rows = load("data.csv")
    return rows, embed([r["text"] for r in rows], get_key())

def main():
    st.set_page_config(page_title="Ruko! Scam check", page_icon="✋")
    st.title("✋ Ruko! Check before you pay")
    msg = st.text_area("Paste the message, or describe the call, in your language", height=140, max_chars=1500)
    if st.button("Check this message", type="primary") and msg.strip():
        try:
            rows, vecs = index()
            scores = vecs @ embed([msg.strip()], get_key())[0]
        except Exception:
            st.error("The check did not run. Try again in a minute. If you are unsure, do not pay.")
            return
        i = int(scores.argmax())
        if scores[i] < THRESHOLD:
            st.warning("No known match. This does not mean it is safe. Verify before you act.")
        else:
            name, en, hi = ADVICE[rows[i]["label"]]
            show = st.info if rows[i]["label"] == "genuine" else st.error
            show(f"**{name}**\n\n{en}\n\n{hi}")
            st.caption(f"Closest example (similarity {scores[i]:.2f}):")
            st.code(rows[i]["text"], language=None, wrap_lines=True)
            st.link_button("Warn your family on WhatsApp",
                           "https://wa.me/?text=" + requests.utils.quote(f"{name}: {en}\n{hi}"))
    st.markdown("Lost money? Call **1930** now, or report at cybercrime.gov.in")

if __name__ == "__main__":
    main()
