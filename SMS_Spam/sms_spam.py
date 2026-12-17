import pandas as pd
import string
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('spam.csv', encoding='latin-1')

df = df.drop(columns=['Unnamed: 2', 'Unnamed: 3', 'Unnamed: 4'])

df.columns = ['label', 'text']

print("Інформація про датасет:")
df.info()

print("\nПерші п'ять повідомлень:")
print(df.head())

print("\nРозподіл повідомлень за категоріями:")
print(df['label'].value_counts())

nltk.download('stopwords')

stop_words = set(stopwords.words('english'))

ps = PorterStemmer()

def clean_text(text):
    text = text.lower()
    text = "".join([char for char in text if char not in string.punctuation])
    return text

def remove_stopwords(text):
    return " ".join([word for word in text.split() if word not in stop_words])

def stem_text(text):
    return " ".join([ps.stem(word) for word in text.split()])

df['text'] = df['text'].apply(clean_text)

print("\nПриклади повідомлень після очищення:")
print(df['text'].head())

df['text'] = df['text'].apply(remove_stopwords)

print("\nПриклади повідомлень після видалення стоп-слів:")
print(df['text'].head())

df['text'] = df['text'].apply(stem_text)

print("\nПриклади повідомлень після стемінгу:")
print(df['text'].head())

y = df['label'].map({'ham': 0, 'spam': 1})

X_train_text, X_test_text, y_train, y_test = train_test_split(
    df['text'],
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nРозмір навчальної вибірки:", len(X_train_text))
print("Розмір тестової вибірки:", len(X_test_text))

tfidf = TfidfVectorizer()

X_train = tfidf.fit_transform(X_train_text)
X_test = tfidf.transform(X_test_text)

print("\nРозмір навчальної матриці TF-IDF:", X_train.shape)
print("Розмір тестової матриці TF-IDF:", X_test.shape)

model = MultinomialNB()

model.fit(X_train, y_train)

print("\nМодель Naive Bayes успішно навчена.")

y_pred = model.predict(X_test)

print("\nПерші 10 передбачень моделі:")
print(y_pred[:10])

print("\nПерші 10 правильних міток:")
print(y_test.iloc[:10].values)


accuracy = accuracy_score(y_test, y_pred)
print("\nAccuracy:", accuracy)

print("\nЗвіт класифікації:")
print(classification_report(y_test, y_pred))


cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(6, 4))
sns.heatmap(
    cm,
    annot=True,
    fmt='d',
    cmap='Blues',
    xticklabels=['Ham', 'Spam'],
    yticklabels=['Ham', 'Spam']
)

plt.xlabel('Передбачений клас')
plt.ylabel('Справжній клас')
plt.title('Confusion Matrix')
plt.show()
