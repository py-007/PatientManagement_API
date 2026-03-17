from fastapi import FastAPI,HTTPException,Path,Query

app = FastAPI(title = "Patient Management system",description="API for the patients in the DB",version='1.0')

import json
def load_data():
    with open('patients.json','r') as f:
        data = json.load(f)
    return data



@app.get("/")
def view():
    return {"message":"This is patient managemnet system"}

@app.get("/patients")
def view_patients():
    data = load_data()
    return data


@app.get("/patients/{patient_id}")
def patient(patient_id:str = Path(description='Id of the patient',example='P001')) :

    data = load_data()
    if patient_id not in data:
        raise HTTPException(status_code = 404,detail = f"Patient with id {patient_id} does not exist")

    return data[patient_id]

@app.get("/sort")
def sorted_patients(
    sort_by:str = Query(...,description='Sorting fileds-> age,height,weight,bmi',example='height'),
    order_by:str = Query('asc',description='Ordering fields-> asc,desc',example='asc')
    ):

    valid_fields = ['age','height','weight','bmi']

    if sort_by not in valid_fields:
        raise HTTPException(status_code=400,detail=f'Invalid filed, choose from the fields {valid_fields}')
    
    if order_by not in ['asc','desc']:
        raise HTTPException(status_code=400,detail=f'Please choose from asc or desc')

    data = load_data()

    order = True if order_by == 'desc' else False
    sorted_data = sorted(data.values(),key = lambda x:x.get(sort_by,0),reverse = order)

    return sorted_data