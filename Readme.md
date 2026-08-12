# 💻 Code Generator

A simple **AI-powered Code Generator** built with **Streamlit** and the **Groq API**.
The application takes a problem statement from the user and generates a solution in the selected programming language.

## 🚀 Features

* 📝 Enter any programming problem statement
* 🐍 Generate code in **Python**
* 🔵 Generate code in **C**
* ⚡ Generate code in **C++**
* 🤖 Powered by **Groq LLM**
* 🎨 Simple and interactive Streamlit interface

## 🛠️ Technologies Used

* **Python**
* **Streamlit**
* **Groq API**
* **Llama 3.1 8B Instant**

## 📂 Project Structure

```text
Code-Generator/
│
├── app.py
├── requirements.txt
├── README.md
└── .streamlit/
    └── secrets.toml
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/code-generator.git
cd code-generator
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**macOS/Linux**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 🔑 API Configuration

Create:

```text
.streamlit/secrets.toml
```

Add your Groq API key:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

> Never upload your API key or `secrets.toml` to GitHub.

## ▶️ Run the Application

Start the Streamlit application with:

```bash
streamlit run app.py
```

The application will open in your browser.

## 🧑‍💻 How It Works

1. Enter a **problem statement**.
2. Select the desired **programming language**.
3. Click **Generate**.
4. The Groq LLM processes the problem statement.
5. The generated solution is displayed in the Streamlit interface.

## 📌 Example

### Input

```text
Given an array of integers, find the largest element in the array.
```

### Language

```text
Python
```

### Output

The AI generates an appropriate Python solution for the given problem.

## 🔮 Future Improvements

* Add more programming languages such as Java and JavaScript
* Add code explanation
* Add time and space complexity analysis
* Add syntax highlighting
* Add code download functionality
* Add code debugging and error fixing
* Add multiple solution approaches
* Add chat-based interaction for follow-up questions
* Add chat history 
* Add Authentication

## 👨‍💻 Author

Aditya Sharma
