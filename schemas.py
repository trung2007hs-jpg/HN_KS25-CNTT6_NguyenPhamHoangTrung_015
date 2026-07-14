from pydantic import BaseModel, Field
from typing import Optional, Any

class APIResponse(BaseModel):
    statusCode: int
    error: Optional[str] = None
    message: str
    data: Optional[Any] = None
    
class EditAssset(BaseModel):
    asset_name: str
    asset_type: str
    assigned_to: str
    status: str