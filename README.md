# wesender-python

Officiële Python SDK voor de [WeSender](https://wesender.nl) e-mail API.

## Installatie

```bash
pip install wesender
```

## Gebruik

```python
import os
from wesender import Wesender

ws = Wesender(os.environ["WS_API_KEY"])

# E-mail versturen
result = ws.emails.send(
    from_="noreply@joudomein.nl",
    to="klant@voorbeeld.nl",
    subject="Welkom!",
    html="<h1>Hallo!</h1>",
)
print(result["id"])

# Domeinen bekijken
domains = ws.domains.list()

# Webhook aanmaken
webhook = ws.webhooks.create(
    "https://jouwapp.nl/webhooks/email",
    ["email.delivered", "email.bounced"],
)
```

## Vereisten

Python 3.8+ (geen externe dependencies)

## Links

- [Documentatie](https://wesender.nl/docs/sdks/python)
- [Issues](https://github.com/wesender/wesender-python/issues)
