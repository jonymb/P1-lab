from dataclasses import dataclass, field
from datetime import datetime
import uuid

from events.category_events import (
    CategoryCreated,
    CategoryUpdated,
    CategoryActivated,
    CategoryDeactivated,
)


@dataclass
class Category:
    name: str
    description: str = ""
    is_active: bool = True
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    events: list = field(default_factory=list, init=False)

    def __post_init__(self):
        self.validate()
        self.events.append(CategoryCreated(category_id=self.id, timestamp=datetime.utcnow()))

    def validate(self):
        if not self.name or not isinstance(self.name, str):
            raise ValueError("Nome da categoria é obrigatório e deve ser uma string.")

    def update(self, name: str = None, description: str = None):
        updated_fields = {}
        if name is not None and name != self.name:
            self.name = name
            updated_fields["name"] = name
        if description is not None and description != self.description:
            self.description = description
            updated_fields["description"] = description

        if updated_fields:
            self.events.append(
                CategoryUpdated(
                    category_id=self.id,
                    timestamp=datetime.utcnow(),
                    updated_fields=updated_fields,
                )
            )

    def activate(self):
        if not self.is_active:
            self.is_active = True
            self.events.append(CategoryActivated(category_id=self.id, timestamp=datetime.utcnow()))

    def deactivate(self):
        if self.is_active:
            self.is_active = False
            self.events.append(CategoryDeactivated(category_id=self.id, timestamp=datetime.utcnow()))

    def to_dict(self) -> dict:
        return {
            "class_name": self.__class__.__name__,
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "is_active": self.is_active,
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            id=data.get("id", str(uuid.uuid4())),
            name=data["name"],
            description=data.get("description", ""),
            is_active=data.get("is_active", True),
        )
