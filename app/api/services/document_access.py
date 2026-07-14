import json
from pathlib import Path
from typing import Any


DOCUMENT_ACCESS_LEVELS = ("all", "collaborateur", "directeur")
ROLE_ACCESS_LEVELS = {
    "admin": {"all", "collaborateur", "directeur"},
    "directeur": {"all", "collaborateur", "directeur"},
    "collaborateur": {"all", "collaborateur"},
}


def normalize_access_level(level: Any) -> str:
    if not level:
        return "all"

    value = str(level).strip().lower()
    return value if value in DOCUMENT_ACCESS_LEVELS else "all"


def get_allowed_levels_for_role(role_name: str | None) -> set[str]:
    if not role_name:
        return {"all"}

    return ROLE_ACCESS_LEVELS.get(role_name.lower(), {"all"})


def can_access_document(role_name: str | None, access_level: Any) -> bool:
    normalized_level = normalize_access_level(access_level)
    return normalized_level in get_allowed_levels_for_role(role_name)


def get_document_access_level(path: Path) -> str:
    metadata_path = path.with_name(f"{path.stem}.meta.json")

    if not metadata_path.exists():
        return "all"

    try:
        with metadata_path.open("r", encoding="utf-8") as handle:
            payload = json.load(handle)
    except (json.JSONDecodeError, OSError):
        return "all"

    return normalize_access_level(payload.get("access_level"))


def save_document_access_level(path: Path, access_level: Any) -> None:
    metadata_path = path.with_name(f"{path.stem}.meta.json")
    payload = {
        "access_level": normalize_access_level(access_level),
    }

    with metadata_path.open("w", encoding="utf-8") as handle:
        json.dump(payload, handle, ensure_ascii=False, indent=2)


def get_visible_documents(documents: list[dict[str, Any]], role_name: str | None) -> list[dict[str, Any]]:
    allowed_levels = get_allowed_levels_for_role(role_name)

    return [
        document
        for document in documents
        if normalize_access_level(document.get("access_level") or document.get("level")) in allowed_levels
    ]


def get_access_level_filter(role_name: str | None) -> dict[str, Any]:
    allowed_levels = sorted(get_allowed_levels_for_role(role_name))
    return {"access_level": {"$in": allowed_levels}}
