import aiosqlite
from typing import List, Optional
from models.data_models import Property, Landlord
from constants import DB_NAME, TABLE_NAME, LANDLORD_TABLE_NAME

class Repo:
    def __init__(self, db_path: str = DB_NAME):
        self.db_path = db_path

    async def init_db(self):
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(f"""
                CREATE TABLE IF NOT EXISTS {LANDLORD_TABLE_NAME} (
                    id TEXT PRIMARY KEY,
                    name TEXT,
                    car_id TEXT,
                    contact_number TEXT,
                    email TEXT,
                    address TEXT,
                    last_updated TEXT
                )
            """)
            await db.execute(f"""
                CREATE TABLE IF NOT EXISTS {TABLE_NAME} (
                    id TEXT PRIMARY KEY,
                    address TEXT,
                    city TEXT,
                    state TEXT,
                    zip_code TEXT,
                    rent_amount REAL,
                    number_of_bedrooms INTEGER,
                    number_of_bathrooms REAL,
                    is_available BOOLEAN,
                    landlord_id TEXT,
                    last_updated TEXT,
                    FOREIGN KEY (landlord_id) REFERENCES {LANDLORD_TABLE_NAME} (id)
                )
            """)
            await db.commit()

    async def insert(self, property: Property):
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(f"""
                INSERT INTO {TABLE_NAME}
                (id, address, city, state, zip_code, rent_amount, number_of_bedrooms, number_of_bathrooms, is_available, landlord_id, last_updated)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                property.id,
                property.address,
                property.city,
                property.state,
                property.zip_code,
                property.rent_amount,
                property.number_of_bedrooms,
                property.number_of_bathrooms,
                property.is_available,
                property.landlord_id,
                property.last_updated
            ))
            await db.commit()

    async def get(self, property_id: str) -> Optional[Property]:
        query = f"""
            SELECT id, address, city, state, zip_code, rent_amount,
                   number_of_bedrooms, number_of_bathrooms, is_available, landlord_id, last_updated
            FROM {TABLE_NAME} WHERE id = ?
        """
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(query, (property_id,))
            row = await cursor.fetchone()
            if row:
                return Property(
                    id=row[0],
                    address=row[1],
                    city=row[2],
                    state=row[3],
                    zip_code=row[4],
                    rent_amount=row[5],
                    number_of_bedrooms=row[6],
                    number_of_bathrooms=row[7],
                    is_available=bool(row[8]),
                    landlord_id=row[9],
                    last_updated=row[10]
                )
            return None

    async def list(self) -> List[Property]:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(f"""
                SELECT id, address, city, state, zip_code, rent_amount,
                       number_of_bedrooms, number_of_bathrooms, is_available, landlord_id, last_updated
                FROM {TABLE_NAME}
            """)
            rows = await cursor.fetchall()
            return [
                Property(
                    id=row[0],
                    address=row[1],
                    city=row[2],
                    state=row[3],
                    zip_code=row[4],
                    rent_amount=row[5],
                    number_of_bedrooms=row[6],
                    number_of_bathrooms=row[7],
                    is_available=bool(row[8]),
                    landlord_id=row[9],
                    last_updated=row[10]
                )
                for row in rows
            ]

    async def delete(self, property_id: str) -> int:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(f"DELETE FROM {TABLE_NAME} WHERE id = ?", (property_id,))
            await db.commit()
            return cursor.rowcount

    async def update(self, property: Property) -> bool:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(f"""
                UPDATE {TABLE_NAME}
                SET address = ?, city = ?, state = ?, zip_code = ?, rent_amount = ?,
                    number_of_bedrooms = ?, number_of_bathrooms = ?, is_available = ?, landlord_id = ?, last_updated = ?
                WHERE id = ?
            """, (
                property.address,
                property.city,
                property.state,
                property.zip_code,
                property.rent_amount,
                property.number_of_bedrooms,
                property.number_of_bathrooms,
                property.is_available,
                property.landlord_id,
                property.last_updated,
                property.id
            ))
            await db.commit()
            return cursor.rowcount > 0

    # Landlord operations
    async def insert_landlord(self, landlord: Landlord):
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(f"""
                INSERT INTO {LANDLORD_TABLE_NAME}
                (id, name, car_id, contact_number, email, address, last_updated)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                landlord.id,
                landlord.name,
                landlord.car_id,
                landlord.contact_number,
                landlord.email,
                landlord.address,
                landlord.last_updated
            ))
            await db.commit()

    async def get_landlord(self, landlord_id: str) -> Optional[Landlord]:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(f"""
                SELECT id, name, car_id, contact_number, email, address, last_updated
                FROM {LANDLORD_TABLE_NAME} WHERE id = ?
            """, (landlord_id,))
            row = await cursor.fetchone()
            if row:
                return Landlord(
                    id=row[0],
                    name=row[1],
                    car_id=row[2],
                    contact_number=row[3],
                    email=row[4],
                    address=row[5],
                    last_updated=row[6]
                )
            return None

    async def list_landlords(self) -> List[Landlord]:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(f"""
                SELECT id, name, car_id, contact_number, email, address, last_updated
                FROM {LANDLORD_TABLE_NAME}
            """)
            rows = await cursor.fetchall()
            return [
                Landlord(
                    id=row[0],
                    name=row[1],
                    car_id=row[2],
                    contact_number=row[3],
                    email=row[4],
                    address=row[5],
                    last_updated=row[6]
                )
                for row in rows
            ]