# src/config/settings.py
"""
Central configuration settings for the Zalgo LLM prototype.
In a real application, this might load from environment variables,
.env files, or a configuration file (YAML, TOML).
"""

import os

# --- General Settings ---
PROJECT_NAME = "Zalgo LLM Prototype"
LOGGING_LEVEL = "INFO" # e.g., DEBUG, INFO, WARNING, ERROR

# --- File Paths ---
# Assuming the script runs from the root directory or paths are adjusted accordingly
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_DIR = os.path.join(ROOT_DIR, "data")
LOG_DIR = os.path.join(ROOT_DIR, "logs")
# Example: Path to where a memory file might be saved (if not in-memory)
MEMORY_FILE_PATH = os.path.join(DATA_DIR, "memory_store.json")

# --- Module Configurations ---

# Zalgo Transformer settings (if any needed beyond patterns.py)
# e.g., MAX_ZALGO_PER_WORD = 1

# Tokenizer settings
# e.g., TOKENIZER_MODEL_PATH = os.path.join(DATA_DIR, "zalgo_tokenizer_model")
# Options: "placeholder", "simple_regex", "custom_trained"
TOKENIZER_TYPE = "simple_regex" # Default to the new basic implementation

# LLM Interface settings
# e.g., LLM_MODEL_NAME = "gpt-4-turbo-preview"
# e.g., LLM_API_KEY = os.getenv("OPENAI_API_KEY", "YOUR_API_KEY_HERE") # Load from env var
# Options: "placeholder", "functional_placeholder", "openai", "anthropic", "local_hf"
LLM_TYPE = "functional_placeholder" # Default to the new functional placeholder
LLM_API_KEY = "PLACEHOLDER_API_KEY"

# Memory Manager settings
MEMORY_STORAGE_TYPE = "in_memory" # or "file"
# MAX_RETRIEVED_MEMORIES = 5 (already a param in retrieve, but could be default here)


# --- Ensure necessary directories exist ---
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)

# --- Print loaded settings (optional, for debugging) ---
if __name__ == "__main__":
    print(f"Project Name: {PROJECT_NAME}")
    print(f"Root Directory: {ROOT_DIR}")
    print(f"Data Directory: {DATA_DIR}")
    print(f"Log Directory: {LOG_DIR}")
    print(f"Tokenizer Type: {TOKENIZER_TYPE}")
    print(f"LLM Type: {LLM_TYPE}")
    print(f"Memory Storage: {MEMORY_STORAGE_TYPE}")
    print(f"Memory File Path: {MEMORY_FILE_PATH}")