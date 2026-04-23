from pathlib import Path
from typing import Literal

from pydantic import BaseModel

# These Literal types become dropdown-like choices in many MCP clients.
TicketStatus = Literal["new", "open", "in_progress", "waiting", "resolved", "closed"]
TicketFilter = Literal["all", "assigned", "archived", "created", "new", "open", "in_progress", "waiting", "resolved", "closed"]
TicketPriority = Literal["low", "medium", "high", "critical"]
UserRole = Literal["admin", "agent", "user"]
CommentSourceType = Literal["manual", "email_import"]


class AttachmentInput(BaseModel):
    """Attachment shape expected by the Handl API."""

    name: str
    url: str
    type: str
    size: float | int
    createdAt: str | None = None


class UploadInput(BaseModel):
    """Local file path used by upload-style tools."""

    file_path: Path


def dump_attachments(attachments: list[AttachmentInput] | None) -> list[dict]:
    """Convert Pydantic models into plain dictionaries for the API request body."""
    return [attachment.model_dump(exclude_none=True) for attachment in attachments or []]
