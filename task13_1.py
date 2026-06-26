import string

from nltk.corpus import stopwords
from pymystem3 import Mystem
import nltk

nltk.download("stopwords")
filename = 'text.txt'


def normalize_text(filename: str):
    # чтение файла из задачи
    with open(filename, 'r', encoding='utf-8') as f:
        text = f.read()

    # ваш код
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

    # сохранение файла с решением
    result = clean_text
    with open('result.txt', 'w', encoding='utf-8') as f:
        f.write(result)

print(normalize_text(filename))