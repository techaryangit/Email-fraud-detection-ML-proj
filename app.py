# import streamlit as st
# import pickle
# from nltk.corpus import stopwords
# import nltk
# from nltk.stem.porter import PorterStemmer


# # -----------------------------
# # NLTK
# # -----------------------------

# nltk.download('punkt')
# nltk.download('punkt_tab')
# nltk.download('stopwords')

# ps = PorterStemmer()


# # -----------------------------
# # Text preprocessing
# # -----------------------------

# def transform_text(text):

#     text = text.lower()

#     text = nltk.word_tokenize(text)

#     y = []

#     for i in text:
#         if i.isalnum():
#             y.append(i)

#     text = y[:]
#     y.clear()

#     for i in text:
#         if i not in stopwords.words('english'):
#             y.append(i)

#     text = y[:]
#     y.clear()

#     for i in text:
#         y.append(ps.stem(i))

#     return " ".join(y)


# # -----------------------------
# # Load model and vectorizer
# # -----------------------------

# tfidf = pickle.load(open('vectorizer.pkl', 'rb'))
# model = pickle.load(open('model.pkl', 'rb'))


# # =====================================================
# # CSS
# # =====================================================

# st.markdown("""
# <style>

# @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

# /* Main page */

# .stApp {
#     background-color: #0b0f19;
# }

# /* Center content */

# .block-container {
#     max-width: 750px;
#     padding-top: 70px;
# }


# /* Title */

# .title {
#     font-family: 'Inter', sans-serif;
#     font-size: 42px;
#     font-weight: 700;
#     color: white;
#     text-align: left;
#     margin-bottom: 5px;
# }


# /* Subtitle */

# .subtitle {
#     color: #64748b;
#     font-size: 16px;
#     margin-bottom: 35px;
# }


# /* Text area */

# .stTextArea textarea {
#     background-color: #1e293b !important;
#     color: #e2e8f0 !important;
#     border: 1px solid #334155 !important;
#     border-radius: 12px !important;
#     font-size: 15px !important;
# }


# /* Text area label */

# .stTextArea label {
#     color: #cbd5e1 !important;
#     font-weight: 600 !important;
# }


# /* Predict button */

# .stButton > button {
#     width: 100%;
#     height: 52px;
#     background-color: #4f46e5;
#     color: white;
#     border: none;
#     border-radius: 12px;
#     font-size: 16px;
#     font-weight: 600;
#     margin-top: 10px;
# }


# .stButton > button:hover {
#     background-color: #6366f1;
# }


# /* Success message */

# .success-box {
#     background-color: rgba(16, 185, 129, 0.10);
#     border: 1px solid rgba(16, 185, 129, 0.35);
#     border-radius: 12px;
#     padding: 20px;
#     margin-top: 25px;
# }


# .success-title {
#     color: #34d399;
#     font-size: 21px;
#     font-weight: 700;
# }


# .success-text {
#     color: #a7f3d0;
#     font-size: 14px;
#     margin-top: 6px;
# }


# /* Spam message */

# .spam-box {
#     background-color: rgba(244, 63, 94, 0.10);
#     border: 1px solid rgba(244, 63, 94, 0.35);
#     border-radius: 12px;
#     padding: 20px;
#     margin-top: 25px;
# }


# .spam-title {
#     color: #fb7185;
#     font-size: 21px;
#     font-weight: 700;
# }


# .spam-text {
#     color: #fecdd3;
#     font-size: 14px;
#     margin-top: 6px;
# }


# /* Footer */

# .footer {
#     text-align: center;
#     color: #475569;
#     font-size: 12px;
#     margin-top: 30px;
# }

# </style>
# """, unsafe_allow_html=True)


# # =====================================================
# # UI
# # =====================================================

# st.markdown(
#     '<div class="title">📧 Spam Classifier</div>',
#     unsafe_allow_html=True
# )

# st.markdown(
#     '<div class="subtitle">AI-powered message filtering using Machine Learning</div>',
#     unsafe_allow_html=True
# )


# # Message input

# input_sms = st.text_area(
#     "Message Content",
#     height=180,
#     placeholder="Paste the email or SMS text here to analyze..."
# )


# # Prediction button

# if st.button("🔍 Analyze Message"):

#     if input_sms.strip() == "":

#         st.warning("Please enter a message.")

#     else:

#         # 1. Preprocess
#         transformed_sms = transform_text(input_sms)

#         # 2. TF-IDF
#         vector_input = tfidf.transform([transformed_sms])

#         # 3. Prediction
#         result = model.predict(vector_input)[0]

#         # 4. Display result

#         if result == 1:

#             st.markdown(
#                 '<div class="spam-box">'
#                 '<div class="spam-title">🚨 Spam Detected</div>'
#                 '<div class="spam-text">'
#                 'This message has been classified as spam by the machine learning model.'
#                 '</div>'
#                 '</div>',
#                 unsafe_allow_html=True
#             )

#         else:

#             st.markdown(
#                 '<div class="success-box">'
#                 '<div class="success-title">✅ Not Spam</div>'
#                 '<div class="success-text">'
#                 'This message has been classified as a legitimate message.'
#                 '</div>'
#                 '</div>',
#                 unsafe_allow_html=True
#             )


# # Footer

# st.markdown(
#     '<div class="footer">Spam Detection System • Machine Learning Project</div>',
#     unsafe_allow_html=True
# )

# --------------------------------------------------------------------------------------------------------

from flask import Flask, render_template, request
import pickle

import nltk
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer


# -----------------------------------
# Flask
# -----------------------------------

app = Flask(__name__)


# -----------------------------------
# NLTK
# -----------------------------------

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')

ps = PorterStemmer()


# -----------------------------------
# Text preprocessing
# -----------------------------------

def transform_text(text):

    text = text.lower()

    text = nltk.word_tokenize(text)

    y = []

    for i in text:

        if i.isalnum():

            y.append(i)


    text = y[:]

    y.clear()


    for i in text:

        if i not in stopwords.words('english'):

            y.append(i)


    text = y[:]

    y.clear()


    for i in text:

        y.append(ps.stem(i))


    return " ".join(y)


# -----------------------------------
# Load trained model
# -----------------------------------

tfidf = pickle.load(
    open('vectorizer.pkl', 'rb')
)

model = pickle.load(
    open('model.pkl', 'rb')
)


# -----------------------------------
# Home page
# -----------------------------------

@app.route('/')
def home():

    return render_template(
        'index.html'
    )


# -----------------------------------
# Prediction
# -----------------------------------

@app.route('/predict', methods=['POST'])
def predict():

    message = request.form['message']


    # Preprocess
    transformed_message = transform_text(message)


    # TF-IDF
    vector_input = tfidf.transform(
        [transformed_message]
    )


    # Prediction
    result = model.predict(
        vector_input
    )[0]


    if result == 1:

        prediction = "spam"

    else:

        prediction = "not_spam"


    return render_template(
        'index.html',
        result=prediction
    )


# -----------------------------------
# Run application
# -----------------------------------

if __name__ == '__main__':

    app.run(
        debug=True
    )