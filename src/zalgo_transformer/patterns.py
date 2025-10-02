# src/zalgo_transformer/patterns.py
"""
Defines the Zalgo encoding patterns and provides functions to manage them.

Unicode Combining Characters documentation:
https://en.wikipedia.org/wiki/Combining_character
List of characters: https://unicode.org/charts/PDF/U0300.pdf
"""

import unicodedata

# --- Pattern Definitions ---
# Using a selection of combining characters. Ensure these render reasonably
# across different environments if debugging the raw Zalgo text.
# Using distinct characters helps avoid ambiguity.

# Example patterns - these would need careful design and expansion
ZALGO_PATTERNS = {
    # Code-related patterns
    "code": {
        "getter": "\u0306",  # COMBINING BREVE
        "setter": "\u030C",  # COMBINING CARON
        "function": "\u0302", # COMBINING CIRCUMFLEX ACCENT
        "variable_local": "\u030A", # COMBINING RING ABOVE
        "class": "\u030B", # COMBINING DOUBLE ACUTE ACCENT
        "keyword": "\u0308", # COMBINING DIAERESIS
        # Add more as needed
    },
    # JSON-related patterns
    "json": {
        "key": "\u0306", # COMBINING BREVE (reused for simplicity in prototype)
        "string_value": "\u030C", # COMBINING CARON (reused)
        "number_value": "\u0302", # COMBINING CIRCUMFLEX ACCENT (reused)
        "boolean_value": "\u030A", # COMBINING RING ABOVE (reused)
        "null_value": "\u0308", # COMBINING DIAERESIS (reused)
        "object_start": "\u0315", # COMBINING COMMA ABOVE RIGHT (example)
        "array_start": "\u031B", # COMBINING HORN (example)
        # Add more as needed
    },
    # Memory-related patterns
    "memory": {
        "reference": "\u032D", # COMBINING CIRCUMFLEX ACCENT BELOW
        "category_tag": "\u032E", # COMBINING BREVE BELOW
        "timestamp_marker": "\u0327", # COMBINING CEDILLA
        # Add more as needed
    },
    # General text patterns (example)
    "text": {
        "emphasis": "\u0301", # COMBINING ACUTE ACCENT
        "strong_emphasis": "\u030B", # COMBINING DOUBLE ACUTE ACCENT
        "named_entity": "\u0332", # COMBINING LOW LINE
        # Add more as needed
    }
}

# --- Reverse Mapping for Decoding ---
# Create a flat map of all combining characters used to their semantic meaning
REVERSE_ZALGO_MAP = {}
for context, patterns in ZALGO_PATTERNS.items():
    for meaning, char in patterns.items():
        # Simple approach: last definition wins if chars are reused across contexts.
        # A more robust system might prefix meaning with context, e.g., "code_getter".
        # For this prototype, we assume decoding might be lossy if chars are reused
        # without additional context provided to the decoder.
        REVERSE_ZALGO_MAP[char] = f"{context}:{meaning}" # Store context for clarity

# --- Helper Functions ---

def get_pattern(context: str, meaning: str) -> str | None:
    """Retrieve the Zalgo character for a given context and meaning."""
    return ZALGO_PATTERNS.get(context, {}).get(meaning)

def get_meaning(zalgo_char: str) -> str | None:
    """Retrieve the semantic meaning of a Zalgo character."""
    # This simple lookup works if characters are unique or context is inferred
    return REVERSE_ZALGO_MAP.get(zalgo_char)

def is_zalgo_char(char: str) -> bool:
    """Check if a character is one of the combining characters used in our patterns."""
    return char in REVERSE_ZALGO_MAP

def strip_zalgo_chars(text: str) -> str:
    """Remove all known Zalgo combining characters from a string."""
    cleaned_chars = [char for char in text if not is_zalgo_char(char)]
    # Alternative using unicodedata normalization (might remove more than intended)
    # return ''.join(c for c in unicodedata.normalize('NFD', text)
    #                if unicodedata.category(c) != 'Mn' or not is_zalgo_char(c))
    return "".join(cleaned_chars)

def extract_zalgo_pattern(word: str) -> str | None:
    """
    Find the *first* known Zalgo combining character attached to a word.
    Assumes pattern is the first combining char following the base word.
    A more complex system might handle multiple/stacked characters.
    """
    base_word = ""
    pattern = None
    # Iterate through normalized form (decomposed)
    normalized_word = unicodedata.normalize('NFD', word)
    for i, char in enumerate(normalized_word):
        if unicodedata.category(char) != 'Mn': # Not a combining mark
            if pattern is None: # Still part of the base word
                 base_word += char
            # else: combining char was found, stop adding to base word
        elif is_zalgo_char(char) and pattern is None: # Found the first Zalgo pattern
            pattern = char
            # We could break here if we only care about the first pattern
        # else: ignore other combining marks or subsequent Zalgo patterns for simplicity
    return pattern

def get_base_word(word: str) -> str:
    """Extract the base word by stripping known Zalgo characters."""
    # Simple stripping might be sufficient for prototype
    return strip_zalgo_chars(word)
    # Or, more robustly using normalization:
    # normalized_word = unicodedata.normalize('NFD', word)
    # base_chars = [char for char in normalized_word if unicodedata.category(char) != 'Mn']
    # return unicodedata.normalize('NFC', "".join(base_chars))