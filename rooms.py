# rooms.py

from monsters import MONSTERS
from items import ITEMS

class Room:
    def __init__(
        self,
        id,
        name,
        short_desc,
        long_desc,
        exits=None,
        items=None,
        locked_exits=None,
        monsters=None,
        coords=None
    ):
        self.id = id
        self.name = name
        self.short_desc = short_desc
        self.long_desc = long_desc
        self.exits = exits or {}
        self.items = items or []
        self.locked_exits = locked_exits or {}
        self.monsters = monsters or []
        self.coords = coords or (0, 0, 0, "default")

    def to_dict(self):
        return {
            "items": self.items,
            "locked_exits": self.locked_exits,
            "monsters": [MONSTERS[m].to_dict() for m in self.monsters],
            "coords": self.coords,
        }

    def load_from_dict(self, data):
        self.items = data.get("items", [])
        self.locked_exits = data.get("locked_exits", {})

        # Load coordinates
        self.coords = tuple(data.get("coords", self.coords))

        # Load monsters
        monster_data = data.get("monsters", [])
        self.monsters = []
        for mdata in monster_data:
            mid = mdata["id"]
            if mid in MONSTERS:
                MONSTERS[mid].load_from_dict(mdata)
                self.monsters.append(mid)

