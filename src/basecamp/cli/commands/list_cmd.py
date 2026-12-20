"""Handler for 'basecamp list' command."""

from basecamp.core.models import Role
from basecamp.ui import ui


def display_roles_list(roles_db: dict[str, Role], aliases: dict[str, str]) -> None:
    """Prints a formatted table (or structured JSON/TOON) of all registered roles."""
    if ui.is_toon:
        data = [
            {
                "role": r_key,
                "category": roles_db[r_key].category,
                "description": roles_db[r_key].description,
            }
            for r_key in sorted(roles_db.keys())
        ]
        ui.toon({"status": "ok", "count": len(data), "roles": data})
        return

    if ui.is_json:
        data = [
            {
                "role": r_key,
                "category": roles_db[r_key].category,
                "description": roles_db[r_key].description,
                "aliases": [a for a, target in aliases.items() if target == r_key],
            }
            for r_key in sorted(roles_db.keys())
        ]
        ui.json({"status": "ok", "count": len(data), "roles": data})
        return

    categories: dict[str, list[str]] = {}
    for r_key, role in roles_db.items():
        categories.setdefault(role.category, []).append(r_key)

    rows: list[list[str]] = []
    for cat in sorted(categories.keys()):
        for r_key in sorted(categories[cat]):
            role = roles_db[r_key]
            rows.append([ui.cyan(r_key), role.category, role.description])

    ui.table(
        headers=["ROLE", "CATEGORY", "DESCRIPTION"],
        rows=rows,
        title="Basecamp Roles Registry",
    )
    if not ui.is_agent:
        ui.info(
            f"Run '{ui.bold('basecamp info <role>')}' for packages, hooks, and starter files.\n",
            symbol="💡",
        )
