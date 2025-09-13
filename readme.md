
````markdown
# Storyboard Generator Web App

This is a **Flask-based web application** that generates a storyboard from a narrative using **OpenAI GPT-4o-mini** for refining text and **DALL·E 3** for image generation. It also uses **spaCy** for natural language processing.

The app allows you to input a story or pitch, optionally refine it, and generate 6–8 storyboard panels in a selected visual style.

---

## Features

- Refine a narrative and split it into storyboard panels.
- Generate images for each panel using DALL·E 3.
- Select visual styles such as:
  - Photorealistic
  - Cartoon
  - Comic
  - Sketch
- Beginner-friendly debugging statements to trace the flow of the application.

---

## Demo

**Home page:** `http://127.0.0.1:5000/`  
You can input your narrative, character description, and select style, then click **Generate** to see the storyboard panels.

---

## Prerequisites

- Python 3.10+ installed
- pip package manager
- OpenAI API key

---

## Installation

1. **Clone the repository**

```
git clone <your-repo-url>
cd <your-repo-folder>
````

2. **Create a virtual environment (recommended)**

```
python -m venv venv
```

3. **Activate the virtual environment**

* On Windows:

```
venv\Scripts\activate
```


4. **Install dependencies**

```
pip install -r requirements.txt
```

5. **Create a `.env` file** in the project root and add your OpenAI API key:

```
OPENAI_API_KEY=your_openai_api_key_here
```

---

## Usage

1. Run the Flask app:

```
python app.py
```

2. Open your browser and go to:

```
http://127.0.0.1:5000/
```

3. Enter your narrative, character description, select a visual style, and click **Generate**.

4. The app will display the refined narrative and generated images for each storyboard panel.

---

## Debugging

The app includes detailed print statements for beginners to understand the flow:

* `[INFO]` - Main steps like loading environment, initializing clients, and generating panels.
* `[DEBUG]` - Detailed information like request payloads, refined narrative, and prompts sent to DALL·E.
* `[WARN]` - Missing or skipped data.
* `[ERROR]` - Failures in narrative refinement or image generation.

These messages are printed to the console while running the app.

---

## Project Structure

```
.
├── app.py               # Main Flask app
├── templates/
│   └── index.html       # Home page template
├── requirements.txt     # Python dependencies
└── .env                 # Environment variables (not committed)
```

---

## Dependencies

* Flask
* python-dotenv
* spacy
* openai (or openai-python)
* en\_core\_web\_sm (spaCy model)

Install spaCy model:

```
python -m spacy download en_core_web_sm
```




