from pydantic import BaseModel

class Address(BaseModel):

    city: str
    state: str
    pin: str

class Patient(BaseModel):

    name: str
    gender: str
    age: int
    address: Address

address_dict = {'city': 'nellore', 'state': 'ap', 'pin': '524004'}

address1 = Address(**address_dict)

patient_dict = {'name': 'victor', 'gender': 'male', 'age': 27, 'address': address1}

patient1 = Patient(**patient_dict)

temp = patient1.model_dump(include={})

print(type(temp))























# Better organization of related data (e.g., vitals, address, insurance)

# Reusability: Use Vitals in multiple models (e.g., Patient, MedicalRecord)

# Readability: Easier for developers and API consumers to understand

# Validation: Nested models are validated automatically—no extra work needed