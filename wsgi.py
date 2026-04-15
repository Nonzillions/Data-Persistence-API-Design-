import sys
import os

# Add your project path
project_path = '/home/Nonzillions/gender-api-project'
if project_path not in sys.path:
    sys.path.insert(0, project_path)

# Change working directory
os.chdir(project_path)

# Import your Flask app
from main import application

# That's it! Flask works directly with WSGI