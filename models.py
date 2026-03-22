from pydantic import BaseModel
from typing import Dict, Any, List, Optional


class Issue(BaseModel):
    id: str
    type: Optional[str] = None
    state: Optional[str] = None
    severity: Optional[int] = None
    text: Optional[str] = None
    suggestion: Optional[str] = None
    entity: Optional[str] = None
    entityLabel: Optional[str] = None
    fqdn: Optional[str] = None
    availabilityZone: Optional[str] = None
    metricNames: Optional[List[str]] = None
    customPayloads: Optional[Dict[str, Any]] = None


class InstanaEvent(BaseModel):
    issue: Issue