# world/loader.py

import json
from pathlib import Path

from rooms import Room


def load_all_regions():
    """
    Loads all region JSON files and converts their room
    definitions into Room objects.

    Returns:
        dict: { room_id: Room }
    """

    world = {}

    regions_path = Path(__file__).parent / "regions"

    # Find every region folder
    for region_folder in regions_path.iterdir():

        if not region_folder.is_dir():
            continue

        rooms_file = region_folder / "rooms.json"

        if not rooms_file.exists():
            continue

        # Read region data
        with open(rooms_file, "r", encoding="utf-8") as file:
            region_data = json.load(file)

        # Build Room objects
        region_rooms = region_data.get("rooms", {})

        for room_id, data in region_rooms.items():

            if room_id in world:
                raise ValueError(
                    f"Duplicate room ID detected: '{room_id}'"
                )

            room = Room(
                id=room_id,
                name=data["name"],
                short_desc=data["short_desc"],
                long_desc=data["long_desc"],
                exits=data.get("exits", {}),
                items=data.get("items", []),
                locked_exits=data.get("locked_exits", {}),
                monsters=data.get("monsters", []),
                coords=data.get("coords")
            )

            world[room_id] = room

    return world
