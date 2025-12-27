from schemas import Change


def apply_changes(content: str, changes: list[Change]) -> str:
    """Apply a list of changes to content."""
    result = content
    for change in changes:
        if change.insertedText == "":
            # Deletion
            result = result[:change.from_] + result[change.to:]
        else:
            # Insertion
            result = result[:change.from_] + change.insertedText + result[change.to:]
    
    return result