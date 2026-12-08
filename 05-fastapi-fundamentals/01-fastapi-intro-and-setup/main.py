from fastapi import FastAPI

app = FastAPI()     # defined an object of FastAPI class

@app.get("/")       # created a route for the root endpoint using the get method, decorator
def hello():        # function that will be executed when the root endpoint is accessed
    return {"message": "Hello World!"}     # OP will be a JSON response with a message key and value "Hello World!"

@app.get("/about")
def about():        # function that will be executed when the /about endpoint is accessed
    return {"message": "This is a FastAPI application."}     # OP will be a JSON response with a message key and value "This is a FastAPI application."

# How to run the FastAPI application:
# 1. Save the code in a file named main.py
# 2. Open a terminal and navigate to the directory where main.py is located
# 3. Run the command: uvicorn main:app --reload  []


# How to access documentation:
# FastAPI automatically generates interactive API documentation for your application.
# You can access the documentation by visiting the following URLs in your web browser:
# 1. Swagger UI: http://localhost:8000/docs
# 2. ReDoc: http://localhost:8000/redoc