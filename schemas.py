from pydantic import BaseModel
from typing import List

class DischargeSummary(BaseModel):
    principal_diagnosis: List[str]
    pending_results: List[str]
    review_flags: List[str]
