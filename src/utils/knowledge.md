# Knowledge Base: Utilities Module

## Purpose

The Utilities module (`src/utils/`) provides common helper functions and classes used across different parts of the Zalgo LLM Prototype application. This promotes code reuse and keeps core modules focused on their primary responsibilities.

## Components

1.  **`logging_config.py`**:
    *   Provides a `setup_logging()` function.
    *   Configures the Python standard `logging` framework based on settings from [`src/config/settings.py`](../config/settings.py) (e.g., `LOGGING_LEVEL`, `LOG_DIR`).
    *   Sets up handlers for logging to both the console (stdout) and a log file within the configured `LOG_DIR`.
    *   Uses a standard log format including timestamp, logger name, level, and message.
    *   **Usage:** Call `setup_logging()` once at the application's entry point. Other modules can then get their own logger instance using `logger = logging.getLogger(__name__)` and use standard logging methods (`logger.info()`, `logger.debug()`, etc.).

2.  **Other Potential Utilities (Examples):**
    *   `file_io.py`: Functions for reading/writing common file formats (JSON, YAML, text).
    *   `error_handling.py`: Custom exception classes or error handling helpers.
    *   `data_validation.py`: Functions or classes for validating input data structures (e.g., using Pydantic).

## Design Principles

*   **Generality:** Utilities should be broadly applicable within the project.
*   **Independence:** Utilities should have minimal dependencies on core application logic modules (though depending on `config` is common).
*   **Clarity:** Functions should be well-documented and perform a single, clear task.

## Related Concepts

*   Root Knowledge Base: [`knowledge.md`](../../knowledge.md)
*   Configuration: [`src/config/knowledge.md`](../config/knowledge.md) (Provides settings used by utilities like logging).
*   All other modules may potentially use functions from this module.