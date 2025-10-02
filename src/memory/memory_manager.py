# src/memory/memory_manager.py
"""
Manages the storage and retrieval of memories indexed by Zalgo patterns.
Simulates the 'wisdom.md' concept for persistent context or knowledge.
"""

from collections import defaultdict
from typing import List, Dict, Any, Optional
import datetime
import unicodedata # Needed for pattern extraction

# Import pattern checking function from the transformer module
# This creates a dependency, which is reasonable here as memory keys ARE patterns.
from src.zalgo_transformer import patterns

class MemoryManager:
    """
    Stores and retrieves information snippets (memories) associated with
    specific Zalgo patterns.

    In this prototype, memory is stored in a simple in-memory dictionary.
    A real system might use a file, database, or vector store.
    """

    def __init__(self):
        """Initializes the memory storage."""
        # Using defaultdict for convenience: {zalgo_pattern: [memory1, memory2, ...]}
        # Memories themselves could be strings, dicts, or more complex objects.
        self._memory_store: Dict[str, List[Dict[str, Any]]] = defaultdict(list)

    def store(self, memory_content: Any, zalgo_pattern: Optional[str] = None, zalgo_encoded_text: Optional[str] = None):
        """
        Stores a memory item, associating it with a Zalgo pattern.

        Either `zalgo_pattern` must be provided directly, or `zalgo_encoded_text`
        can be provided, from which the *first* relevant Zalgo pattern will be
        extracted and used as the key.

        Args:
            memory_content: The information to store (e.g., text snippet, structured data).
            zalgo_pattern: The specific Zalgo combining character to use as the key.
            zalgo_encoded_text: Text containing Zalgo encoding, from which the key pattern
                                can be extracted if `zalgo_pattern` is not given.

        Raises:
            ValueError: If neither zalgo_pattern nor sufficient zalgo_encoded_text
                        is provided to determine a key.
        """
        key_pattern = zalgo_pattern

        if not key_pattern and zalgo_encoded_text:
            # Attempt to extract the first pattern from the text
            # Simple approach: check the first word, or the whole text if no spaces
            target_text = zalgo_encoded_text.split(maxsplit=1)[0] if ' ' in zalgo_encoded_text else zalgo_encoded_text
            extracted = patterns.extract_zalgo_pattern(target_text)
            if extracted:
                key_pattern = extracted
            else:
                 # Fallback: Maybe the pattern is attached later? Scan whole text.
                 # This is inefficient; ideally the caller knows the key pattern.
                 normalized_text = unicodedata.normalize('NFD', zalgo_encoded_text)
                 for char in normalized_text:
                     if patterns.is_zalgo_char(char):
                         key_pattern = char
                         break

        if not key_pattern or not patterns.is_zalgo_char(key_pattern):
            raise ValueError("Could not determine a valid Zalgo pattern key for storing memory.")

        memory_entry = {
            "content": memory_content,
            "timestamp": datetime.datetime.now().isoformat(),
            "pattern_meaning": patterns.get_meaning(key_pattern) # Store semantic meaning too
        }
        self._memory_store[key_pattern].append(memory_entry)
        print(f"Memory stored under pattern '{key_pattern}' ({patterns.get_meaning(key_pattern)}): {memory_content}")

    def retrieve(self, zalgo_pattern: str, max_results: int = 5) -> List[Dict[str, Any]]:
        """
        Retrieves memories associated with a specific Zalgo pattern.

        Args:
            zalgo_pattern: The Zalgo combining character used as the key.
            max_results: The maximum number of memories to return (most recent first).

        Returns:
            A list of memory entries (dictionaries), sorted by timestamp descending.
            Returns an empty list if the pattern is not found or has no memories.
        """
        if not patterns.is_zalgo_char(zalgo_pattern):
            print(f"Warning: '{zalgo_pattern}' is not a recognized Zalgo pattern for retrieval.")
            return []

        memories = self._memory_store.get(zalgo_pattern, [])
        # Return most recent first
        return sorted(memories, key=lambda x: x["timestamp"], reverse=True)[:max_results]

    def retrieve_by_meaning(self, context: str, meaning: str, max_results: int = 5) -> List[Dict[str, Any]]:
        """
        Retrieves memories by specifying the context and semantic meaning,
        which is then mapped to the corresponding Zalgo pattern.

        Args:
            context: The context ('code', 'json', 'memory', etc.).
            meaning: The semantic meaning ('getter', 'key', 'reference', etc.).
            max_results: The maximum number of memories to return.

        Returns:
            A list of memory entries, or an empty list if the meaning/pattern
            is not found.
        """
        pattern = patterns.get_pattern(context, meaning)
        if pattern:
            return self.retrieve(pattern, max_results)
        else:
            print(f"Warning: No pattern found for context='{context}', meaning='{meaning}'")
            return []

    def get_all_patterns_in_use(self) -> List[str]:
        """Returns a list of Zalgo patterns currently used as keys in memory."""
        return list(self._memory_store.keys())

    def clear_memory(self, zalgo_pattern: Optional[str] = None):
        """
        Clears memories. If a pattern is specified, clears only memories
        for that pattern. Otherwise, clears all memories.

        Args:
            zalgo_pattern: The optional Zalgo pattern key to clear.
        """
        if zalgo_pattern:
            if zalgo_pattern in self._memory_store:
                del self._memory_store[zalgo_pattern]
                print(f"Memory cleared for pattern '{zalgo_pattern}'.")
            else:
                print(f"No memory found for pattern '{zalgo_pattern}'.")
        else:
            self._memory_store.clear()
            print("All memory cleared.")


