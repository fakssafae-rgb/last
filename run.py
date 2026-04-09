"""
QATRA – Application Entry Point (Vercel + gunicorn compatible)
"""
import os
import sys

this_dir = os.path.dirname(os.path.abspath(__file__))
if this_dir not in sys.path:
    sys.path.insert(0, this_dir)

from app import create_app

env = os.environ.get("FLASK_ENV", "production")
app = create_app(env)

# Vercel requires the WSGI callable to be named 'app' at module level
# (already satisfied — Flask instance is named 'app')

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 8000)),
        debug=(env == "development"),
    )
