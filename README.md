# Multi-Agent Email Assistant

An AI-powered multi-agent system that selects the best internship application email, formats it into a professional HTML email, and sends it automatically using an email service.

## Features

* AI-based email evaluation and selection
* Multi-agent architecture
* Automatic email formatting in HTML
* Email sending through SMTP
* Environment variable management with `.env`
* Modular and scalable project structure

## Project Architecture

The system contains two AI agents:

### Internship Manager Agent

* Reviews multiple internship application emails
* Selects the most professional email
* Returns only the selected email

### Email Manager Agent

* Receives the selected email
* Generates a professional Persian subject
* Converts the email content to HTML format
* Sends the final email using an email tool

## Project Structure

```
multi-agent-email-assistant/
│
├── src/
│   ├── main.py
│   ├── ai_agents.py
│   └── email_service.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone <repository-url>
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file based on `.env.example` and add your credentials.

5. Run the project:

```bash
python src/main.py
```

## Environment Variables

```
AVALAI_API_KEY=your_api_key
EMAIL_SENDER=your_email
EMAIL_RECEIVER=receiver_email
EMAIL_APP_PASSWORD=your_app_password
```

## Workflow

Input Emails
↓
Internship Manager Agent
↓
Best Email Selection
↓
Email Manager Agent
↓
HTML Formatting
↓
SMTP Email Sending

## Technologies Used

* Python
* OpenAI Agents SDK
* OpenAI-compatible API
* Async Programming (`asyncio`)
* SMTP
* Python Dotenv
* Git & GitHub
