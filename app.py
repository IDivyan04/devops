"""
Simple FastAPI application for DevOps Lab demo.
"""

from fastapi import FastAPI
import webbrowser
import threading

app = FastAPI()


@app.get("/")
def home():
    """Return a welcome message for the DevOps Lab."""
    return "Welcome to DevOps Lab - Version 5"
@app.post("/predict")
def predict(data: dict):
    df = pd.DataFrame([data])
    prediction = model.predict(df)
    return {"prediction": int(prediction[0])}


def open_browser():
    webbrowser.open_new("http://127.0.0.1:8000")


if __name__ == "__main__":
    import uvicorn
    threading.Timer(1.0, open_browser).start()
    uvicorn.run(app, host="127.0.0.1", port=8000)