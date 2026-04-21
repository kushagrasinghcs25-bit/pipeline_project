import time

def run():
    print("News pipeline running...")
    time.sleep(1)
    
    return {
        "status": "success",
        "output": "news.json",
        "runtime": 1
    }