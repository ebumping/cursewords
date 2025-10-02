# src/zalgo_transformer/zalgo_transformer.py
"""
Core module for encoding standard text into Zalgo-encoded text and decoding back.
"""

import re
import unicodedata
from . import patterns

class ZalgoTransformer:
    """
    Handles the encoding and decoding of text using predefined Zalgo patterns.
    """

    def __init__(self):
        """Initializes the transformer."""
        # In a more complex system, patterns might be loaded dynamically
        # from a file or database.
        self.patterns = patterns.ZALGO_PATTERNS
        # Use the correct name for the simple reverse map
        self.reverse_map = patterns.REVERSE_ZALGO_MAP

    def encode(self, text: str, context: str, mapping: dict[str, str]) -> str:
        """
        Encodes specific words in the text based on the provided mapping
        using Zalgo patterns defined for the given context.

        Args:
            text: The input standard text.
            context: The context ('text', 'code', 'json', etc.) to determine
                     which set of Zalgo patterns to use.
            mapping: A dictionary where keys are words/tokens in the text
                     to be encoded, and values are their semantic meanings
                     (e.g., {"important": "strong_emphasis", "MyClass": "class_definition"}).

        Returns:
            The text with specified words encoded with Zalgo characters.
        """
        encoded_text = text
        # Sort keys by length descending to match longer words first
        sorted_keys = sorted(mapping.keys(), key=len, reverse=True)

        context_patterns = self.patterns.get(context, {})

        for word in sorted_keys:
            meaning = mapping[word]
            # Use the simple get_pattern for single characters
            pattern_char = patterns.get_pattern(context, meaning)

            if pattern_char:
                # Use regex to find the word. REMOVED word boundaries (\b)
                try:
                    # Escape the word to handle special regex characters
                    escaped_word = re.escape(word)
                    # Apply the replacement (Removed \b anchors)
                    encoded_text = re.sub(rf"{escaped_word}", word + pattern_char, encoded_text)
                except Exception as e:
                    print(f"Error applying regex for word '{word}': {e}")
            # else:
                # print(f"Warning: No pattern found for context='{context}', meaning='{meaning}'")

        return encoded_text

    def decode(self, zalgo_text: str) -> str:
        """
        Decodes Zalgo-encoded text back to standard human-readable text
        by stripping the known Zalgo combining characters based on REVERSE_ZALGO_MAP.

        Args:
            zalgo_text: The text containing Zalgo characters.

        Returns:
            The text with Zalgo characters removed.
        """
        # Use the simple stripping function based on the REVERSE_ZALGO_MAP keys
        return patterns.strip_zalgo_chars(zalgo_text)

    def extract_encoded_info(self, zalgo_text: str) -> list:
        """
        Identifies words/tokens in the text that have Zalgo encoding (single char)
        and returns their base form and the associated pattern/meaning.
        Uses simple whitespace splitting. Acknowledges limitations for structured data.

        Args:
            zalgo_text: The text containing Zalgo characters.

        Returns:
            A list of tuples, where each tuple contains:
            (original_token, base_word, [(pattern_char, meaning)])
        """
        encoded_info = []
        # Simple whitespace-based tokenization (reverted)
        words = zalgo_text.split()

        for word in words:
            # Use the simple extraction function for single characters
            pattern_char = patterns.extract_zalgo_pattern(word)
            if pattern_char:
                # Attempt to get a base word using the simple function
                base_word = patterns.get_base_word(word)
                meaning = patterns.get_meaning(pattern_char)
                # Format output to match expected structure [(pattern, meaning)]
                encoded_info.append((word, base_word, [(pattern_char, meaning)] if meaning else []))

        return encoded_info

# Example Usage (for testing)
# if __name__ == "__main__":
#     transformer = ZalgoTransformer()

#     # --- Encoding Example ---
#     text = "This is important text."
#     mapping = {"important": "strong_emphasis"}
#     encoded = transformer.encode(text, "text", mapping)
#     print(f"Input: {text}")
#     print(f"Encoded: {encoded}")

#     # --- Decoding Example ---
#     decoded = transformer.decode(encoded)
#     print(f"Decoded: {decoded}")

#     # --- Info Extraction Example ---
#     info = transformer.extract_encoded_info(encoded)
#     print(f"Extracted Info: {info}")

#     # Example with multiple patterns
#     mult_encoded = "complex" + patterns.get_pattern_sequence("text", "strong_emphasis") + patterns.get_pattern_sequence("text", "emphasis")
#     print(f"Multi-encoded: {mult_encoded}")
#     info_multi = transformer.extract_encoded_info(mult_encoded)
#     print(f"Extracted Multi Info: {info_multi}")

#     # Example with code
#     code = "class MyClass:\n  def my_func(self, var):\n    return var"
#     code_mapping = {
#         "MyClass": "class_definition",
#         "def": "keyword",
#         "my_func": "function_definition",
#         "self": "variable_local",
#         "var": "variable_local",
#         "return": "keyword"
#     }
#     encoded_code = transformer.encode(code, "code", code_mapping)
#     print(f"\nInput Code:\n{code}")
#     print(f"Encoded Code:\n{encoded_code}")
#     decoded_code = transformer.decode(encoded_code)
#     print(f"Decoded Code:\n{decoded_code}")
#     info_code = transformer.extract_encoded_info(encoded_code)
#     print(f"Extracted Code Info: {info_code}")