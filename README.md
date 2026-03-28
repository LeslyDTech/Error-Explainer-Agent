
<img width="6912" height="3456" alt="Error agent png" src="https://github.com/user-attachments/assets/ccbe782f-e62f-4da8-9e90-aac71c1f2257" />


# 🐛 Error Explainer Agent
 
A desktop app that explains your code errors in plain English using AI.
 
Built with **Python**, **Tkinter**, and **GitHub Models**.
 
---
 
## What It Does
 
Paste any bug or error message into the app, hit the button, and the AI will explain:
 
- 🐛 What the error means
- 💡 Why it might be happening
- 🔧 How to fix it
- 🎓 What to learn from it
 
---
 
## Tech Stack
 
| Tool | Purpose |
|------|---------|
| Python 3.14 | Programming language |
| Tkinter | Desktop GUI |
| OpenAI library | Talks to the AI API |
| GitHub Models | Free AI model hosting (GPT-4o mini) |
| python-dotenv | Loads credentials from .env |
 
---
 
## Project Structure
 
```
Error-Explainer-Agent/
├── agent.py       # AI logic — connects to GitHub Models
├── GUI.py         # The desktop window and UI
├── .env           # Your credentials (never shared — in .gitignore)
├── .gitignore     # Tells Git to ignore .env and __pycache__
└── README.md      # This file
```
 
---
 
## Setup
 
### 1. Clone the repository
```
git clone https://github.com/LeslyDTech/Error-Explainer-Agent.git
cd Error-Explainer-Agent
```
 
### 2. Install dependencies
```
pip install openai python-dotenv
```
 
### 3. Get a free GitHub token
1. Go to [github.com](https://github.com) → Settings
2. Developer settings → Personal access tokens → Tokens (classic)
3. Click **Generate new token (classic)**
4. Give it a name, set an expiration, leave all scopes unchecked
5. Click **Generate token** and copy it immediately
 
### 4. Create your `.env` file
Create a file named `.env` in the project folder with this inside:
```
ENDPOINT=https://models.inference.ai.azure.com
API_KEY=your_github_token_here
MODEL_NAME=gpt-4o-mini
```
 
### 5. Run the app
```
python GUI.py
```
 
---
 
## How to Use
 
1. Paste your error message or buggy code into the top box
2. Click **⚡ Explain This Bug**
3. Read the explanation in the output panel below
4. Use the **Copy** button to copy the explanation
 
---
 
## Important Notes
 
- Never share your `.env` file or upload it to GitHub
- Your GitHub token expires — generate a new one when it does and update your `.env`
- Always run the app using `python GUI.py`, not `agent.py`
