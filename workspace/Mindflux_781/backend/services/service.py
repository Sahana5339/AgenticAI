from typing import List
from fastapi import HTTPException
from models.data_models import Property, Landlord
from repos.repo import Repo
from datetime import datetime

class Service:
    def __init__(self, repo: Repo):
        self.repo = repo

    async def create_property(self, property: Property):
        await self.repo.init_db()
        if isinstance(property, dict):
            property = Property(**property)
        existing = await self.repo.get(property.id)
        if existing:
            raise HTTPException(status_code=409, detail="Property already exists")
        await self.repo.insert(property)
        return property

    async def get_all_properties(self) -> List[Property]:
        await self.repo.init_db()
        return await self.repo.list()

    async def update_property(self, property_id: str, property: Property) -> Property:
        await self.repo.init_db()
        if isinstance(property, dict):
            property = Property(**property)
        property.id = property_id
        updated = await self.repo.update(property)
        if not updated:
            raise HTTPException(status_code=404, detail="Property not found to update")
        return property

    async def delete_property(self, property_id: str):
        await self.repo.init_db()
        deleted_count = await self.repo.delete(property_id)
        if deleted_count == 0:
            raise HTTPException(status_code=404, detail="Property not found to delete")
        return {"message": f"Property with id {property_id} deleted successfully"}

    async def update_properties(self, property_id: str, property: Property) -> Property:
        await self.repo.init_db()
        if isinstance(property, dict):
            property = Property(**property)
        property.id = property_id
        property.last_updated = datetime.utcnow().isoformat()
        updated = await self.repo.update(property)
        if not updated:
            raise HTTPException(status_code=404, detail="Property not found to update")
        return property

    # Landlord operations for Challenge 5
    async def create_landlord(self, landlord: Landlord):
        await self.repo.init_db()
        if isinstance(landlord, dict):
            landlord = Landlord(**landlord)
        existing = await self.repo.get_landlord(landlord.id)
        if existing:
            raise HTTPException(status_code=409, detail="Landlord already exists")
        await self.repo.insert_landlord(landlord)
        return landlord

    async def get_all_landlords(self) -> List[Landlord]:
        await self.repo.init_db()
        return await self.repo.list_landlords()

