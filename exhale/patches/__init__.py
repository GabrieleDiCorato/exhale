"""Patches for Google ADK components.

Contains runtime patches for ADK framework behavior.
"""

from exhale.patches.parallel_agent_patch import patch_parallel_agent as patch_parallel_agent

__all__ = ["patch_parallel_agent"]
