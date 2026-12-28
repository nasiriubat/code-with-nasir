def rename_file(name: str, new_name: str) -> str:
    """Give a file a name that says what is in it."""
    source, target = inside(name), inside(new_name)
    if target.exists():
        return "That name is already taken."
    source.rename(target)
    return f"renamed {name} to {new_name}"
