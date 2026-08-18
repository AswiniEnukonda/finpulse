import os
import sys

# 1. Add backend directory to Python path
path = os.path.expanduser('~/finpulse/backend')
if path not in sys.path:
    sys.path.insert(0, path)

# 2. Set environment variables (Optional: set PythonAnywhere MySQL credentials)
# os.environ["MYSQL_HOST"] = "yourusername.mysql.pythonanywhere-services.com"
# os.environ["MYSQL_USER"] = "yourusername"
# os.environ["MYSQL_PASSWORD"] = "your_mysql_password"
# os.environ["MYSQL_DB"] = "yourusername$finpulse_db"

# 3. Import FastAPI app and convert to WSGI using a2wsgi
from a2wsgi import ASGIMiddleware
from app.main import app as asgi_app

application = ASGIMiddleware(asgi_app)
