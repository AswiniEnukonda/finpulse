# Deploying FinPulse on PythonAnywhere

This guide provides step-by-step instructions for deploying your **FinPulse Financial Management System** on **PythonAnywhere** with full MySQL database support.

---

## 📋 Step 1: Upload Your Code to PythonAnywhere

1. Log into your [PythonAnywhere Account](https://www.pythonanywhere.com/).
2. Open a **Bash Console** from the Dashboard.
3. Clone or upload your project into `~/finpulse`:
   ```bash
   git clone <your-repo-url> ~/finpulse
   # OR if uploading zip, unzip to ~/finpulse
   ```

---

## 🐍 Step 2: Set Up Virtual Environment & Install Dependencies

In your PythonAnywhere Bash Console, run:

```bash
cd ~/finpulse/backend
python3.10 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## 🗄️ Step 3: Configure PythonAnywhere MySQL Database

1. Go to the **Databases** tab in your PythonAnywhere Dashboard.
2. Set your **MySQL Password** if you haven't already.
3. Create a new database named `finpulse_db`.
   - Your full database name will be: `username$finpulse_db`
   - Your host will be: `username.mysql.pythonanywhere-services.com`

---

## ⚙️ Step 4: Configure Web App on PythonAnywhere

1. Go to the **Web** tab in PythonAnywhere and click **Add a new web app**.
2. Choose **Manual configuration** (do not select Django or Flask).
3. Select **Python 3.10** (or Python 3.11).
4. Under the **Virtualenv** section, set the path to your virtual environment:
   `/home/yourusername/finpulse/backend/venv`
5. Under the **Code** section:
   - Source code: `/home/yourusername/finpulse/backend`
   - Working directory: `/home/yourusername/finpulse/backend`

---

## 📝 Step 5: Configure WSGI File

1. Click on the **WSGI configuration file** link on the **Web** tab (e.g., `/var/www/yourusername_pythonanywhere_com_wsgi.py`).
2. Replace all of its content with the following:

```python
import os
import sys

# 1. Set path to your project
path = '/home/yourusername/finpulse/backend'
if path not in sys.path:
    sys.path.insert(0, path)

# 2. Configure Environment Variables for PythonAnywhere MySQL
os.environ["MYSQL_HOST"] = "yourusername.mysql.pythonanywhere-services.com"
os.environ["MYSQL_USER"] = "yourusername"
os.environ["MYSQL_PASSWORD"] = "YOUR_MYSQL_PASSWORD"
os.environ["MYSQL_DB"] = "yourusername$finpulse_db"

# 3. Convert FastAPI (ASGI) to WSGI using a2wsgi
from a2wsgi import ASGIMiddleware
from app.main import app as asgi_app

application = ASGIMiddleware(asgi_app)
```
*(Replace `yourusername` and `YOUR_MYSQL_PASSWORD` with your actual PythonAnywhere credentials!)*

---

## 🚀 Step 6: Reload Your Web App & Verify

1. Go back to the **Web** tab in PythonAnywhere.
2. Click the green **Reload yourusername.pythonanywhere.com** button.
3. Open `https://yourusername.pythonanywhere.com/` in your browser!

Your FinPulse web application will be live, connected to your PythonAnywhere MySQL database, and operating smoothly with real-time HTTP polling sync!
