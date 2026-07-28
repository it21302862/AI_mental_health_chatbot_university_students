"""
Extracts useful user profile information
from user messages.
"""

import re


class ProfileExtractor:

    def extract(self, text: str):

        profile = {}

        text_lower = text.lower()

        # -------------------------
        # Name
        # -------------------------

        patterns = [
            r"my name is ([A-Za-z]+(?:\s[A-Za-z]+){0,2})",
            r"call me ([A-Za-z]+(?:\s[A-Za-z]+){0,2})"
        ]

        for pattern in patterns:

            match = re.search(pattern, text_lower)

            if match:

                value = match.group(1).strip()

                if len(value.split()) <= 3:

                    profile["name"] = value.title()

        # -------------------------
        # Degree
        # -------------------------

        degrees = [
            "software engineering",
            "computer science",
            "information technology",
            "data science",
            "medicine",
            "engineering",
            "business"
        ]

        for degree in degrees:

            if degree in text_lower:

                profile["degree"] = degree.title()

        # -------------------------
        # Academic Year
        # -------------------------

        years = [
            "first year",
            "second year",
            "third year",
            "fourth year",
            "final year"
        ]

        for year in years:

            if year in text_lower:

                profile["year"] = year.title()

        # -------------------------
        # Stressors
        # -------------------------

        stressors = [
            "exam",
            "assignment",
            "presentation",
            "deadline",
            "relationship",
            "family",
            "financial"
        ]

        found = []

        for stressor in stressors:

            if stressor in text_lower:

                found.append(stressor)

        if found:

            profile["stressors"] = found

        return profile