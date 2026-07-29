"""Working Memory holds current facts for forward chaining."""

from copy import deepcopy


class WorkingMemory:
    """Mutable bag of facts used by the InferenceEngine."""

    def __init__(self, facts: dict[str, str] | None = None) -> None:
        """Initialize memory from user facts."""
        self._facts: dict[str, str] = {}
        if facts:
            self._facts.update({key: str(value) for key, value in facts.items() if value})

    def get(self, key: str, default: str | None = None) -> str | None:
        """Return a fact value."""
        return self._facts.get(key, default)

    def set(self, key: str, value: str) -> None:
        """Store or overwrite a fact."""
        self._facts[key] = str(value)

    def update_from_then(self, then_part: dict) -> None:
        """Merge THEN conclusions into memory."""
        for key, value in then_part.items():
            self._facts[key] = str(value)

    def matches(self, conditions: dict) -> bool:
        """Return True when every IF condition matches current facts."""
        for key, expected in conditions.items():
            actual = self._facts.get(key)
            if actual is None or str(actual) != str(expected):
                return False
        return True

    def as_dict(self) -> dict[str, str]:
        """Return a shallow copy of all facts."""
        return deepcopy(self._facts)
