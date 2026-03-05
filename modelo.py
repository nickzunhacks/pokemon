from pydantic import BaseModel

class Pokemon(BaseModel):
    
    id: int
    name: str
    attack: int
    life: int = 100
    type: str