# Example Usage (for testing)
if __name__ == "__main__":
    manager = MemoryManager()

    # Define some patterns using context/meaning
    mem_ref_pattern = patterns.get_pattern("memory", "reference")
    mem_cat_pattern = patterns.get_pattern("memory", "category_tag")
    code_getter_pattern = patterns.get_pattern("code", "getter")

    if not mem_ref_pattern or not mem_cat_pattern or not code_getter_pattern:
         print("Error: Required patterns not found for example.")
    else:
        # Store memories using explicit patterns
        manager.store("User asked about project goals.", zalgo_pattern=mem_ref_pattern)
        manager.store("Discussion related to UI design.", zalgo_pattern=mem_cat_pattern)
        manager.store({"topic": "UI", "sentiment": "positive"}, zalgo_pattern=mem_cat_pattern)

        # Store memory by extracting pattern from text
        zalgo_text_example = f"Remember this key point{mem_ref_pattern}"
        manager.store("Key point about deadlines.", zalgo_encoded_text=zalgo_text_example)

        # Store code-related memory
        manager.store("Function 'getUser' needs refactoring.", zalgo_pattern=code_getter_pattern)


        # Retrieve memories
        print("\n--- Retrieving Memories ---")
        ref_memories = manager.retrieve(mem_ref_pattern)
        print(f"Memories for pattern '{mem_ref_pattern}' ({patterns.get_meaning(mem_ref_pattern)}):")
        for mem in ref_memories:
            print(f"  - {mem['content']} (at {mem['timestamp']})")

        cat_memories = manager.retrieve_by_meaning("memory", "category_tag", max_results=1)
        print(f"\nLatest Memory for category_tag:")
        for mem in cat_memories:
            print(f"  - {mem['content']} (at {mem['timestamp']})")

        getter_memories = manager.retrieve(code_getter_pattern)
        print(f"\nMemories for pattern '{code_getter_pattern}' ({patterns.get_meaning(code_getter_pattern)}):")
        for mem in getter_memories:
             print(f"  - {mem['content']} (at {mem['timestamp']})")

        print(f"\nPatterns in use: {manager.get_all_patterns_in_use()}")

        # Clear specific memory
        manager.clear_memory(code_getter_pattern)
        print(f"Patterns in use after clearing one: {manager.get_all_patterns_in_use()}")

        # Clear all
        manager.clear_memory()
        print(f"Patterns in use after clearing all: {manager.get_all_patterns_in_use()}")

```

```tool_code
<write_file>
<path>src/memory/__init__.py</path>
<content># src/memory/__init__.py
from .memory_manager import MemoryManager