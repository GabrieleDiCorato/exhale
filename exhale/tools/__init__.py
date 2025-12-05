"""
Exhale Agent Tools

This module exports all FunctionTools used by the Exhale agents.

Tools:
    rag_tool: Retrieves stress management interventions from the knowledge base
    run_sentiment_analysis: Analyzes user emotional state (hybrid LLM + embeddings)
    flag_for_human_review: Flags responses requiring crisis intervention
    get_draft_for_validation: Retrieves draft response for safety validation
"""

from exhale.tools.rag_tool import rag_tool as rag_tool
from exhale.tools.sentiment_tool import run_sentiment_analysis as run_sentiment_analysis
from exhale.tools.safety_tool import flag_for_human_review as flag_for_human_review
from exhale.tools.validation_tool import get_draft_for_validation as get_draft_for_validation

__all__ = [
    "rag_tool",
    "run_sentiment_analysis",
    "flag_for_human_review",
    "get_draft_for_validation",
]
