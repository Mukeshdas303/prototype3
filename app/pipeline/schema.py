from typing import List, Optional, Literal
from pydantic import BaseModel


class Step(BaseModel):
    action: Literal["open", "fill", "click", "submit"]
    selector: Optional[str] = None
    value: Optional[str] = None
    url: Optional[str] = None


class Scenario(BaseModel):
    steps: List[Step]
