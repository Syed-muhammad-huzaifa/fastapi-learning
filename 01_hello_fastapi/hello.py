from fastapi import FastAPI

# FASTAPI object create ho raha ha ha idhr 

app = FastAPI()

# basic endpoint "/"
# browser per jab bhi "/" route hit hoga to ye function run hoga
# browser hamesha get request ki jati ha
@app.get("/")
def hello_fastapi():
    return {"message":"hello fastapi"}

# Run fastapi :
# uv run uvicorn main:app --host 0.0.0.0 --port 8000 --reload
# fastapi dev main.py

