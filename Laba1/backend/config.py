import os
from dotenv import load_dotenv

load_dotenv()

IP_SOURCE = os.getenv("TYPE", "ipapi").lower()