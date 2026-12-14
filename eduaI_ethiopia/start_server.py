import uvicorn
import sys
import os

os.chdir(r"c:\Users\aaa\Desktop\EduAI21\eduaI_ethiopia")
sys.path.insert(0, r"c:\Users\aaa\Desktop\EduAI21\eduaI_ethiopia")

from main import app

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)