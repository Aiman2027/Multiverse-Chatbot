# 🤖 Multiverse Chatbot

Multiverse Chatbot is a **stateful AI chatbot** built with **Streamlit** and powered by **Google Gemini 2.5 Flash**. The application allows users to have continuous conversations with an AI while keeping the previous messages visible using Streamlit's **Session State**.

This project was developed as part of the **MirAI School of Technology Virtual Summer Internship 2026 – AI Builder Track**.

---

## ✨ Features

- 💬 Interactive AI chat interface
- 🧠 Persistent conversation history
- 🔄 Maintains previous messages across Streamlit reruns
- 🤖 Powered by Google Gemini 2.5 Flash
- 💾 Uses `st.session_state` for chat memory
- 🗑️ Clear Chat functionality
- ⚡ Streamlit native `st.chat_input()`
- 💭 Displays user and AI messages separately
- 🔒 Secure API key management using `.env`
- 🎨 Simple and user-friendly Streamlit interface

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Google Gemini API
- Google GenAI SDK
- python-dotenv

---

## 📂 Project Structure

```text
Multiverse-Chatbot/
│
├── app.py
├── README.md
├── .gitignore
└── .env



> **Note:** The `.env` file stores your API key and should never be uploaded to GitHub.

---

## 🚀 Getting Started

### Clone the Repository

```bash
git clone https://github.com/Aiman2027/Multiverse-Chatbot.git
```

### Navigate to the Project Folder

```bash
cd Multiverse-Chatbot
```

### Install Dependencies

```bash
pip install streamlit google-genai python-dotenv
```

### Create a `.env` File

```env
GEMINI_API_KEY=your_api_key_here
```

### Run the Application

```bash
streamlit run app.py
```

---

## 🎯 How to Use

1. Launch the application.
2. Select an AI personality from the sidebar.
3. Adjust the Character Intensity slider.
4. Enter your message using the chat input.
5. Receive an AI response based on the selected personality.
6. Continue the conversation with persistent chat history.
7. Click **Clear Chat** to start a new conversation.

---

## 📚 Learning Outcomes

Through this project, I learned how to:

- Build interactive AI applications with Streamlit
- Integrate the Google Gemini API
- Create personality-based AI conversations
- Use Session State to maintain chat history
- Work with Streamlit's native chat components
- Manage API keys securely using `.env`

---

## 👩‍💻 Developed By

**Aiman Nishat**

- **GitHub:** https://github.com/Aiman2027
- **LinkedIn:** https://www.linkedin.com/in/aiman-nishat/

---

⭐ **If you found this project helpful or interesting, consider giving it a Star on GitHub!**
