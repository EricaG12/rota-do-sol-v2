from typing import Literal
from pydantic import BaseModel, Field, field_validator


class ContentInput(BaseModel):
    name: str = Field(min_length=2, max_length=100)

    category: Literal[
        'Praias',
        'Atrativos',
        'Gastronomia',
        'Hospedagem',
        'Eventos',
        'Surfe'
    ]

    district: Literal[
        'Itaúna',
        'Centro',
        'Jaconé',
        'Bacaxá',
        'Litoral',
        'Toda a cidade'
    ]

    description: str = Field(min_length=2, max_length=2000)
    address: str = Field(min_length=2, max_length=200)
    status: Literal['published', 'pending'] = 'pending'

    @field_validator('name', 'description', 'address', mode='before')
    @classmethod
    def trim(cls, value):
        return value.strip() if isinstance(value, str) else value