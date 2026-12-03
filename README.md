# Customer-care chatbot – Airtel WHack 2017 hackathon

A self-care chatbot for a telecom operator's customers, built in 24 hours at **Airtel WHack (What The Hack) 2017**, under the self-care and customer experience theme.

The conversation flows were designed from a sample of public customer tweets to the operator's support handle, which showed what customers ask about most: data not working, finding a bill, unexpected charges and number porting.

## What the bot handles

| Story | Example user message | What the bot does |
|---|---|---|
| Greeting | "hi, this is Moritz" | greets the user by name and offers help |
| Data not working | "my internet is not working" | asks prepaid or postpaid, then narrows down the cause |
| Find my bill | "where can I find my bill" | explains how to get it and offers to schedule a call |
| High bill | "why was I charged a high bill" | asks for the number, looks it up in a sample account file and explains likely reasons (roaming, data overuse, add-on subscriptions) |
| Porting | "port my number to another network" | gives porting steps, or tries to retain the customer |
| Comparison | "why should I choose this network" | shares survey results on speed and coverage |

Account lookups use a small made-up file (`app/wit/users.json`) with dummy numbers like `123456789`. No real customer data is used.

## How it works

- **Flask + Flask-SocketIO** web app with a chat window that updates live
- **Wit.ai** (via `pywit`) for intent and entity detection (phone number, plan type, contact name) and for the conversation stories
- Python actions that read the context and build replies, e.g. the bill explanation from the account record
- Text normalisation before messages are sent to Wit.ai

## Run it

The code dates from 2017 and targets Python 2.7.

```bash
pip install -r requirements.txt
export WIT_ACCESS_TOKEN=...          # server token of your Wit.ai app
export FLASK_SECRET_KEY=...          # any random string
python flask_chatbot.py
```

Then open `http://localhost:33507` (or set `PORT`). A `Procfile` is included for Heroku-style deployment.

## Limitations

- Single-turn statements only; each story needs more example conversations before it is reliable.
- Wit.ai's "stories" feature used here has since been retired, so the flows would need rebuilding against the current Wit.ai API.
