from typing import Optional
from pydantic import BaseModel, Field

class WorkoutCreate(BaseModel):  # Part 3: create input schema
    title: str = Field(..., min_length=3, max_length=50, description="3-50 chars")
    duration_min: int = Field(..., ge=5, le=300, description="5-300 minutes")
    description: Optional[str] = Field(None, max_length=300, description="Optional notes")

class WorkoutUpdate(BaseModel):  # Part 3: update input schema
    title: str = Field(..., min_length=3, max_length=50, description="3-50 chars")
    duration_min: Optional[int] = Field(None, ge=5, le=300, description="5-300 minutes")
    description: Optional[str] = Field(None, max_length=300, description="Optional notes")

class WorkoutOut(BaseModel):  # Part 3/5: output schema with archived
    id: int
    title: str
    duration_min: int
    description: Optional[str] = None
    archived: bool = False
