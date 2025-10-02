# src/zalgo_transformer/__init__.py
from .zalgo_transformer import ZalgoTransformer

# Ensure all necessary functions and constants from patterns are exported
from .patterns import (
    ZALGO_PATTERNS,
    REVERSE_ZALGO_MAP,
    get_pattern,
    get_meaning,
    is_zalgo_char,
    strip_zalgo_chars,
    extract_zalgo_pattern,
    get_base_word
)