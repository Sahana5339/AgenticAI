import json
from typing import Dict, List
from models.data_models import Property, Landlord
from services.service import Service
from repos.repo import Repo
from constants import DB_NAME
from datetime import datetime
from collections import Counter

repo = Repo(DB_NAME)
service = Service(repo)

# Tool 1: Get all properties
async def get_properties() -> List[Property]:
    return await service.get_all_properties()


# Tool 3: List properties by city
async def list_properties_by_city(city: str) -> List[Property]:
    all_props = await service.get_all_properties()
    return [p for p in all_props if p.city.lower() == city.lower()]

# Tool 4: Filter properties by bedroom count
async def filter_properties_by_bedrooms(min_bedrooms: int) -> List[Property]:
    all_props = await service.get_all_properties()
    return [p for p in all_props if p.number_of_bedrooms > min_bedrooms]

# Tool 5: Check availability by ZIP code
async def check_property_by_zip(zip_code: str) -> Dict[str, bool]:
    all_props = await service.get_all_properties()
    available = any(p.zip_code == zip_code for p in all_props)
    return {"available": available}

# Tool 6: Update rent by property name
async def modifying_property_rent(name: str, new_rent_amount: float) -> Dict:
    all_props = await service.get_all_properties()
    target = next((p for p in all_props if p.address.lower() == name.lower()), None)
    if not target:
        return {"error": "Property not found"}
    target.rent_amount = new_rent_amount
    updated = await service.update_properties(target.id, target)
    return {"message": f"Updated rent for {name} to Rs{new_rent_amount}"}

# Tool 7: Register property
async def register_property(
    id: str,
    address: str,
    city: str,
    state: str,
    zip_code: str,
    rent_amount: float,
    number_of_bedrooms: int,
    number_of_bathrooms: float,
    is_available: bool
) -> Property:
    property_data = {
        "id": id,
        "address": address,
        "city": city,
        "state": state,
        "zip_code": zip_code,
        "rent_amount": rent_amount,
        "number_of_bedrooms": number_of_bedrooms,
        "number_of_bathrooms": number_of_bathrooms,
        "is_available": is_available
    }
    return await service.create_property(property_data)

# Tool 8: Count total properties
async def count_total_properties() -> Dict[str, int]:
    all_props = await service.get_all_properties()
    return {"total_properties": len(all_props)}

# Tool 9: Calculate average rent
async def calculate_average_rent() -> Dict[str, float]:
    all_props = await service.get_all_properties()
    rents = [p.rent_amount for p in all_props if hasattr(p, "rent_amount") and isinstance(p.rent_amount, (int, float))]
    if not rents:
        return {"average_rent": 0.0}
    avg_rent = sum(rents) / len(rents)
    return {"average_rent": round(avg_rent, 2)}

# Tool 10: Count properties by bedroom count
async def count_properties_by_bedroom(bedroom_count: int) -> Dict[str, int]:
    all_props = await service.get_all_properties()
    count = sum(1 for p in all_props if p.number_of_bedrooms == bedroom_count)
    return {f"{bedroom_count}_bedroom_properties": count}



# Tool 11: Get last updated property
async def get_last_updated_property() -> dict:
    all_props = await service.get_all_properties()
    props_with_updated = [p for p in all_props if hasattr(p, "last_updated") and p.last_updated]
    if not props_with_updated:
        return {"message": "No update timestamps found."}
    latest = max(props_with_updated, key=lambda p: datetime.fromisoformat(p.last_updated))
    return {"last_updated_property": latest}



# Tool 12: List unavailable properties
async def list_unavailable_properties() -> list:
    all_props = await service.get_all_properties()
    return [p for p in all_props if hasattr(p, "is_available") and not p.is_available]
    
# Tool 13: City with most available properties
async def city_with_most_available_properties() -> dict:
    all_props = await service.get_all_properties()
    available_props = [p for p in all_props if getattr(p, "is_available", True)]
    city_counts = Counter(p.city for p in available_props if hasattr(p, "city"))
    if not city_counts:
        return {"message": "No available properties found."}
    top_city, count = city_counts.most_common(1)[0]
    return {"city": top_city, "available_count": count}

# Tool 14: Delete property by address
async def delete_property_by_address(property_address: str) -> Dict:
    all_props = await service.get_all_properties()
    target = next((p for p in all_props if p.address.lower() == property_address.lower()), None)
    if not target:
        return {"error": "Property not found"}
    result = await service.delete_property(target.id)
    return result

# Challenge 5: Multi-modal Landlord Tools
async def register_landlord(
    id: str,
    name: str,
    car_id: str,
    contact_number: str,
    email: str,
    address: str
) -> Landlord:
    landlord_data = {
        "id": id,
        "name": name,
        "car_id": car_id,
        "contact_number": contact_number,
        "email": email,
        "address": address
    }
    return await service.create_landlord(landlord_data)

async def get_all_landlords() -> List[Landlord]:
    return await service.get_all_landlords()

async def landlord_with_most_available_properties() -> dict:
    all_props = await service.get_all_properties()
    all_landlords = await service.get_all_landlords()
    
    available_props = [p for p in all_props if getattr(p, "is_available", True) and getattr(p, "landlord_id", None)]
    if not available_props:
        return {"message": "No available properties with landlords found."}
    
    landlord_counts = Counter(p.landlord_id for p in available_props)
    top_landlord_id, count = landlord_counts.most_common(1)[0]
    
    landlord = next((l for l in all_landlords if l.id == top_landlord_id), None)
    landlord_name = landlord.name if landlord else "Unknown"
    
    return {
        "landlord_name": landlord_name,
        "available_properties_count": count
    }

async def landlord_with_highest_total_rent() -> dict:
    all_props = await service.get_all_properties()
    all_landlords = await service.get_all_landlords()
    
    props_with_landlords = [p for p in all_props if getattr(p, "landlord_id", None) and hasattr(p, "rent_amount")]
    if not props_with_landlords:
        return {"message": "No properties with landlords found."}
    
    landlord_rents = {}
    for prop in props_with_landlords:
        if prop.landlord_id not in landlord_rents:
            landlord_rents[prop.landlord_id] = 0
        landlord_rents[prop.landlord_id] += prop.rent_amount
    
    top_landlord_id = max(landlord_rents, key=landlord_rents.get)
    total_rent = landlord_rents[top_landlord_id]
    
    landlord = next((l for l in all_landlords if l.id == top_landlord_id), None)
    landlord_name = landlord.name if landlord else "Unknown"
    
    return {
        "landlord_name": landlord_name,
        "total_rent": total_rent
    }

