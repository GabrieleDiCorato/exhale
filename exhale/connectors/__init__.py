"""LLM connection factory for Exhale.

Provides factory pattern for creating LLM connections based on model type.
Supports Gemini and OpenRouter models.
"""

from exhale.connectors.llm_connection_factory import LlmConnectionFactory as LlmConnectionFactory

__all__ = ["LlmConnectionFactory"]
