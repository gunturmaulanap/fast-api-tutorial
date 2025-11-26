from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def index():
    return {'data':{'name':'FastAPI Example','version':'1.0.0'}}

@app.get("/about")
def about():
    return {'data': 'This is a simple FastAPI application.'}