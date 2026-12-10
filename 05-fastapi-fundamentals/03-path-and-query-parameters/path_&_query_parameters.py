from fastapi import FastAPI, HTTPException, Path, Query
import json

app = FastAPI()     

def load_data():
    # Function to load data from a file or database
    # This is a placeholder function and should be implemented to load actual data
    with open("patients.json", "r") as file:
        data = json.load(file)
    # return {"message": "Data loaded successfully"}
    return data

@app.get("/")       
def hello():        
    return {"message": "Patient Management System API"}     

@app.get("/about")
def about():        
    return {"message": "A fully functional API to manage your patients records"}

@app.get('/view')
def view():
    data =  load_data()  # Call the load_data function to retrieve and return the data
    return data

@app.get('/patient/{patient_id}')
def view_patient(patient_id: str = Path(..., description='ID of the patient in the database', example='P001')):
    # load all the patients
    data = load_data()

    if patient_id in data:
        return data[patient_id]
    # return {'error':'patient not found'}
    raise HTTPException(status_code=404, detail="Patient not found")

@app.get('/sort')
def sort_patients(sort_by: str = Query(..., description='Sort on the basis on height, weight or bmi'), 
                  order: str = Query("asc", description="sort in asc or desc")): # optional

    valid_fields = ['height', 'weight', 'bmi']

    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f"Invalid field. Must be one of {valid_fields}")

    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail="Invalid order. Must be 'asc' or 'desc'")

    data = load_data()

    sort_order = True if order == 'asc' else False

    sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by, 0), reverse=sort_order)

    return sorted_data