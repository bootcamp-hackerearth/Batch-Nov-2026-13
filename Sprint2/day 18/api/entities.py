from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class Trainee:
    id: int
    name: str
    status: str = "active"
    created_at: datetime = field(default_factory=datetime.now)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "status": self.status,
            "created_at": self.created_at.isoformat()
        }
