from collections.abc import Iterator
from enum import Enum, auto


class Colour(Enum):
    Blue = auto()
    Red = auto()
    Yellow = auto()

    @staticmethod
    def other(c1: "Colour", c2: "Colour") -> "Colour":
        match (c1, c2):
            case (c, d) if c == d:
                raise ValueError("no other of one colour")
            case (Colour.Blue, Colour.Red) | (Colour.Red, Colour.Blue):
                return Colour.Yellow
            case (Colour.Blue, Colour.Yellow) | (Colour.Yellow, Colour.Blue):
                return Colour.Red
            case (Colour.Red, Colour.Yellow) | (Colour.Yellow, Colour.Red):
                return Colour.Blue

    def __str__(self) -> str:
        colour_code = {
            Colour.Blue: "34",
            Colour.Red: "31",
            Colour.Yellow: "33",
        }[self]
        return f"\x1b[{colour_code}m\u2588\u2588\u2588"


type Contents = tuple[Colour, ...]


class Arrangement:
    def __init__(self, contents: Contents):
        self.contents = contents

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Arrangement) and self.contents == other.contents

    def __hash__(self) -> int:
        return hash(self.contents)

    def __str__(self) -> str:
        return "".join(str(c) for c in self.contents) + "\x1b[0m"

    def changeable(self) -> Iterator[int]:
        for i in range(len(self.contents) - 1):
            if self.contents[i] != self.contents[i + 1]:
                yield i

    def changed(self, idx: int) -> "Arrangement":
        c1, c2 = self.contents[idx], self.contents[idx + 1]
        c3 = Colour.other(c1, c2)
        contents = self.contents[:idx] + (c3, c3) + self.contents[idx + 2:]
        return Arrangement(contents)

    def changes(self) -> Iterator["Arrangement"]:
        for idx in self.changeable():
            yield self.changed(idx)

    def equal(self) -> bool:
        if not self.contents:
            return True
        return all(c == self.contents[0] for c in self.contents[1:])


def solve(initial: Arrangement) -> list[Arrangement]:
    def search(
        state: Arrangement,
        path: list[Arrangement],
        on_path: set[Arrangement],
        remaining: int,
    ) -> list[Arrangement] | None:
        if state.equal():
            return list(path)
        if remaining == 0:
            return None
        for nxt in state.changes():
            if nxt not in on_path:
                on_path.add(nxt)
                path.append(nxt)
                result = search(nxt, path, on_path, remaining - 1)
                if result is not None:
                    return result
                path.pop()
                on_path.discard(nxt)
        return None

    # State space is at most 3^n arrangements, so that bounds the shortest path.
    upper_bound = 3 ** len(initial.contents)
    for max_depth in range(upper_bound + 1):
        result = search(initial, [initial], {initial}, max_depth)
        if result is not None:
            return result

    raise RuntimeError("no solution found")


def main():
    initial = Arrangement((Colour.Blue, Colour.Blue, Colour.Red, Colour.Yellow, Colour.Red))
    for arrangement in solve(initial):
        print(arrangement)


if __name__ == "__main__":
    main()
