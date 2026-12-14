
from pydantic import BaseModel, Field


class StudyNote(BaseModel):
    topic: str = Field(
        description="The topic name"
    )

    definition: str = Field(
        description="A clear definition"
    )

    key_points: list[str] = Field(
        description="Important points about the topic"
    )

    example: str = Field(
        description="A practical example"
    )

    difficulty: str = Field(
        description="Beginner, Intermediate, or Advanced"
    )
