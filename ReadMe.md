# emailAgent — Quick start

Prerequisites
- Python 3.11+
- IBM Orchestrate Service
- Mailersend.com Account

Create environment and install dependencies
```bash
python --version
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Orchestrate (replace placeholders)
```bash
orchestrate env add -n emailAgent -u <SERVICE_INSTANCE_URL> --activate

orchestrate connections add -a emailSend

orchestrate tools import -k python -f emailTool/send_email.py -r emailTool/requirements.txt -a emailSend

orchestrate agents import -f agents/email_agent.yaml
```

Notes
- Provide credentials (api_key, receiver_name, receiver_email, sender_name, sender_email) via Orchestrate UI or CLI. Do not store secrets in the repo.
- Key files: `requirements.txt`, `emailTool/send_email.py`.
