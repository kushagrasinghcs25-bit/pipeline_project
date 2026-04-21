import time

def run():
    print("Weather pipeline running...")
    time.sleep(1)
    
    return {
        "status": "success",
        "output": "weather.json",
        "runtime": 1
    }