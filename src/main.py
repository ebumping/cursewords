# src/main.py
"""
Main entry point for the Zalgo LLM Prototype application.
Sets up logging, initializes the pipeline, and handles basic command-line interaction.
"""

import argparse
import logging
import json # For parsing potential dict mapping from CLI

# Import necessary components from the project structure
from src.utils import setup_logging
from src.pipeline import ZalgoLLMPipeline
from src.config import settings # To potentially display some config info

# Setup logging as the first step
setup_logging()
logger = logging.getLogger(__name__)


def main():
    """Main execution function."""
    parser = argparse.ArgumentParser(description=f"{settings.PROJECT_NAME} - Command Line Interface")

    parser.add_argument(
        "-i", "--input",
        type=str,
        required=True,
        help="The input text to process."
    )
    parser.add_argument(
        "-c", "--context",
        type=str,
        default="text",
        choices=["text", "code", "json", "memory"],
        help="The context type for processing (determines Zalgo patterns)."
    )
    parser.add_argument(
        "-m", "--mapping",
        type=str,
        default=None,
        help="Optional JSON string representing the encoding mapping dictionary "
             "(e.g., '{\"word\":\"meaning\", \"getUser\":\"getter\"}')."
    )
    parser.add_argument(
        "--no-memory",
        action="store_false", # Default is True (retrieve_memories=True)
        dest="retrieve_memories",
        help="Disable memory retrieval during processing."
    )

    args = parser.parse_args()

    logger.info(f"Starting {settings.PROJECT_NAME}...")
    logger.info(f"Input Text: {args.input}")
    logger.info(f"Context Type: {args.context}")
    logger.info(f"Retrieve Memories: {args.retrieve_memories}")

    # Parse the mapping argument if provided
    encoding_mapping = None
    if args.mapping:
        try:
            encoding_mapping = json.loads(args.mapping)
            if not isinstance(encoding_mapping, dict):
                raise ValueError("Mapping must be a JSON object (dictionary).")
            logger.info(f"Encoding Mapping: {encoding_mapping}")
        except json.JSONDecodeError:
            logger.error(f"Invalid JSON format for mapping: {args.mapping}")
            print("Error: Invalid JSON format provided for --mapping argument.")
            return
        except ValueError as e:
             logger.error(f"Invalid mapping format: {e}")
             print(f"Error: {e}")
             return


    # Initialize the pipeline
    try:
        pipeline = ZalgoLLMPipeline()
    except Exception as e:
        logger.exception("Failed to initialize the pipeline.")
        print(f"Fatal Error: Could not initialize the pipeline - {e}")
        return

    # Process the input
    try:
        result = pipeline.process(
            text=args.input,
            context_type=args.context,
            encoding_mapping=encoding_mapping,
            retrieve_memories=args.retrieve_memories
        )

        print("\n--- Output ---")
        print(result)
        print("--------------")

    except NotImplementedError as e:
         logger.error(f"Functionality not implemented: {e}")
         print(f"\nError: Required functionality ('{e}') is not implemented in this prototype.")
         print("Please check configuration or implement the missing component (e.g., non-placeholder Tokenizer/LLM).")
    except Exception as e:
        logger.exception("An error occurred during pipeline processing.")
        print(f"\nAn unexpected error occurred: {e}")

    logger.info(f"{settings.PROJECT_NAME} finished.")


if __name__ == "__main__":
    main()
```

```tool_code
<write_file>
<path>src/__init__.py</path>
<content># src/__init__.py
# This file makes 'src' a Python package.
# You can optionally add imports here if needed for convenience,
# but often it's left empty or used for package-level initialization.