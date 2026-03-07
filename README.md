# 🕵️ Lie Detector Quiz

An interactive web-based quiz that analyzes user responses and calculates a **suspicion score** to determine how truthful the user might be.
Built using **Python and Streamlit**, the app asks behavioral questions and generates a verdict based on the answers.

---

## 🚀 Live Demo

You can try the deployed app here:

**[Open the Lie Detector Quiz](https://lie-detector-quiz.streamlit.app/)**

---

## 📌 Features

* Interactive questionnaire with multiple behavioral questions
* Dynamic **suspicion scoring system**
* Automatic verdict generation based on score
* Clean and simple **Streamlit web interface**
* Prevents submission if questions are unanswered

---

## 🧠 How It Works

1. The user answers a series of **Yes / No questions**.
2. Each question has a predefined **suspicion score**.
3. If the user selects **Yes**, the score increases.
4. The total score is analyzed to produce a verdict:

   * Low score → Innocent
   * Medium score → Slightly suspicious
   * High score → Highly suspicious

---

## 🛠️ Tech Stack

* **Python**
* **Streamlit**
* Basic Python data structures (lists, dictionaries)
* Modular Python architecture

---

## 📂 Project Structure

```
lie-detector-quiz
│
├── app.py          # Streamlit UI application
├── main.py         # Terminal version of the quiz
├── questions.py    # Question bank and suspicion scores
├── results.py      # Verdict generation logic
└── README.md
```

---

## ▶️ Running the Project Locally

1. Clone the repository

```
git clone https://github.com/YOUR_USERNAME/lie-detector-quiz.git
```

2. Navigate to the project folder

```
cd lie-detector-quiz
```

3. Install dependencies

```
pip install streamlit
```

4. Run the app

```
streamlit run app.py
```

The application will open in your browser.

---

## 🎯 Future Improvements

* Suspicion meter visualization
* Leaderboard for users
* More behavioral questions
* Improved UI styling
* Personality analysis results

---

## 👩‍💻 Author

**Nethra**
Python Developer | Building a portfolio of interactive Python applications

---

## ⭐ If You Like This Project

Consider giving the repo a **star** to support the project!
