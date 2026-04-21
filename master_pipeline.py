import json
import importlib
import time
import sqlite3
from utils.db import init_db
from utils.logger import log

print("MASTER PIPELINE STARTED")

init_db()

with open("config.json") as f:
    config = json.load(f)

pipelines = config["pipelines"]

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

for name in pipelines:
    log(f"Starting {name}")
    start = time.time()

    try:
        module = importlib.import_module(f"pipelines.{name}")
        result = module.run()

        status = result["status"]
        output = result["output"]
        runtime = result["runtime"]
        error = None

    except Exception as e:
        status = "failure"
        output = None
        runtime = time.time() - start
        error = str(e)

    end = time.time()

    cursor.execute("""
    INSERT INTO pipeline_logs VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        name,
        start,
        end,
        runtime,
        status,
        output,
        error
    ))

    conn.commit()

conn.close()

print("ALL DONE ✅")