import random
from dataclasses import dataclass
from typing import Callable, Optional, Tuple

LEFT = "LEFT"
RIGHT = "RIGHT"
UP = "UP"
DOWN = "DOWN"

VALID_SIGNALS = {LEFT, RIGHT, UP, DOWN}


class StepLimitExceededError(RuntimeError):
    pass


class InvalidSignalError(ValueError):
    pass


@dataclass
class GameState:
    width: int
    height: int
    start_pos: Tuple[int, int]
    apple_pos: Tuple[int, int]
    current_pos: Tuple[int, int]
    steps_used: int
    max_steps: int
    finished: bool
    won: bool


class SnakeBlindTorusEnv:
    def __init__(
            self,
            max_area: int = 10 ** 6,
            width: Optional[int] = None,
            height: Optional[int] = None,
            seed: Optional[int] = None,
    ) -> None:
        self.max_area = max_area
        self._rng = random.Random(seed)

        if width is not None and height is not None:
            if width <= 0 or height <= 0:
                raise ValueError("width and height must be positive")
            if width * height > max_area:
                raise ValueError("width * height must be <= max_area")
            self.width = width
            self.height = height
        elif not(width is None and height is None):
            raise ValueError("You should provide both of width and height")
        else:
            self.width, self.height = self._generate_random_field()

        self.area = self.width * self.height
        self.max_steps = 35 * self.area

        self.start_pos = self._random_cell()
        self.apple_pos = self._random_cell(exclude=self.start_pos)
        self.current_pos = self.start_pos
        self.steps_used = 0
        self.finished = False
        self.won = False

    def _generate_random_field(self) -> Tuple[int, int]:
        s = self._rng.randint(1, self.max_area)

        divisors = []
        d = 1
        while d * d <= s:
            if s % d == 0:
                divisors.append(d)
                if d * d != s:
                    divisors.append(s // d)
            d += 1

        width = self._rng.choice(divisors)
        height = s // width
        return width, height

    def _random_cell(self, exclude: Optional[Tuple[int, int]] = None) -> Tuple[int, int]:
        if self.area == 1 and exclude is not None:
            raise ValueError("Cannot choose another cell on a 1x1 field")

        while True:
            cell = (
                self._rng.randrange(self.width),
                self._rng.randrange(self.height),
            )
            if exclude is None or cell != exclude:
                return cell

    def sendSignal(self, signal: str) -> bool:
        if self.finished:
            return self.won

        if signal not in VALID_SIGNALS:
            raise InvalidSignalError(f"Unknown signal: {signal}")

        x, y = self.current_pos

        if signal == LEFT:
            x = (x - 1) % self.width
        elif signal == RIGHT:
            x = (x + 1) % self.width
        elif signal == UP:
            y = (y - 1) % self.height
        elif signal == DOWN:
            y = (y + 1) % self.height

        self.current_pos = (x, y)
        self.steps_used += 1

        if self.current_pos == self.apple_pos:
            self.finished = True
            self.won = True
            return True

        if self.steps_used > self.max_steps:
            self.finished = True
            self.won = False
            raise StepLimitExceededError(
                f"Step limit exceeded: used {self.steps_used}, limit {self.max_steps}"
            )

        return False

    def get_public_info(self) -> dict:
        return {
            "steps_used": self.steps_used,
        }

    def get_full_state_for_debug(self) -> GameState:
        return GameState(
            width=self.width,
            height=self.height,
            start_pos=self.start_pos,
            apple_pos=self.apple_pos,
            current_pos=self.current_pos,
            steps_used=self.steps_used,
            max_steps=self.max_steps,
            finished=self.finished,
            won=self.won,
        )

    def run_strategy(self, strategy: Callable[[Callable[[str], bool]], None]) -> bool:
        try:
            strategy(self.sendSignal)
        except StepLimitExceededError:
            return False

        return self.won
