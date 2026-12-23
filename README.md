# Email Fraud Detection Using Machine Learning

## About the Project

Email Fraud Detection is a machine learning project designed to identify fraudulent and potentially harmful emails. With the increasing use of email for communication, phishing attempts and email-based scams have become common security threats.

The main goal of this project is to analyze the content of an email and predict whether it is **Legitimate (Safe)** or **Fraudulent (Fraud/Phishing)** using machine learning techniques.

The system processes email text, extracts useful features, and uses a trained machine learning model to make predictions.

## Features

- **Email Classification:** Identifies whether an email is legitimate or fraudulent.
- **Text Preprocessing:** Cleans email content and prepares it for machine learning.
- **Feature Extraction:** Uses TF-IDF to convert text into numerical features.
- **Machine Learning Models:** Trains and evaluates different classification algorithms.
- **Prediction:** Predicts the category of a new email based on its content.
- **Simple User Interface:** Provides an easy way to enter email text and view the prediction.

## Technologies Used

The project is developed using Python and its machine learning ecosystem.

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data handling and manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning and model evaluation |
| TF-IDF | Text feature extraction |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Streamlit | Web-based user interface |
| Pickle  | Saving and loading trained models |

## Machine Learning Algorithms

The project explores different machine learning algorithms for email classification:

1. **Logistic Regression** – Used for binary classification of emails.
2. **Naive Bayes** – Applies probability-based classification and is commonly used for text classification.
3. **Random Forest** – Combines multiple decision trees to make predictions.
4. **Support Vector Machine (SVM)** – Finds an optimal decision boundary to distinguish between email categories.

The models can be compared using evaluation metrics to identify the best-performing classifier.

## How It Works

The project follows a simple machine learning workflow:

1. **Dataset Collection:** Collect a dataset containing legitimate and fraudulent email samples.
2. **Data Preprocessing:** Clean the email text by removing unnecessary characters, symbols, and other unwanted content.
3. **Feature Extraction:** Apply TF-IDF (Term Frequency–Inverse Document Frequency) to convert text into numerical representations.
4. **Train-Test Split:** Divide the dataset into training and testing sets.
5. **Model Training:** Train different machine learning algorithms using the prepared data.
6. **Model Evaluation:** Evaluate model performance using accuracy, precision, recall, F1-score, and confusion matrix.
7. **Prediction:** Use the trained model to classify new email content.

## Project Structure

```text
Email-Fraud-Detection/
│
├── dataset/
│   └── email_dataset.csv
│
├── model/
│   └── trained_model.pkl
│
├── app.py
├── email_fraud_detection.ipynb
├── requirements.txt
└── README.md
```

*Note: The structure above is a suggested layout. Adjust it according to your actual repository files.*

## Installation and Setup

Follow these steps to run the project on your local machine.

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

**2. Navigate to the project directory**

```bash
cd Email-Fraud-Detection
```

**3. Install the required libraries**

```bash
pip install -r requirements.txt
```

**4. Run the application**

```bash
streamlit run app.py
```

**5. Open the application**

Open the local URL displayed in your terminal (usually `http://localhost:8501`) in your browser.

## Model Evaluation

The performance of the machine learning models is evaluated using the following metrics:

- **Accuracy:** Measures the overall percentage of correct predictions.
- **Precision:** Measures how many emails predicted as fraudulent are actually fraudulent.
- **Recall:** Measures how many actual fraudulent emails are correctly identified.
- **F1-Score:** Provides a balance between precision and recall.
- **Confusion Matrix:** Shows the correct and incorrect predictions made by the model.

### Results

| Evaluation Metric | Result |
|---|---|
| Best Performing Model | [Add model name] |
| Accuracy | [Add actual accuracy] |
| Precision | [Add actual precision] |
| Recall | [Add actual recall] |
| F1-Score | [Add actual F1-score] |

*Actual results should be added after evaluating the trained models on the test dataset.*

## Future Improvements

Some improvements that can be considered in the future include:

- Improving detection accuracy with larger and more diverse datasets.
- Identifying different types of phishing and email scams.
- Exploring advanced NLP and deep learning techniques.
- Improving the user interface and overall user experience.
- Making the system more robust against previously unseen fraudulent emails.

## Conclusion

This project demonstrates how machine learning can be used to address real-world email security problems. By combining text preprocessing, TF-IDF feature extraction, and classification algorithms, the system aims to distinguish legitimate emails from fraudulent ones.

It also provides practical experience with machine learning workflows, natural language processing, model evaluation, and application development.

---

**Project:** Email Fraud Detection Using Machine Learning

**Domain:** Machine Learning | Natural Language Processing | Cybersecurity

**Developed by:** Aryan Dev

**GitHub:** https://github.com/techaryangit/Email-fraud-detection-ML-proj/edit/main
