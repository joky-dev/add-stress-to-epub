from pathlib import Path
from spacy import load
from spacy.language import Language
from spacy.tokens import Token


def load_spacy_full(large_model: bool = False) -> Language:
    if large_model:
        return load("ru_core_news_lg", exclude=["lemmatizer", "ner"])
    else:
        return load("ru_core_news_sm", exclude=["lemmatizer", "ner"])


def load_spacy_full_with_lemmatizer() -> Language:

    return load("ru_core_news_sm", exclude=["ner"])


def load_spacy_min() -> Language:
    return load(
        "ru_core_news_sm",
        exclude=[
            "tok2vec",
            "morphologizer",
            "parser",
            "senter",
            "attribute_ruler",
            "lemmatizer",
            "ner",
        ],
    )


def is_unimportant(token: Token) -> bool:
    return (
        token.pos_ == "PUNCT"
        or token.pos_ == "SYM"
        or token.pos_ == "X"
        or token.pos_ == "SPACE"
        or token.text == "-"
    )
