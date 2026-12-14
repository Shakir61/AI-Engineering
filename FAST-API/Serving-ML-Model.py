from fastapi import FastAPI
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal
import pickle
import pandas as pd
from fastapi.responses import JSONResponse

# also load the dowloaded model into the directory in which the FAST-API is running
# import the model and load it into a variable
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)
    
app = FASTAPI()

# Validation through pydantic model:
class UserInput(BaseModel):
    age: Annotated[int, Field(..., gt=0, lt=100, description="Age of the patient", examples=[28])]
    weight: Annotated[float, Field(..., gt=0, description="Weight of the patient in kg", examples=[58.0])]
    height: Annotated[float, Field(..., gt=0, lt=3, description="Height of the patient in m", examples=[1.65])]
    income_lpa: Annotated[float, Field(..., gt=0, description="Income per annum in USD", examples=[50000.0])]
    smoker: Annotated[bool, Field(..., description="Whether the patient smokes", examples=[False])]
    city: Annotated[str, Field(..., description="City of the patient", examples=[ "New York" ])]
    occupation: Annotated[str, Literal["Retired", "Freelancer", "Student", "Government_Job", "Business_Owner", "Unemployed", "Private_Job"], Field(description="Occupation of the patient", examples=[ "Engineer" ])]
    
    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight / (self.height ** 2), 2)
    
    @computed_field
    @property
    def lifestyle_risk(self) -> str:
        if self.smoker and self.bmi >= 30:
            return "high"
        elif self.smoker  or self.bmi > 27:
            return "medium"
        else:
            return "Low"
        
    @computed_field
    @property
    def age_group(self) -> str:   
        if self.age < 25:
            return "young"
        elif self.age < 45:
            return "adult"
        elif self.age < 60:
            return "middle-aged"
        else:
            return "senior"
        
    @computed_field
    @property
    def city_tier(self) -> str: 
        if self.city in tier_1_cities:
            return "Tier 1"
        elif self.city in tier_2_cities:
            return "Tier 2"
        else:
            return "Tier 3"
        
@app.post("/predict") 
def predict_premium(data: UserInput):       
    
    input_df = pd.DataFrame([{
        "bmi": data.bmi,
        "age_group": data.age_group,
        "lifestyle_risk": data.lifestyle_risk,
        "city_tier": data.city_tier,
        "income_lpa": data.income_lpa,
        "occupation": data.occupation
    }])  # Convert the input data to a DataFrame
    
    prediction = model.predict(input_df)[0]  # Use the loaded model to make a prediction
    
    return JSONResponse(status_code=200, content={"predicted_category": prediction})