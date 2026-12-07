"""Validate interactive HTML topics: python scripts/validate_topic_html.py Topic.html [...]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from acumen_core.html_topic_check import main
sys.exit(main())
