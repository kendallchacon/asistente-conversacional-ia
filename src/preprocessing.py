import re
from typing import List

import nltk
from nltk.corpus import stopwords
from nltk.stem.snowball import SnowballStemmer
from nltk.tokenize import word_tokenize


_SPANISH_STOPWORDS = None
_STEMMER = SnowballStemmer("spanish")
_FALLBACK_STOPWORDS = {
    "a",
    "al",
    "de",
    "del",
    "el",
    "ella",
    "ellos",
    "en",
    "es",
    "la",
    "las",
    "lo",
    "los",
    "para",
    "por",
    "que",
    "se",
    "su",
    "sus",
    "un",
    "una",
    "y",
}


def _download_nltk_resource(resource: str, package: str) -> None:
    try:
        nltk.data.find(resource)
    except LookupError:
        nltk.download(package, quiet=True)


def _get_stopwords() -> set[str]:
    global _SPANISH_STOPWORDS
    if _SPANISH_STOPWORDS is None:
        try:
            _download_nltk_resource("corpora/stopwords", "stopwords")
            _SPANISH_STOPWORDS = set(stopwords.words("spanish"))
        except LookupError:
            _SPANISH_STOPWORDS = _FALLBACK_STOPWORDS
    return _SPANISH_STOPWORDS


def clean_text(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"http\S+|www\.\S+", " ", text)
    text = re.sub(r"[^a-záéíóúüñ0-9¿?¡!\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def tokenize_text(text: str) -> List[str]:
    _download_nltk_resource("tokenizers/punkt", "punkt")
    _download_nltk_resource("tokenizers/punkt_tab", "punkt_tab")
    try:
        return word_tokenize(text, language="spanish")
    except LookupError:
        return re.findall(r"[a-záéíóúüñ0-9]+", text)


def normalize_text(text: str) -> str:
    # Esta normalización estructural cumple el requisito académico de limpiar,
    # tokenizar y reducir ruido antes de enviar la entrada al modelo generativo.
    cleaned_text = clean_text(text)
    tokens = tokenize_text(cleaned_text)
    stop_words = _get_stopwords()

    filtered_tokens = [
        _STEMMER.stem(token)
        for token in tokens
        if token.isalnum() and token not in stop_words
    ]

    return " ".join(filtered_tokens)
