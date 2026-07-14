from pathlib import Path

from app.api.routes.documents import _get_visible_documents


def test_collaborator_can_only_see_collaborator_documents(tmp_path):
    documents = [
        {"filename": "public.pdf", "level": "all"},
        {"filename": "internal.pdf", "level": "collaborateur"},
        {"filename": "restricted.pdf", "level": "directeur"},
    ]

    visible = _get_visible_documents(documents, "collaborateur")

    assert [item["filename"] for item in visible] == ["public.pdf", "internal.pdf"]


def test_admin_can_see_all_documents(tmp_path):
    documents = [
        {"filename": "public.pdf", "level": "all"},
        {"filename": "internal.pdf", "level": "collaborateur"},
        {"filename": "restricted.pdf", "level": "directeur"},
    ]

    visible = _get_visible_documents(documents, "admin")

    assert [item["filename"] for item in visible] == ["public.pdf", "internal.pdf", "restricted.pdf"]
