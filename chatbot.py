import ssl

try:
    _create_unverified_https_context = ssl._create_unverified_context
except AttributeError:
    pass
else:
    ssl._create_default_https_context = _create_unverified_https_context

faqs = [
    {
        "question": "How can I track my order?",
        "answer": "To track your order, log in to your account and go to the 'My Orders' section."
    },
    {
        "question": "What payment methods are available?",
        "answer": "You can pay by card, cash on delivery, or bank transfer."
    },
    {
        "question": "How can I return a product?",
        "answer": "You can return the product within 14 days in its original packaging."
    },
    {
        "question": "How long does delivery take?",
        "answer": "Delivery usually takes 2-5 business days."
    },
    {
        "question": "Can I cancel my order?",
        "answer": "Yes, you can cancel your order before it has been shipped."
    }
]


import nltk
import string
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# download important NLTK informations at once
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')

def preprocess(text):
    text = text.lower()
    tokens = word_tokenize(text)
    tokens = [t for t in tokens if t not in string.punctuation]
    stop_words = set(stopwords.words('english'))
    tokens = [t for t in tokens if t not in stop_words]
    return " ".join(tokens)