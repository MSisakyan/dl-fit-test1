import torch
from transformers import AutoModelForSequenceClassification
from transformers import BertTokenizer
import pandas as pd
import matplotlib.pyplot as plt

tokenizer = BertTokenizer.from_pretrained('blanchefort/rubert-base-cased-sentiment')
model = AutoModelForSequenceClassification.from_pretrained('blanchefort/rubert-base-cased-sentiment', return_dict=True)

def analyze_sentiment(text):
    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        padding=True
    )

    with torch.no_grad():
        outputs = model(**inputs)

    probs = torch.nn.functional.softmax(outputs.logits, dim=1)
    predicted = torch.argmax(probs, dim=1).item()
    return predicted


df = pd.read_csv('cafe_reviews.csv')
df['predicted_sentiment'] = df['text'].apply(analyze_sentiment)
df.to_csv('cafe_reviews.csv', index=False)

counts = df['predicted_sentiment'].value_counts().sort_index()

plt.bar(counts.index, counts.values)

plt.xlabel("Тональность")
plt.ylabel("Количество отзывов")
plt.title("Распределение тональности отзывов (Predicted)")

plt.xticks([0, 1, 2], ["Neutral", "Positive", "Negative"])

plt.show()