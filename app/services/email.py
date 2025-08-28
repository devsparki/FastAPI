from typing import Optional
import logging

logger = logging.getLogger(__name__)

async def send_issue_created_email(to_email: str, project: str, issue_title: str) -> None:
    # In production, integrate with SES/Mailgun/etc.
    logger.info("Email sent to %s: [%s] %s", to_email, project, issue_title)
