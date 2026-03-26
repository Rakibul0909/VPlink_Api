# 🔗 VPLINK API - Python Shortlink Generator

This repository demonstrates how to use the **VPLINK API** to generate short links using Python.

---

## 🚀 Features

* Convert long URLs into short links
* Simple and lightweight Python implementation
* Easy integration into bots (Telegram, Flask, etc.)

---

## 📦 Requirements

* Python 3.x
* `requests` library

Install dependencies:

```bash
pip install requests
```

---

## 🔑 Configuration

Update your API credentials inside the script:

```python
API_KEY = "YOUR_API_KEY"
BASE_URL = "https://vplink.in/api"
```

---

## 🧠 How It Works

The API call follows this format:

```
https://vplink.in/api?api=API_KEY&url=LONG_URL
```

---

## 💻 Python Implementation

```python
import requests

API_KEY = "YOUR_API_KEY"
BASE_URL = "https://vplink.in/api"

def create_shortlink(long_url):
    params = {
        "api": API_KEY,
        "url": long_url
    }

    response = requests.get(BASE_URL, params=params)

    try:
        return response.json()
    except:
        return response.text

# Example usage
if __name__ == "__main__":
    result = create_shortlink("https://google.com")
    print(result)
```

---

## 🧪 Example API Request

```
https://vplink.in/api?api=YOUR_API_KEY&url=https://google.com
```

---

## 📤 Example Response

### ✅ Success

```json
{
  "status": "success",
  "shortenedUrl": "https://vplink.in/abc123"
}
```

### ❌ Error

```json
{
  "status": "error",
  "message": "Invalid API key"
}
```

---

## ⚠️ Important Notes

* This API is **unofficial / undocumented**
* Endpoint structure may change anytime
* Avoid exposing your API key publicly
* Always implement error handling in production

---

## 🔒 Security Tips

* Store API key in environment variables
* Do not push API key to GitHub

Example:

```python
import os
API_KEY = os.getenv("VPLINK_API_KEY")
```

---

## 🤖 Use Cases

* Telegram bots
* URL shortener tools
* Automation scripts
* Affiliate link masking

---

## 📜 License

This project is for educational purposes only.

---

## 👑 Author

**Rakibul Islam**

---

⭐ If you like this project, give it a star on GitHub!
