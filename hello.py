from fastapi import FastAPI

app = FastAPI()


@app.get("/hello")
def greet(name: str = "World"):
    return {"message": f"Hello, {name}!", "source": "FastAPI"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)