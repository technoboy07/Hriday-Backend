import sys
import logging
 
sys.path.insert(0, '/home/piyush24/Desktop/Flask_App/ECG_Flask/')
sys.path.insert(0, '/home/piyush24/Desktop/Flask_App/ECG_Flask/myenv/lib/python3.10/site-packages')
 
# Set up logging
logging.basicConfig(stream=sys.stderr, level=logging.DEBUG)
 
# Import and run the Flask app
from app import app as application
