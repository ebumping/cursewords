# Knowledge Base: Zalgo Transformer Module

## Purpose

This module is responsible for the core mechanism of the Zalgo LLM concept: translating between standard, human-readable text and an internal representation where specific words or tokens are augmented with Unicode combining characters (Zalgo text) to encode additional information.

## Components

1.  **`patterns.py`**:
    *   Defines the mapping between semantic meanings (e.g., "getter function", "JSON key", "memory reference") and the specific Unicode combining characters used to represent them.
    *   Organizes patterns by `context` (e.g., `code`, `json`, `memory`) to allow context-specific encoding.
    *   Provides helper functions (`get_pattern`, `get_meaning`, `is_zalgo_char`, `strip_zalgo_chars`) for accessing and manipulating these patterns.
    *   Includes a `REVERSE_ZALGO_MAP` for decoding purposes. *Note: Character reuse across contexts makes simple reverse mapping potentially ambiguous without external context.*

2.  **`zalgo_transformer.py`**:
    *   Contains the `ZalgoTransformer` class.
    *   `encode(text, context, mapping)`: Takes standard text, a context, and a dictionary mapping words to their semantic meanings. It iterates through the text, finds the specified words, retrieves the appropriate Zalgo character based on context and meaning from `patterns.py`, and appends it to the word. Uses regex for basic whole-word matching.
    *   `decode(zalgo_text)`: Takes Zalgo-encoded text and strips out the known combining characters defined in `patterns.py`, returning standard text. This is used to present final output to the user.
    *   `extract_encoded_info(zalgo_text)`: Analyzes Zalgo-encoded text to identify encoded words, their base form, and the inferred meaning based on the detected Zalgo character. Useful for debugging or analysis.

## Workflow Integration

1.  **Encoding:** Before text is sent to the LLM (or potentially the custom tokenizer), the main pipeline identifies relevant words/tokens and their intended semantic meanings based on the task context (e.g., parsing code identifies function names, parsing JSON identifies keys/values). It calls `transformer.encode()` with the text, context, and this mapping.
2.  **Decoding:** After the LLM generates a response (which is assumed to be in Zalgo-encoded form if it learned the patterns), the pipeline calls `transformer.decode()` on the response before presenting it to the user.

## Key Considerations

*   **Pattern Selection:** Choosing distinct, non-interfering combining characters is important. The current prototype uses a small, illustrative set.
*   **Encoding Robustness:** The current regex-based encoding is basic. For code, Abstract Syntax Tree (AST) parsing would be more robust. For JSON, parsing the structure first is necessary. For natural language, NLP tokenization and tagging are needed.
*   **Decoding Ambiguity:** If the same Zalgo character is used for different meanings in different contexts, the simple `decode` function might not be able to perfectly reconstruct the original intent without additional context. The `extract_encoded_info` function attempts to mitigate this by returning the inferred meaning string which includes the context (e.g., "code:getter").
*   **Normalization:** Unicode normalization (`NFC`, `NFD`) is important when dealing with combining characters. The implementation uses `NFD` internally in some places to reliably identify combining marks.

## Related Concepts

*   Root Knowledge Base: [`knowledge.md`](../../knowledge.md)
*   Custom Tokenizer: [`src/tokenizer/knowledge.md`](../tokenizer/knowledge.md) (Needs to handle the output of this transformer)