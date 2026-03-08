from fastapi import FastAPI
import json
import random
import os

app = FastAPI()

# ---------- Load crossword data safely ----------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
json_path = os.path.join(BASE_DIR, "minis.json")

with open(json_path, "r") as f:
    CROSSWORDS = json.load(f)["crosswords"]


# ---------- Routes ----------

@app.get("/mini")
def get_mini():
    return random.choice(CROSSWORDS)


@app.get("/health")
def health():
    return {"status": "OK"}


# ---------- Run only if local debugging ----------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)