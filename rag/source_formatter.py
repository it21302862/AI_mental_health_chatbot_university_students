"""
source_formatter.py

Formats retrieved document sources.
"""

import os


class SourceFormatter:

    @staticmethod
    def format(documents):

        if not documents:
            return "No sources found."

        sources = []
        seen = set()

        for doc in documents:

            source = doc.metadata.get("source", "Unknown")
            page = doc.metadata.get("page", 0)

            filename = os.path.basename(source)

            text = f"{filename} (Page {page + 1})"

            if text not in seen:
                seen.add(text)
                sources.append(text)

        return "\n".join(sources)