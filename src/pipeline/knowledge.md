# Knowledge Base: Core Pipeline Module

## Purpose

This module (`src/pipeline/`) contains the `ZalgoLLMPipeline` class, which acts as the central orchestrator for the entire Zalgo LLM process. It integrates all the other core components (Transformer, Tokenizer, LLM Interface, Memory Manager) to handle an end-to-end request.

## Components (`core_pipeline.py`)

*   **`ZalgoLLMPipeline` Class:**
    *   `__init__()`: Initializes instances of `ZalgoTransformer`, `MemoryManager`, `BaseTokenizer` (or placeholder), and `BaseLLM` (or placeholder). It uses settings from [`src/config`](../config/knowledge.md) to determine which implementations to load (though only placeholders are used in this prototype).
    *   `_initialize_memory()`, `_initialize_tokenizer()`, `_initialize_llm()`: Helper methods to load the appropriate components based on configuration. (Currently default to placeholders or in-memory).
    *   `process(text, context_type, encoding_mapping=None, retrieve_memories=True)`: The main method that executes the pipeline steps:
        1.  **Encode Input (Optional):** If an `encoding_mapping` is provided, uses the `ZalgoTransformer` to encode specified words in the input `text` based on the `context_type`.
        2.  **Retrieve Memories (Optional):** If `retrieve_memories` is True, it attempts to find Zalgo patterns in the (potentially encoded) input text. For any patterns found, it queries the `MemoryManager` and retrieves associated memories. These are added to a `llm_context` dictionary. (The retrieval logic here is basic).
        3.  **Tokenize:** Uses the configured `tokenizer` to convert the Zalgo-encoded text into tokens.
        4.  **Process with LLM:** Calls the `llm.process()` method, passing the tokens and the retrieved `llm_context`.
        5.  **Detokenize:** Uses the `tokenizer` to convert the LLM's output tokens back into a Zalgo-encoded string.
        6.  **Store Memory (Optional):** Includes example logic to check if the LLM's output contains a memory-related Zalgo pattern. If so, it decodes the output and stores it in the `MemoryManager`. (This logic would need refinement).
        7.  **Decode Output:** Uses the `ZalgoTransformer` to decode the Zalgo-encoded string back into standard, human-readable text for the final output.

## Workflow

The `ZalgoLLMPipeline.process` method defines the standard operational flow of the system. An application entry point (like `main.py`) would typically instantiate this pipeline and call its `process` method with user input and appropriate context information.

## Key Considerations

*   **Component Integration:** This module highlights how the different parts of the system connect and the order of operations.
*   **Flexibility:** The use of initialization methods allows swapping implementations (e.g., placeholder vs. real tokenizer) based on configuration.
*   **Context Handling:** The `context_type` parameter is crucial for selecting the correct Zalgo patterns during encoding. The `llm_context` dictionary demonstrates how retrieved memories or other contextual information can be passed to the LLM.
*   **Error Handling:** Production-level code would require more robust error handling within the pipeline steps.
*   **Sophistication:** The logic for when to encode input, retrieve memories, and store output memories is currently basic and rule-based. A more advanced system might use the LLM itself or other models to make these decisions dynamically.

## Related Concepts

*   Root Knowledge Base: [`knowledge.md`](../../knowledge.md)
*   All core modules ([`src/zalgo_transformer`](../zalgo_transformer/knowledge.md), [`src/tokenizer`](../tokenizer/knowledge.md), [`src/llm_interface`](../llm_interface/knowledge.md), [`src/memory`](../memory/knowledge.md)) are integrated here.
*   Configuration: [`src/config/knowledge.md`](../config/knowledge.md) (Used to initialize components).
*   Utilities: [`src/utils/knowledge.md`](../utils/knowledge.md) (Logging is used here).