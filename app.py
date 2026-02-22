"""Entry-point script for the AgroIntel application.

The factory and extensions live in the package's `__init__.py` so that
importing `agrointel` anywhere in the code returns the same instances
regardless of how the module is executed (as `__main__` vs `import
agrointel`).  This prevents the "SQLAlchemy not registered with this
instance" runtime error that was occurring during user registration.

Run the server with either:

    python -m agrointel.app

or using the Flask CLI by setting
`FLASK_APP=agrointel.app:create_app`.
"""

import os
import sys

# When executing the module as a script (e.g. `python app.py` inside the
# `agrointel` directory) Python sets `__package__` to `None` and the
# current directory is added to `sys.path` instead of its parent.  In that
# situation imports like `from agrointel import ...` fail because the
# package directory itself is shadowing the package.  We detect this case
# and prepend the parent directory to `sys.path` so the package can be
# resolved successfully.
if __package__ is None:
    parent = os.path.dirname(os.path.dirname(__file__))
    if parent not in sys.path:
        sys.path.insert(0, parent)

from agrointel import create_app, db
import threading
import webbrowser

# Models are imported only when the script is executed directly so that
# the package can be imported without touching the database during
# unit tests or CLI commands.

if __name__ == '__main__':
    app = create_app()
    with app.app_context():
        from agrointel.models import User, Crop, HarvestBatch, MarketPrice, SoilHealth
        db.create_all()
        
    def open_browser():
        webbrowser.open_new('http://127.0.0.1:5000/')
        
    # Only open the browser if the Werkzeug reloader is running the main process
    # or if we are not using the reloader at all.
    if os.environ.get('WERKZEUG_RUN_MAIN') == 'true' or not app.debug:
        threading.Timer(1.25, open_browser).start()

    app.run(debug=True, port=5000)

