from fastapi import APIRouter, status
from typing import List
from models.data_models import Property
from services.service import Service
from repos.repo import Repo
from constants import DB_NAME

router = APIRouter()
repo = Repo(DB_NAME)
service = Service(repo)

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_property(property: Property):
    """Create a new property record"""
    return await service.create_property(property)

@router.put("/{property_id}", status_code=status.HTTP_200_OK)
async def update_property(property_id: str, property: Property):
    """Update an existing property record"""
    return await service.update_property(property_id, property)

@router.delete("/{property_id}", status_code=status.HTTP_200_OK)
async def delete_property(property_id: str):
    """Delete a property record"""
    return await service.delete_property(property_id)

@router.get("/", response_model=List[Property])
async def get_all_properties():
    """Retrieve all properties"""
    return await service.get_all_properties()
