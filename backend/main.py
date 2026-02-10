from fastapi import FastAPI # This imports the FastAPI framework


app = FastAPI() # Creates a FastAPI application object. This initializes the FastAPI application. 

@app.get("/") # This defines a GET API endpoint at the root URL.When someone visits /, run the function below. This creates an API endpoint
def root(): # This function runs when the endpoint is called
    return {"message": "WorkPortal backend is running"} #Sends a response back to the browser.Confirms our backend is working. The API returns a JSON response