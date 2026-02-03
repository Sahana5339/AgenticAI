from typing import List, Optional
from pydantic import BaseModel, ConfigDict
from datetime import datetime

class Landlord(BaseModel):
    model_config = ConfigDict(json_encoders={datetime: lambda dt: dt.isoformat()})
    
    id: str
    name: str
    car_id: str
    contact_number: str
    email: str
    address: str
    last_updated: Optional[str] = None

class Property(BaseModel):
    model_config = ConfigDict(json_encoders={datetime: lambda dt: dt.isoformat()})

    id: str
    address: str
    city: str
    state: str
    zip_code: str
    rent_amount: float
    number_of_bedrooms: int
    number_of_bathrooms: float
    is_available: bool
    landlord_id: Optional[str] = None  # Foreign key to Landlord
    last_updated: Optional[str] = None  # ISO 8601 timestamp
    





