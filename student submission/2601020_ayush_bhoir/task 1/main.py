from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "The application is running smoothly."
    }
@app.post("/addition")
def add(num1 : int, num2: int):
    return {
        'result': num1 + num2
        }

