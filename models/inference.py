"""InferenceEngine — Model entry point for recommendations."""

import logging

from constants import DEFAULT_CF, MAX_RUNNERS
from models.conflict import ConflictResolver
from models.database import Database
from models.explanation import ExplanationFacility
from models.laptop import Laptop
from models.rule_loader import RuleLoader
from models.working_memory import WorkingMemory

logger = logging.getLogger(__name__)


class InferenceEngine:
    """
    Owns the recommendation workflow (forward chaining + ranking).

    Orchestration stays inside the Model layer — not a Service.
    """

    def __init__(self) -> None:
        """Wire internal Model collaborators."""
        self._rule_loader = RuleLoader()
        self._conflict = ConflictResolver()
        self._database = Database()
        self._explanation = ExplanationFacility()

    def run(self, facts: dict[str, str]) -> dict:
        """
        Run forward chaining and return template context.

        Returns recommended laptop, runners, explanation, and confidence.
        """
        working_memory = WorkingMemory(facts)
        rules = self._rule_loader.load()
        fired_rules = self._forward_chain(working_memory, rules)
        confidence = self._aggregate_cf(fired_rules)

        category = working_memory.get("category")
        budget = self._parse_budget(facts.get("budget", ""))
        brand = facts.get("brand")

        candidates = self._database.find(
            category=category,
            budget=budget,
            brand=brand,
        )
        if not candidates:
            candidates = self._database.find(budget=budget)

        ranked = self._rank_laptops(candidates, working_memory)
        recommended = ranked[0] if ranked else None
        runners = ranked[1 : 1 + MAX_RUNNERS]

        explanation = self._explanation.build(
            working_memory=working_memory,
            fired_rules=fired_rules,
            recommended=recommended,
            confidence=confidence,
        )

        return {
            "recommended": recommended.to_dict() if recommended else None,
            "runners": [item.to_dict() for item in runners],
            "explanation": explanation,
            "confidence_percent": int(round(confidence * 100)),
            "facts": facts,
        }

    def _forward_chain(
        self,
        working_memory: WorkingMemory,
        rules: list[dict],
    ) -> list[dict]:
        fired: list[dict] = []
        fired_ids: set[str] = set()
        changed = True

        while changed:
            changed = False
            candidates = [
                rule
                for rule in rules
                if rule.get("id") not in fired_ids
                and working_memory.matches(rule.get("if", {}))
            ]
            if not candidates:
                break

            selected = self._conflict.resolve(candidates)
            working_memory.update_from_then(selected.get("then", {}))
            fired.append(selected)
            fired_ids.add(str(selected.get("id")))
            changed = True
            logger.debug("Fired rule %s", selected.get("id"))

        return fired

    def _aggregate_cf(self, fired_rules: list[dict]) -> float:
        if not fired_rules:
            return DEFAULT_CF
        values = [float(rule.get("cf", DEFAULT_CF)) for rule in fired_rules]
        return sum(values) / len(values)

    def _parse_budget(self, budget_token: str) -> float | None:
        if not budget_token:
            return None
        try:
            return float(budget_token)
        except ValueError:
            return None

    def _rank_laptops(
        self,
        candidates: list[Laptop],
        working_memory: WorkingMemory,
    ) -> list[Laptop]:
        prefer_brand = working_memory.get("prefer_brand")
        need_gpu = working_memory.get("need_gpu") == "high"

        def score(laptop: Laptop) -> tuple:
            brand_bonus = 1 if prefer_brand and laptop.brand == prefer_brand else 0
            gpu_bonus = 1 if need_gpu and "RTX" in laptop.gpu else 0
            return (brand_bonus + gpu_bonus, -laptop.price, laptop.name)

        return sorted(candidates, key=score, reverse=True)
