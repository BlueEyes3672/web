"""Load expert rules from JSON (data only)."""

import json
import logging
from pathlib import Path

import config

logger = logging.getLogger(__name__)


class RuleLoader:
    """Reads rulebase/rules.json into plain Python dicts."""

    def __init__(self, rules_path: Path | None = None) -> None:
        """Optionally override the rules file path."""
        self._rules_path = rules_path or config.RULES_JSON

    def load(self) -> list[dict]:
        """Load and validate the rule list."""
        try:
            with self._rules_path.open(encoding="utf-8") as handle:
                rules = json.load(handle)
        except FileNotFoundError as error:
            logger.error("Rules file missing: %s", self._rules_path)
            raise FileNotFoundError(f"Không tìm thấy rule base: {self._rules_path}") from error
        except json.JSONDecodeError as error:
            logger.error("Invalid rules JSON: %s", error)
            raise ValueError("Rule base JSON không hợp lệ.") from error

        if not isinstance(rules, list):
            raise ValueError("Rule base phải là một danh sách luật.")

        return rules
