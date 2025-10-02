# src/pipeline/core_pipeline.py
"""
Defines the main processing pipeline that integrates the different modules
of the Zalgo LLM prototype.
"""

import logging
from typing import Dict, Any, Optional

from src.config import settings
from src.zalgo_transformer import ZalgoTransformer
from src.tokenizer import BaseTokenizer, PlaceholderTokenizer # Import base and placeholder
from src.llm_interface import BaseLLM, PlaceholderLLM       # Import base and placeholder
from src.memory import MemoryManager
# Import pattern helpers if needed for logic here
from src.zalgo_transformer import patterns

logger = logging.getLogger(__name__)

class ZalgoLLMPipeline:
    """
    Orchestrates the end-to-end processing flow using Zalgo encoding.
    """

    def __init__(self):
        """Initializes all components of the pipeline."""
        logger.info("Initializing Zalgo LLM Pipeline...")

        self.transformer = ZalgoTransformer()
        self.memory_manager = self._initialize_memory()
        self.tokenizer = self._initialize_tokenizer()
        self.llm = self._initialize_llm()

        logger.info(f"Pipeline initialized with Tokenizer: {settings.TOKENIZER_TYPE}, LLM: {settings.LLM_TYPE}, Memory: {settings.MEMORY_STORAGE_TYPE}")

    def _initialize_memory(self) -> MemoryManager:
        """Initializes the memory manager based on settings."""
        # Add logic here if supporting different storage types (e.g., file)
        if settings.MEMORY_STORAGE_TYPE == "file":
            logger.warning("File-based memory storage not fully implemented in prototype. Using in-memory.")
            # Example:
            # try:
            #     # Load from file if exists
            #     return MemoryManager.load_from_file(settings.MEMORY_FILE_PATH)
            # except FileNotFoundError:
            #     return MemoryManager()
            return MemoryManager() # Fallback to in-memory for now
        else: # Default to in-memory
            return MemoryManager()

    def _initialize_tokenizer(self) -> BaseTokenizer:
        """Initializes the tokenizer based on settings."""
        if settings.TOKENIZER_TYPE == "custom_trained":
             logger.error("Custom trained tokenizer loading not implemented in prototype.")
             raise NotImplementedError("Custom tokenizer loading needs implementation.")
             # Example:
             # return CustomTrainedTokenizer.from_pretrained(settings.TOKENIZER_MODEL_PATH)
        else: # Default to placeholder
            logger.warning("Using PlaceholderTokenizer.")
            return PlaceholderTokenizer()

    def _initialize_llm(self) -> BaseLLM:
        """Initializes the LLM interface based on settings."""
        if settings.LLM_TYPE == "openai":
             logger.error("OpenAI LLM integration not implemented in prototype.")
             raise NotImplementedError("OpenAI LLM integration needs implementation.")
             # Example:
             # from .integrations.openai_llm import OpenAILLM # Assumes implementation exists
             # return OpenAILLM(api_key=settings.LLM_API_KEY)
        # Add elif blocks for other LLM types (anthropic, local_hf, etc.)
        else: # Default to placeholder
            logger.warning("Using PlaceholderLLM.")
            return PlaceholderLLM()

    def process(self, text: str, context_type: str, encoding_mapping: Optional[Dict[str, str]] = None, retrieve_memories: bool = True) -> str:
        """
        Runs the input text through the full Zalgo LLM pipeline.

        Args:
            text: The raw input text (human-readable).
            context_type: The context ('code', 'json', 'memory', 'text') used for
                          determining Zalgo patterns during encoding and potentially
                          for memory retrieval meaning mapping.
            encoding_mapping: Optional dictionary mapping words in the input `text`
                              to their semantic meaning for Zalgo encoding
                              (e.g., {"getUser": "getter"}). If None, no specific
                              encoding is applied initially.
            retrieve_memories: If True, attempts to retrieve relevant memories
                               based on patterns found in the input or context.

        Returns:
            The final output text (human-readable).
        """
        logger.info(f"Processing input text (context: {context_type})...")
        logger.debug(f"Input Text: {text}")
        if encoding_mapping:
             logger.debug(f"Encoding Mapping: {encoding_mapping}")

        # 1. Encode Input (Optional)
        zalgo_input = text
        if encoding_mapping:
            zalgo_input = self.transformer.encode(text, context_type, encoding_mapping)
            logger.debug(f"Encoded Input: {zalgo_input}")

        # 2. Retrieve Relevant Memories (Optional)
        llm_context = {}
        if retrieve_memories:
            # Simple strategy: Look for known memory patterns in the *encoded* input
            # A more robust strategy would involve semantic search or explicit cues.
            patterns_in_input = set()
            normalized_input = unicodedata.normalize('NFD', zalgo_input)
            for char in normalized_input:
                 if patterns.is_zalgo_char(char):
                      patterns_in_input.add(char)

            if patterns_in_input:
                logger.info(f"Found potential memory patterns in input: {patterns_in_input}")
                retrieved = []
                for pattern in patterns_in_input:
                    # Retrieve memories associated with this pattern
                    mems = self.memory_manager.retrieve(pattern, max_results=2) # Limit retrieved memories
                    if mems:
                        retrieved.extend(mems)
                if retrieved:
                     # Simple context injection: just list the content
                     llm_context["retrieved_memories"] = [m["content"] for m in retrieved]
                     logger.info(f"Injecting {len(retrieved)} memories into LLM context.")
                     logger.debug(f"Memory Context: {llm_context['retrieved_memories']}")

        # 3. Tokenize
        tokens = self.tokenizer.tokenize(zalgo_input)
        logger.debug(f"Tokenized Input: {tokens}")

        # 4. Process with LLM
        logger.info("Sending data to LLM...")
        output_tokens = self.llm.process(tokens, context=llm_context if llm_context else None)
        logger.info("Received response from LLM.")
        logger.debug(f"Output Tokens: {output_tokens}")

        # 5. Detokenize
        zalgo_output = self.tokenizer.detokenize(output_tokens)
        logger.debug(f"Detokenized Output (Zalgo): {zalgo_output}")

        # 6. Store Memory (Optional - based on output analysis)
        # Example: Store the LLM output if it contains a specific memory pattern
        # This logic would be more sophisticated in a real system.
        output_pattern = patterns.extract_zalgo_pattern(zalgo_output)
        if output_pattern and patterns.get_meaning(output_pattern).startswith("memory:"):
             base_output_for_memory = self.transformer.decode(zalgo_output) # Store decoded version
             logger.info(f"Storing LLM output based on detected pattern: {output_pattern}")
             self.memory_manager.store(base_output_for_memory, zalgo_pattern=output_pattern)

        # 7. Decode Output
        final_output = self.transformer.decode(zalgo_output)
        logger.debug(f"Decoded Output (Final): {final_output}")
        logger.info("Processing complete.")

        return final_output

