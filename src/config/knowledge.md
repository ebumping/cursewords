# Knowledge Base: Configuration Module

## Purpose

This module centralizes configuration settings for the Zalgo LLM Prototype. It allows for easy modification of parameters like file paths, logging levels, and choices between different implementations (e.g., placeholder vs. actual components) without hardcoding them throughout the application.

## Components (`settings.py`)

The `settings.py` file defines various configuration variables, typically loaded as constants. Examples include:

*   **General Settings:** `PROJECT_NAME`, `LOGGING_LEVEL`.
*   **File Paths:** `ROOT_DIR`, `DATA_DIR`, `LOG_DIR`, `MEMORY_FILE_PATH`. These are often derived using `os.path` for platform compatibility.
*   **Module Configurations:**
    *   `TOKENIZER_TYPE`: Specifies whether to use the `placeholder` tokenizer or potentially a future `custom_trained` one.
    *   `LLM_TYPE`: Specifies whether to use the `placeholder` LLM or integrate with a real one (`openai`, `local_hf`, etc.).
    *   `LLM_API_KEY`: Stores credentials needed for external LLM APIs (should ideally be loaded securely, e.g., from environment variables).
    *   `MEMORY_STORAGE_TYPE`: Determines if the memory manager uses `in_memory` storage or persists to a `file`.

## Loading Configuration

In this simple prototype, settings are defined directly in `settings.py`. In a more mature application, these would typically be loaded from:

*   Environment variables (using `os.getenv`).
*   `.env` files (using libraries like `python-dotenv`).
*   Configuration files (YAML, TOML, INI) (using libraries like `PyYAML`, `toml`, `configparser`).

This allows for different configurations in different environments (development, testing, production) without changing the code.

## Usage

Other modules should import the `settings` object to access configuration values:

```python
from src.config import settings

# Example usage
if settings.LLM_TYPE == "placeholder":
    # Use placeholder implementation
    pass
else:
    # Use real implementation with settings.LLM_API_KEY
    pass

log_file = os.path.join(settings.LOG_DIR, "app.log")
```

## Directory Structure

The module also ensures that necessary directories (like `data/` and `logs/`) exist upon initialization using `os.makedirs(..., exist_ok=True)`.

## Related Concepts

*   Root Knowledge Base: [`knowledge.md`](../../knowledge.md)
*   All other modules rely on this for configuration values.