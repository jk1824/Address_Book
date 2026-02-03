from pydantic import BaseModel, Field
from typing import Optional

class AddressCreate(BaseModel):
    # Latitude and longitude are mandatory
    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)

    # Optional address details
    name: Optional[str] = None
    street: Optional[str] = None
    city: Optional[str] = None


class AddressResponse(AddressCreate):
    id: int

    class Config:
        from_attributes = True
