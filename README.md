# 🌍 Multilingual Language Detection System

## 📌 Project Overview

This project focuses on identifying the language of a given text using three different Natural Language Processing (NLP) approaches, ranging from traditional Machine Learning techniques to modern Transformer-based models.

The system supports multiple languages including English, Hindi, Spanish, German, French, Chinese, Korean, Vietnamese, Arabic, Thai, Japanese, and many others.

The objective of this project is to compare the performance of classical NLP techniques against state-of-the-art pretrained Transformer models for multilingual language identification.

---

## 🚀 Features

- Detect language from user input text.
- Supports multiple languages.
- Comparison of traditional Machine Learning and Transformer approaches.
- Interactive Streamlit web application.
- Confidence score for predictions.
- Real-time language detection.

---

# 📊 Approach 1: Bag of Words (BoW) + Multinomial Naive Bayes

## Methodology

The first approach uses the Bag of Words (BoW) technique to convert text into numerical vectors.

### Steps

1. Text preprocessing
2. Vocabulary creation using CountVectorizer
3. Conversion of text into frequency vectors
4. Training a Multinomial Naive Bayes classifier
5. Language prediction

### Example

Input Text:

Hello my friend

Bag of Words Representation:

| hello | my  | friend |
| ----- | --- | ------ |
| 1     | 1   | 1      |

### Advantages

- Simple and easy to implement
- Fast training
- Low computational cost
- Works well on smaller datasets

### Limitations

- Ignores semantic meaning
- Cannot handle unseen words effectively
- Performance drops for languages with different writing systems

---

# 📊 Approach 2: TF-IDF Character N-Grams + Linear SVM

## Methodology

The second approach improves language detection by using TF-IDF weighted character n-grams combined with a Linear Support Vector Machine (Linear SVM).

Character n-grams allow the model to learn language-specific character patterns rather than complete words.

### Example

Text:

hello

Character 3-grams:

hel
ell
llo

These patterns help the model identify language characteristics even when the exact word was not seen during training.

### Pipeline

Text
↓
TF-IDF Vectorizer
↓
Character N-Grams (3-5)
↓
Linear SVM
↓
Language Prediction

### Advantages

- Handles unseen words effectively
- Learns language-specific patterns
- Memory efficient
- High accuracy on multilingual datasets

### Results

This approach achieved approximately 98% accuracy on the evaluation dataset.

### Limitations

- Does not understand contextual meaning
- May struggle with very similar languages
- Limited understanding of semantics

---

# 🤖 Approach 3: Pretrained Transformer Model (XLM-RoBERTa)

## Methodology

The final approach uses a pretrained multilingual Transformer model based on XLM-RoBERTa.

Unlike traditional Machine Learning models, Transformer models learn contextual relationships between words and characters using self-attention mechanisms.

The model has been pretrained on massive multilingual corpora covering hundreds of languages.

### Architecture

Input Text
↓
Tokenizer
↓
XLM-RoBERTa Encoder
↓
Classification Layer
↓
Language Prediction

### Why Transformers?

Traditional models rely on manually engineered features such as:

- Bag of Words
- TF-IDF
- Character N-Grams

Transformers automatically learn rich contextual representations from text and can generalize much better across different languages.

### Advantages

- State-of-the-art performance
- Strong multilingual understanding
- Handles Chinese, Korean, Vietnamese, Thai, Arabic, Hindi, and many other languages effectively
- Learns contextual information
- No manual feature engineering required

### Limitations

- Larger model size
- Higher memory consumption
- Slower inference compared to traditional ML models

---

# 🛠️ Technologies Used

- Python
- Streamlit
- Scikit-Learn
- CountVectorizer
- TF-IDF Vectorizer
- Multinomial Naive Bayes
- Linear SVM
- Transformers
- Hugging Face
- XLM-RoBERTa
- PyTorch

---

# 📂 Project Structure

Language-Detection-System/

├── app.py

├── requirements.txt

├── README.md

└── screenshots/

---

# ▶️ Installation

Clone the repository:

```bash
git clone <repository-url>
cd Language-Detection-System
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app.py
```

---

# 🎯 Sample Predictions

| Input Text         | Predicted Language |
| ------------------ | ------------------ |
| Hello my friend    | English            |
| Hola amigo         | Spanish            |
| Bonjour mon ami    | French             |
| Hallo mein Freund  | German             |
| नमस्ते आप कैसे हैं | Hindi              |
| 你好朋友           | Chinese            |
| 안녕하세요         | Korean             |
| Xin chào bạn       | Vietnamese         |
| مرحبا صديقي        | Arabic             |

---

# 📈 Conclusion

This project demonstrates the evolution of language detection techniques from classical Machine Learning approaches to modern Transformer-based NLP systems.

The comparison highlights how:

- Bag of Words + Naive Bayes provides a simple baseline.
- TF-IDF + Linear SVM delivers strong performance with high accuracy.
- XLM-RoBERTa achieves superior multilingual understanding and robustness across diverse languages.

The project serves as a practical exploration of Natural Language Processing, Machine Learning, and Transformer-based Language Models.