# Example Usage (for testing - requires running from root usually)
if __name__ == "__main__":
    from src.utils import setup_logging
    setup_logging() # Configure logging first

    pipeline = ZalgoLLMPipeline()

    # --- Example 1: Simple text processing ---
    input1 = "This is an important message."
    # Simulate identifying 'important' for emphasis encoding
    mapping1 = {"important": "emphasis"}
    output1 = pipeline.process(input1, context_type="text", encoding_mapping=mapping1, retrieve_memories=False)
    print("\n--- Example 1 Output ---")
    print(output1) # Expected: "This is an important message. [Processed]" (Placeholder LLM/Tokenizer)

    # --- Example 2: Code processing with memory ---
    # Store a related memory first
    getter_pattern = patterns.get_pattern("code", "getter")
    if getter_pattern:
         pipeline.memory_manager.store("Refactor needed for performance", zalgo_pattern=getter_pattern)

    input2 = "def getUser(): pass" # Input code
    # Simulate identifying 'def' as keyword and 'getUser' as getter
    mapping2 = {"def": "keyword", "getUser": "getter"}
    output2 = pipeline.process(input2, context_type="code", encoding_mapping=mapping2, retrieve_memories=True)
    print("\n--- Example 2 Output ---")
    print(output2) # Expected: Placeholder output, but logs should show memory retrieval attempt

    # --- Example 3: Storing memory based on output ---
    # Assume LLM generates text with a memory reference pattern
    # (We manually craft this since PlaceholderLLM doesn't do it)
    pipeline.llm.process = lambda tokens, context: tokens + [f"Response{patterns.get_pattern('memory', 'reference')}"] # Override placeholder

    input3 = "Summarize the meeting."
    output3 = pipeline.process(input3, context_type="memory", retrieve_memories=False) # Don't retrieve, just process and store
    print("\n--- Example 3 Output ---")
    print(output3) # Expected: "Summarize the meeting. Response [Processed]"
    # Check if memory was stored
    ref_pattern = patterns.get_pattern('memory', 'reference')
    if ref_pattern:
        mems = pipeline.memory_manager.retrieve(ref_pattern)
        print("\nMemories stored under reference pattern:")
        print(mems)

```

```tool_code
<write_file>
<path>src/pipeline/__init__.py</path>
<content># src/pipeline/__init__.py
from .core_pipeline import ZalgoLLMPipeline