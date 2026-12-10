from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def fetch_api():
    return{
        "message":"hello NIKHIl ncjk    wkd     wdd fefh  "
    }

