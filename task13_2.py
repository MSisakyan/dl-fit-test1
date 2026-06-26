import string

import pandas as pd
import yake
from pymystem3 import Mystem
from nltk.corpus import stopwords
from pandas import DataFrame


def normalize_text(text):
    stop_words = set(stopwords.words('russian'))
    translator = str.maketrans('', '', string.punctuation + '«»—–…0123456789')
    text_in_process = text.translate(translator)
    text_in_process = text_in_process.split()
    clean_text = []
    for el in text_in_process:
        if el not in stop_words:
            clean_text.append(el)

    clean_text = " ".join(clean_text)
    clean_text = ''.join(Mystem().lemmatize(clean_text))
    result = clean_text
    return result

def find_keywords(filename):
    df = pd.read_csv(filename)
    raw_texts = df['text']
    ready_texts = []
    i = 0
    for text in raw_texts:
        ready_texts.append(normalize_text(text))
        print(i)
        i += 1

    df['normalized_text'] = ready_texts

    keywords = df['normalized_text'].tolist()
    kw_extractor = yake.KeywordExtractor()

    for i in range(len(keywords)):
        keywords[i] = kw_extractor.extract_keywords(keywords[i])

    df['key_words'] = keywords
    return df


find_keywords("cafe_reviews.csv")