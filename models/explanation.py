"""Build human-readable explanation of fired rules."""

from models.laptop import Laptop
from models.working_memory import WorkingMemory


class ExplanationFacility:
    """Turns fired rules and facts into View-friendly explanation data."""

    def build(
        self,
        working_memory: WorkingMemory,
        fired_rules: list[dict],
        recommended: Laptop | None,
        confidence: float,
    ) -> dict:
        """Return reasons, fired rule summaries, and CF for templates."""
        reasons = [str(rule.get("explain", rule.get("id", ""))) for rule in fired_rules]
        rule_rows = [
            {
                "id": rule.get("id", ""),
                "explain": rule.get("explain", ""),
                "conditions": rule.get("if", {}),
                "cf": float(rule.get("cf", 0.0)),
            }
            for rule in fired_rules
        ]

        return {
            "reasons": reasons,
            "fired_rules": rule_rows,
            "confidence": confidence,
            "working_memory": working_memory.as_dict(),
            "recommended_name": recommended.name if recommended else "",
        }
