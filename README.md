---

# Pyeitaa

A simple Python SDK for interacting with the Eitaa API.

Lightweight, easy-to-use wrapper for Eitaa messenger API.

---

## 🚀 Installation

```bash
pip install pyeitaa
```
---
### How do I get a token?
To get the token, go to the site: [Website](https://eitaayar.ir/)
---

⚡ Quick Start

```python
from pyeitaa import Eitaa

bot = Eitaa("YOUR_TOKEN")

print(bot.get_me())
```
---

# 💬 Send Message

```python
bot.send_message(
    chat_id="123456",
    text="Hello from Pyeitaa!"
)
```

This method is used to send a text message to a channel or group.

If successful, the API returns a JSON response containing the sent message data.

### Parameters

- chat_id (required)  
  Unique identifier of the channel or group.  
  You can also use the username without @.  
  Example: chat_id="eitaayar" or chat_id="1404"

- text (required)  
  Message content to send.

- title (optional)  
  Internal title used in the panel for search and display purposes.

- disable_notification (optional)  
  If set to True, the message will be sent silently without notifications.

- reply_to_message_id (optional)  
  If set, the message will be sent as a reply to another message ID.

- date (optional)  
  Unix timestamp for scheduled sending.  
  (Seconds since 1970-01-01 UTC)

- pin (optional)  
  If True, the message will be pinned after sending.

- viewCountForDelete (optional)  
  Automatically deletes the message after reaching a specific view count.

---

# 📎 Send File

```python
bot.send_file(
    chat_id="123456",
    file_path="image.png",
    caption="Hello file"
)
```

This method is used to send media or any file type to the messenger.

### Parameters

- chat_id (required)  
  Channel or group identifier.

- file_path (required)  
  Path to the file to be sent.

- caption (optional)  
  Text caption for the file (used instead of text in send_message).

---

### 📌 Important Notes

- To send a GIF file, rename the file extension to .gif before sending.  
  Example: sample.mp4 → sample.gif

- To send a sticker, rename the file extension to .webp.  
  Example: sample.png → sample.webp

---

### ⚠️ Behavior Notes

- caption is used instead of text for media messages.
- All file types are handled through the same method.
---


⚠️ Exceptions

```python
from pyeitaa.exceptions import EitaaError, EitaaAuthError

try:
    bot.get_me()
except EitaaAuthError:
    print("Invalid token")
except EitaaError:
    print("General error")
```
---

🧠 Features

Simple and clean API

File upload support

Custom exceptions

Lightweight (only httpx)

Easy to extend


---

📦 Project Status

Alpha version (0.1.0)


---

🛠 Requirements

Python 3.8+

httpx

---

📌 Roadmap

Async support

Webhook system

Retry mechanism

Rate limiting

Better response objects

---

## 📄 License

see full license here: [LICENSE](LICENSE)