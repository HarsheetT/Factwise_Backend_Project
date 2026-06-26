from dataclasses import dataclass, asdict
from datetime import datetime

@dataclass
class User:
    name: str
    email: str
    password_hash: str
    id: str = None
    created_at: str = None

    def __post_init__(self):
        """Automatically generates an ID and timestamp if they aren't provided."""
        import uuid
        if not self.id:
            self.id = str(uuid.uuid4())
        if not self.created_at:
            self.created_at = datetime.utcnow().isoformat()

    def to_dict(self):
        """Converts the User object into a dictionary so it can be saved as JSON."""
        return asdict(self)