from pydantic import BaseModel
from typing import List

class DigitInput(BaseModel):
    pixels: List[float]  # 64 values if using sklearn's digits dataset
