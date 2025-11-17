from fastapi import FastAPI
from routers import analysis
import uvicorn
# import reload 

app = FastAPI()
app.include_router(analysis.router)
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)