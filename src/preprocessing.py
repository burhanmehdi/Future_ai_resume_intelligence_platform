
import re,nltk
from nltk.corpus import stopwords
nltk.download("stopwords")
stop=set(stopwords.words("english"))

def clean_text(t):
    t=t.lower()
    t=re.sub(r'[^a-zA-Z\s]','',t)
    words=[w for w in t.split() if w not in stop]
    return " ".join(words)
