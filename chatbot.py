import ssl

try:
    _create_unverified_https_context = ssl._create_unverified_context
except AttributeError:
    pass
else:
    ssl._create_default_https_context = _create_unverified_https_context

faqs = [
    {
        "question": "What is a UAV?",
        "answer": "A UAV (Unmanned Aerial Vehicle) is an aircraft that operates without a human pilot on board, controlled remotely or autonomously via onboard systems."
    },
    {
        "question": "Do I need a license to fly a drone?",
        "answer": "In most countries, recreational drone use under a certain weight does not require a license, but commercial operations typically require registration and certification with the local aviation authority."
    },
    {
        "question": "What is the maximum flight altitude for a UAV?",
        "answer": "Most consumer drones are legally restricted to a maximum altitude of 120 meters (400 feet) above ground level, depending on local regulations."
    },
    {
        "question": "How long can a drone stay in the air?",
        "answer": "Flight time varies by model, typically ranging from 20 to 40 minutes on a single battery charge for consumer drones."
    },
    {
        "question": "Can UAVs fly in bad weather?",
        "answer": "Most UAVs are not designed for strong winds, rain, or snow. Flying in adverse weather can damage the drone and compromise flight stability."
    },
    {
        "question": "What is the range of a typical drone?",
        "answer": "Consumer drones typically have a control range of 2 to 10 kilometers, while professional and military UAVs can operate over much greater distances."
    },
    {
        "question": "Are drones used for commercial purposes?",
        "answer": "Yes, UAVs are widely used in agriculture, filmmaking, delivery services, surveying, infrastructure inspection, and search and rescue operations."
    },
    {
        "question": "What sensors do UAVs typically carry?",
        "answer": "Depending on their purpose, UAVs may carry cameras, GPS modules, LiDAR, thermal imaging sensors, and gimbals for stabilization."
    },
    {
        "question": "Can a drone fly itself?",
        "answer": "Yes, many modern UAVs support autonomous flight modes using GPS waypoints and onboard flight controllers, requiring minimal manual input."
    },
    {
        "question": "What happens if a drone loses connection?",
        "answer": "Most UAVs are equipped with a 'return-to-home' failsafe feature that automatically brings the drone back to its takeoff location if signal is lost."
    }
]

import nltk
import string
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# Download required NLTK data (only needs to run once)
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


from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Preprocess all FAQ questions in advance
faq_questions = [faq["question"] for faq in faqs]
processed_faqs = [preprocess(q) for q in faq_questions]

# Fit the TF-IDF vectorizer on the FAQ questions
vectorizer = TfidfVectorizer()
faq_vectors = vectorizer.fit_transform(processed_faqs)

def get_best_answer(user_question):
    processed_input = preprocess(user_question)
    input_vector = vectorizer.transform([processed_input])

    similarities = cosine_similarity(input_vector, faq_vectors)
    best_match_index = similarities.argmax()
    best_score = similarities[0][best_match_index]

    threshold = 0.3  # below this similarity score, no confident match is considered found
    if best_score < threshold:
        return "I'm sorry, I was unable to understand your question. Could you please rephrase it?"

    return faqs[best_match_index]["answer"]


# def chat():
#     print("Welcome to the FAQ Chatbot! Type 'exit' to quit.\n")
#     while True:
#         user_input = input("You: ")
#         if user_input.lower() in ["exit", "quit"]:
#             print("Chatbot: Goodbye!")
#             break
#         answer = get_best_answer(user_input)
#         print("Chatbot:", answer)

# if __name__ == "__main__":
#     chat()


from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    user_message = request.json.get('message', '')
    answer = get_best_answer(user_message)
    return jsonify({'answer': answer})

if __name__ == '__main__':
    app.run(debug=True)