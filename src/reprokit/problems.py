from dataclasses import dataclass


@dataclass(frozen=True)
class Problem:
    path: str
    location: str
    message: str

    def __str__(self) -> str:
        if not self.location:
            return f"{self.path}: {self.message}"
        return f"{self.path}: {self.location}: {self.message}"