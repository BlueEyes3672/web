"""Domain model for a laptop product."""

from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class Laptop:
    """Immutable laptop record used across the Model layer."""

    id: str
    name: str
    brand: str
    cpu: str
    gpu: str
    ram: str
    ssd: str
    screen: float
    battery: int
    price: float
    category: str
    image: str
    link: str

    def to_dict(self) -> dict:
        """Return a plain dict for templates."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "Laptop":
        """Build a Laptop from a JSON object."""
        return cls(
            id=str(data["id"]),
            name=str(data["name"]),
            brand=str(data["brand"]),
            cpu=str(data["cpu"]),
            gpu=str(data["gpu"]),
            ram=str(data["ram"]),
            ssd=str(data["ssd"]),
            screen=float(data["screen"]),
            battery=int(data["battery"]),
            price=float(data["price"]),
            category=str(data["category"]),
            image=str(data.get("image", "")),
            link=str(data.get("link", "")),
        )
