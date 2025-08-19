from datetime import datetime
from pydantic import BaseModel, Field


class TaskParam(BaseModel):
    """Pydantic model for task parameters with datetime field."""
    
    task_id: str = Field(..., description="Unique task identifier")
    task_name: str = Field(..., description="Name of the task")
    description: str = Field(default="", description="Task description")
    scheduled_at: datetime = Field(..., description="Scheduled execution time")
    priority: int = Field(default=1, ge=1, le=10, description="Task priority (1-10)")
    metadata: dict = Field(default_factory=dict, description="Additional task metadata")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }