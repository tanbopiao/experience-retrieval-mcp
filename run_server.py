#!/usr/bin/env python3
"""Start the experience-retrieval-mcp server (stdio transport)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from exp_mcp.server import run  # noqa: E402

if __name__ == "__main__":
    run()
