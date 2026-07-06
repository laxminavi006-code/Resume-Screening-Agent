"""
utils.py

Utility helper functions.
"""

import os


def ensure_directory(path):

    if not os.path.exists(path):

        os.makedirs(path)


def percentage(value):

    return f"{round(value,2)}%"


def safe_join(items):

    if not items:

        return "None"

    return ", ".join(items)


def recommendation(score):

    if score >= 85:
        return "Hire Immediately"

    elif score >= 70:
        return "Shortlist"

    elif score >= 55:
        return "Consider"

    return "Reject"