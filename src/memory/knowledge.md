# Knowledge Base: Memory Manager Module

## Purpose

This module implements the concept of a persistent memory or knowledge base, often referred to as `wisdom.md` in the initial discussions (`grok.md`). It allows the system to store and retrieve information snippets ("memories") using the custom Zalgo patterns as keys or indices. This mechanism is intended to help the LLM maintain context over long interactions or across complex tasks like large codebase modifications.

## Core Concept

Instead of relying solely on the LLM's limited context window, the Memory Manager provides an external store. Information deemed important (e.g., previous user requests, key decisions, summaries of processed code sections) can be saved and associated with a specific Zalgo pattern that represents its type or topic (e.g., `\u032D` for a "memory reference", `\u032E` for a "category tag").

When the LLM needs to recall information related to a certain topic or context, the system can query the Memory Manager using the corresponding Zalgo pattern, retrieve relevant memories, and potentially inject them into the LLM's context (`process` method in [`src/llm_interface`](../llm_interface/knowledge.md)).

## Components (`memory_manager.py`)

*   **`MemoryManager` Class:**
    *   `__init__()`: Initializes the memory store (a `defaultdict(list)` in this prototype). Each key is a Zalgo pattern (combining character), and the value is a list of memory entries associated with that pattern.
    *   `store(memory_content, zalgo_pattern=None, zalgo_encoded_text=None)`: Adds a memory entry. It requires either the Zalgo pattern directly or Zalgo-encoded text from which the pattern can be inferred (uses helpers from [`src/zalgo_transformer`](../zalgo_transformer/knowledge.md)). Each memory entry includes the content, a timestamp, and the inferred semantic meaning of the pattern.
    *   `retrieve(zalgo_pattern, max_results=5)`: Fetches the most recent memories associated with a given Zalgo pattern.
    *   `retrieve_by_meaning(context, meaning, max_results=5)`: A convenience method to retrieve memories by specifying their semantic meaning (e.g., "memory reference") which is then mapped to the actual Zalgo pattern character.
    *   `get_all_patterns_in_use()`: Lists which Zalgo patterns currently have associated memories.
    *   `clear_memory(zalgo_pattern=None)`: Removes memories, either for a specific pattern or all memories.

## Implementation Details (Prototype)

*   **Storage:** Uses a simple Python dictionary (`defaultdict`) for in-memory storage. This means memory is lost when the application stops.
    *   *Real-world alternatives:* File storage (JSON, YAML), a dedicated database (like SQLite, PostgreSQL), or a vector database (like ChromaDB, FAISS) if semantic similarity search based on memory content embeddings is desired in addition to pattern-based retrieval.
*   **Indexing:** Uses the raw Zalgo combining character (e.g., `\u032D`) as the dictionary key.
*   **Retrieval:** Simple key lookup, returning the most recent entries based on timestamp.

## Workflow Integration

1.  **Storage:** After processing user input or generating a significant piece of information, the main pipeline might decide to store it. It determines the appropriate Zalgo pattern (e.g., based on context or LLM output analysis) and calls `manager.store()`.
2.  **Retrieval:** Before calling the LLM, the pipeline might identify relevant Zalgo patterns (e.g., from the current input, or based on the task) and call `manager.retrieve()` or `manager.retrieve_by_meaning()`.
3.  **Context Injection:** The retrieved memories are then formatted and potentially included in the `context` dictionary passed to the `llm.process()` method.

## Challenges and Future Enhancements

*   **Scalability:** The in-memory dictionary won't scale to large amounts of memory.
*   **Search:** Retrieval is currently exact-match based on the Zalgo pattern. Semantic search (finding memories with similar *content*, regardless of pattern) would require integrating vector embeddings.
*   **Memory Pruning/Summarization:** Strategies for managing memory size over very long interactions (e.g., removing old memories, summarizing related memories) are needed for practical applications.
*   **Pattern Extraction Robustness:** Relying on extracting patterns from arbitrary text in `store()` can be fragile. It's often better if the calling code explicitly provides the intended pattern key.

## Related Concepts

*   Root Knowledge Base: [`knowledge.md`](../../knowledge.md)
*   Zalgo Transformer: [`src/zalgo_transformer/knowledge.md`](../zalgo_transformer/knowledge.md) (Provides pattern definitions and helpers)
*   LLM Interface: [`src/llm_interface/knowledge.md`](../llm_interface/knowledge.md) (Consumes retrieved memories as context)