
from pydantic import BaseModel, Field, field_validator


class Goal(BaseModel):
    name: str
    description: str
    progress: int = Field(ge=0, le=100)
    status: str

    @field_validator("name", "description")
    @classmethod
    def validate_not_empty(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Value cannot be empty")

        return value
