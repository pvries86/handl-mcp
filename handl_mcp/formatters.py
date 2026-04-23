from typing import Any


def format_ticket_line(ticket: dict[str, Any]) -> str:
    return " | ".join(
        [
            f"#{ticket.get('id', '?')}",
            ticket.get("title", "(no title)"),
            f"status: {ticket.get('status', '(no status)')}",
            f"priority: {ticket.get('priority', '(no priority)')}",
            f"requester: {ticket.get('requesterName', '(no requester)')}",
        ]
    )


def format_ticket_details(ticket: dict[str, Any]) -> str:
    lines = [
        f"ID: {ticket.get('id', '(unknown)')}",
        f"Title: {ticket.get('title', '(no title)')}",
        f"Status: {ticket.get('status', '(no status)')}",
        f"Priority: {ticket.get('priority', '(no priority)')}",
        f"Requester: {ticket.get('requesterName', '(no requester)')}",
        f"Requester Email: {ticket.get('requesterEmail', '')}",
        f"Assignee: {ticket.get('assigneeName', '')}",
        f"Due Date: {ticket.get('deadline', '')}",
        f"Created: {ticket.get('createdAt', '')}",
        f"Updated: {ticket.get('updatedAt', '')}",
        f"Description: {ticket.get('description', '')}",
    ]

    tags = ticket.get("tags") or []
    if tags:
        lines.append(f"Tags: {', '.join(tags)}")

    attachments = ticket.get("attachments") or []
    if attachments:
        lines.append(
            "Attachments: "
            + ", ".join(attachment.get("name") or attachment.get("url", "(attachment)") for attachment in attachments)
        )

    return "\n".join(lines)


def format_comment_line(comment: dict[str, Any]) -> str:
    scope = "internal" if comment.get("isInternal") else "public"
    return f"[{comment.get('createdAt', '')}] {comment.get('authorName', '(unknown author)')} ({scope}): {comment.get('content', '')}"


def format_user_line(user: dict[str, Any]) -> str:
    return f"{user.get('uid', '?')} | {user.get('displayName', '(no name)')} | {user.get('email', '(no email)')} | role: {user.get('role', '(no role)')}"


def format_requester_line(requester: dict[str, Any]) -> str:
    return f"{requester.get('requesterName', '(no name)')} | {requester.get('requesterEmail', '(no email)')}"


def format_api_token_line(token: dict[str, Any]) -> str:
    return f"{token.get('id', '?')} | {token.get('name', '(no name)')} | {token.get('tokenPrefix', '(no prefix)')} | created: {token.get('createdAt', '')} | last used: {token.get('lastUsedAt', '')}"


def format_attachment_line(attachment: dict[str, Any]) -> str:
    return f"{attachment.get('name', '(no name)')} | {attachment.get('url', '(no url)')} | {attachment.get('type', '(no type)')} | size: {attachment.get('size', 0)}"


def format_email_preview(preview: dict[str, Any]) -> str:
    parsed_email = preview.get("parsedEmail") or {}
    draft = preview.get("draft") or {}
    lines = [
        f"Subject: {parsed_email.get('subject', '')}",
        f"From: {parsed_email.get('from', '')}",
        f"Sent At: {parsed_email.get('sentAt', '')}",
        f"Parse Error: {preview.get('parseError') or parsed_email.get('parseError', '')}",
        f"Draft Title: {draft.get('title', '')}",
        f"Draft Requester: {draft.get('requesterName', '')}",
        f"Draft Requester Email: {draft.get('requesterEmail', '')}",
        f"Draft Description: {draft.get('description', '')}",
    ]

    attachment = preview.get("attachment")
    if attachment:
        lines.append(f"Attachment: {format_attachment_line(attachment)}")

    return "\n".join(lines)


def format_import_email_result(result: dict[str, Any]) -> str:
    sections = ["Ticket:", format_ticket_details(result.get("ticket") or {})]

    comment = result.get("comment")
    if comment:
        sections.extend(["Imported Comment:", format_comment_line(comment)])

    attachment = result.get("attachment")
    if attachment:
        sections.extend(["Imported Attachment:", format_attachment_line(attachment)])

    if result.get("parseError"):
        sections.append(f"Parse Error: {result['parseError']}")

    return "\n".join(sections)
