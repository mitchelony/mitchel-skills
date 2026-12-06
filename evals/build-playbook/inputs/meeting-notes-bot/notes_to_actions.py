import sys, os, json
import anthropic
import requests

SLACK_WEBHOOK = os.environ["SLACK_WEBHOOK_URL"]
client = anthropic.Anthropic()

PROMPT = """Extract the action items from these meeting notes.
Return JSON: [{{"owner": "...", "task": "...", "due": "..."}}]

Notes:
{notes}"""

def extract(notes: str):
    msg = client.messages.create(
        model="claude-sonnet-5-5",
        max_tokens=1000,
        messages=[{"role": "user", "content": PROMPT.format(notes=notes)}],
    )
    return json.loads(msg.content[0].text)

def post(items):
    text = "\n".join(f"• *{i['owner']}*: {i['task']} (due {i['due']})" for i in items)
    requests.post(SLACK_WEBHOOK, json={"text": text})

if __name__ == "__main__":
    notes = open(sys.argv[1]).read()
    post(extract(notes))
