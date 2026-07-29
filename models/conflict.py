"""Conflict resolution for forward chaining."""


class ConflictResolver:
    """Pick one rule when several match at once."""

    def resolve(self, candidates: list[dict]) -> dict:
        """
        Prefer more IF conditions, then higher CF, then earlier declaration.

        Declaration order is the order rules appear in the loaded list.
        """
        if not candidates:
            raise ValueError("Không có luật ứng viên để giải quyết xung đột.")

        # Stable sort: when specificity and CF tie, earlier declaration wins.
        return sorted(
            candidates,
            key=lambda rule: (
                -len(rule.get("if", {})),
                -float(rule.get("cf", 0.0)),
            ),
        )[0]
