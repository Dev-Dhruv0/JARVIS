import json
from pathlib import Path

MEMORY_FILE = Path(__file__).parent / "memory.json"

def load_memory():
    """Load saved memory from disk."""
    if not MEMORY_FILE.exists():
        return {}

    with open(MEMORY_FILE, "r", encoding="utf-8") as file:
        return json.load(file)

def save_memory(memory):
    """Save memory to disk."""
    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(memory, file, indent=4)

def remember(key, value):
    """Store a piece of information in memory."""
    memory = load_memory()
    memory[key] = value
    save_memory(memory)

def recall(key):
    """Retrieve a piece of information from memory."""
    memory = load_memory()
    return memory.get(key)


def forget(key):
    """Remove a piece of information from memory."""
    memory = load_memory()

    if key in memory:
        del memory[key]
        save_memory(memory)