from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def fetch_api():
    return{
        "message":"hello my fastapi students all godd "
    }

