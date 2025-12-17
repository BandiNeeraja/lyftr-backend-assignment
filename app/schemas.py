from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
import re

E164_REGEX = r"^\+[1-9]\d{1,14}$"

class WebhookMessage(BaseModel):
    message_id: str = Field(..., min_length=1)
    from_msisdn: str = Field(..., alias="from", pattern=E164_REGEX)
    to_msisdn: str = Field(..., alias="to", pattern=E164_REGEX)
    ts: datetime
    text: Optional[str] = Field(None, max_length=4096)

class MessageOut(BaseModel):
    message_id: str
    from_msisdn: str
    to_msisdn: str
    ts: str
    text: Optional[str]
