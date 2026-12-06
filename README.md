# Nova Chat

A clean, lightweight web-based AI chatbot with conversation memory and a responsive floating-bar interface.

## Project Layout

```text
nova-chat/
├── core/
│   ├── __init__.py       # Server initialization
│   ├── config.py         # Environment settings
│   ├── assistant.py      # AI logic & conversation history
│   ├── routes.py         # Web & JSON API routes
│   ├── static/
│   │   └── style.css     # Responsive dark stylesheet
│   └── templates/
│       └── index.html    # Chat UI
├── .env.example          # Environment variable template
├── .gitignore            # Git exclusion rules
├── requirements.txt      # Python dependencies
└── main.py               # Start the system
```

## Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/sammyn7m-bit/nova-chat.git
   cd nova-chat
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your environment variables**
   ```bash
   cp .env.example .env
   ```
   Open `.env` and add your API key.

4. **Run the server**
   ```bash
   python main.py
   ```
   Open `http://127.0.0.1:5000` in your browser.

