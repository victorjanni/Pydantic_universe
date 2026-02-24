from pydantic import AnyUrl, BaseModel,EmailStr, Field
from typing import List, Dict, Optional,Annotated

class Patient(BaseModel):
    name: Annotated[str, Field(max_length=50, title='name of the patient', 
                               description='Give the name of the patient in less than 50 chars', examples=['victor','varun'])]
    linkedin: AnyUrl
    email:EmailStr
    age:int =Field(gt=0, lt=120)
    weight:Annotated[float, Field(gt=0, strict=True)]
    married:Annotated[bool, Field(default=None, description='it is about patient is married or not')]
    allergies: Annotated[Optional[List[str]],Field(default=None,max_length=5, description='its about allergies')]
    contact_details:Dict[str,str]


def insert_patient_data(patient: Patient): 
    print(patient.name)
    print(patient.age)
    print('inserted into database')

def update_patient_data(patient: Patient): 
    print(patient.name)
    print(patient.age)
    print('updated into database')    

patient_info = {'name':'victor', 'age': 27, 'weight':88.4,'linkedin':'http://linkedin.com','email':'victor@gmail.com','married':False,'allergies':['dust','pollen']
                , 'contact_details':{ 'phone':'08989988'}}

patient1=Patient(**patient_info)

update_patient_data(patient1)