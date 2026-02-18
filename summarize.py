import re
from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize
import nltk

# 🔴 THIS MUST COME BEFORE sent_tokenize is used
nltk.data.path.insert(
    0,
    "/Users/daniyalinayat/Downloads/smartresearch-main 2/backend/.venv/nltk_data"
)


def textrankish_summary(text: str, max_sentences: int = 5) -> str:
    sents = sent_tokenize(text)
    if len(sents) <= max_sentences:
        return text

    words = re.findall(r"[A-Za-z]{2,}", text.lower())
    sw = set(stopwords.words("english"))

    freq = {}
    for w in words:
        if w not in sw:
            freq[w] = freq.get(w, 0) + 1

    scored = [
        (
            sum(freq.get(w.lower(), 0) for w in re.findall(r"[A-Za-z]{2,}", s))
            / (len(s.split()) + 1),
            s,
        )
        for s in sents
    ]

    top = sorted(scored, key=lambda t: t[0], reverse=True)[:max_sentences]
    ordered = [s for _, s in sorted(top, key=lambda x: sents.index(x[1]))]
    return " ".join(ordered)
