
Run once inside Python shell

In your project folder:
"""
python


Then inside Python REPL:

from app import app
from extensions import db
import models

with app.app_context():
    db.create_all()


This will create the student and employee tables inside portal.db.

Exit the shell:

exit()

"""







