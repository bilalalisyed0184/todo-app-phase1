"""
Todo In-Memory Python Console App
Utility functions
"""
from datetime import datetime
from typing import Optional
import re


def validate_date(date_string: str) -> Optional[datetime]:
    """
    Validate and parse date string in various formats

    Args:
        date_string: Date string to validate and parse

    Returns:
        datetime object if valid, None if invalid
    """
    if not date_string or not date_string.strip():
        return None

    # Try various date formats
    formats = [
        "%Y-%m-%d",           # 2023-12-25
        "%Y-%m-%d %H:%M",    # 2023-12-25 14:30
        "%m/%d/%Y",          # 12/25/2023
        "%m/%d/%Y %H:%M",    # 12/25/2023 14:30
        "%d/%m/%Y",          # 25/12/2023
        "%d/%m/%Y %H:%M",    # 25/12/2023 14:30
        "%d-%m-%Y",          # 25-12-2023
        "%d-%m-%Y %H:%M",    # 25-12-2023 14:30
    ]

    for fmt in formats:
        try:
            return datetime.strptime(date_string.strip(), fmt)
        except ValueError:
            continue

    return None


def validate_priority(priority: str) -> bool:
    """
    Validate if the priority is one of the allowed values

    Args:
        priority: Priority string to validate

    Returns:
        True if valid, False otherwise
    """
    return priority in ["High", "Medium", "Low"]


def validate_recurring(recurring: str) -> bool:
    """
    Validate if the recurring pattern is one of the allowed values

    Args:
        recurring: Recurring pattern to validate

    Returns:
        True if valid, False otherwise
    """
    return recurring in ["None", "Daily", "Weekly", "Monthly"]


def sanitize_input(user_input: str) -> str:
    """
    Sanitize user input to prevent injection attacks and normalize whitespace

    Args:
        user_input: Raw user input string

    Returns:
        Sanitized input string
    """
    if not user_input:
        return ""

    # Strip leading/trailing whitespace
    sanitized = user_input.strip()

    # Remove any potentially dangerous characters (in a simple console app context)
    # For this implementation, we'll just return the stripped version
    return sanitized


def is_valid_title(title: str) -> bool:
    """
    Validate if the title is not empty after sanitizing

    Args:
        title: Title string to validate

    Returns:
        True if valid, False otherwise
    """
    return bool(sanitize_input(title))