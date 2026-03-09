import math
import random
from typing import Callable

from engine import LEFT, UP, RIGHT, DOWN


def send_many(send_signal: Callable[[str], bool], signal: str, count: int) -> bool:
    for _ in range(count):
        if send_signal(signal):
            return True
    return False


def square_strategy(send_signal: Callable[[str], bool]) -> None:
    k = 1
    while True:
        if send_many(send_signal, LEFT, k):
            return
        if send_many(send_signal, UP, k):
            return
        if send_many(send_signal, RIGHT, k):
            return
        if send_many(send_signal, DOWN, k):
            return
        k += 1


def asymmetric_square_strategy(send_signal: Callable[[str], bool]) -> None:
    k = 1
    while True:
        if send_many(send_signal, LEFT, k):
            return
        if send_many(send_signal, UP, k):
            return
        if send_many(send_signal, RIGHT, k - 1):
            return
        if send_many(send_signal, DOWN, k + 1):
            return
        k += 1


def zigzag_strategy(send_signal: Callable[[str], bool]) -> None:
    k_up = 1
    k_left = 1
    while True:
        direction = random.randint(0, 1)
        if direction == 0:
            if send_signal(UP):
                return
            if send_many(send_signal, LEFT, k_up):
                return
            if send_signal(UP):
                return
            if send_many(send_signal, RIGHT, k_up):
                return
            k_up = min(10 ** 6, math.ceil(k_up * 2.25))
        else:
            if send_signal(LEFT):
                return
            if send_many(send_signal, UP, k_left):
                return
            if send_signal(LEFT):
                return
            if send_many(send_signal, DOWN, k_left):
                return
            k_left = min(10 ** 6, math.ceil(k_left * 2.25))


def zigzag_strategy_one_k(send_signal: Callable[[str], bool]) -> None:
    k = 1
    while True:
        direction = random.randint(0, 1)
        if direction == 0:
            if send_signal(UP):
                return
            if send_many(send_signal, LEFT, k):
                return
            if send_signal(UP):
                return
            if send_many(send_signal, RIGHT, k):
                return
        else:
            if send_signal(LEFT):
                return
            if send_many(send_signal, UP, k):
                return
            if send_signal(LEFT):
                return
            if send_many(send_signal, DOWN, k):
                return
        k = min(10 ** 6, math.ceil(k * 2.25))


def zigzag_strategy_balanced_k(send_signal: Callable[[str], bool]) -> None:
    k_up = 1
    k_left = 1
    while True:
        direction = random.randint(0, 1)
        if direction == 0:
            if send_signal(UP):
                return
            if send_many(send_signal, LEFT, k_up):
                return
            if send_signal(UP):
                return
            if send_many(send_signal, RIGHT, k_up):
                return
            k_up = min(10 ** 6, math.ceil(k_up * 2.19))
            if k_up * k_left >= 1000000:
                k_left = math.ceil(1000000 / k_up)
        else:
            if send_signal(LEFT):
                return
            if send_many(send_signal, UP, k_left):
                return
            if send_signal(LEFT):
                return
            if send_many(send_signal, DOWN, k_left):
                return
            k_left = min(10 ** 6, math.ceil(k_left * 2.19))
            if k_up * k_left >= 1000000:
                k_up = math.ceil(1000000 / k_left)


def zigzag_strategy_balanced_k_no_cycle(send_signal: Callable[[str], bool]) -> None:
    k_up = 1
    k_left = 1
    while True:
        direction = random.randint(0, 1)
        if direction == 0:
            if send_signal(UP):
                return
            if send_many(send_signal, LEFT, k_up):
                return
            k_up = min(10 ** 6, math.ceil(k_up * 2.19))
            if k_up * k_left >= 1000000:
                k_left = math.ceil(1000000 / k_up)
        else:
            if send_signal(LEFT):
                return
            if send_many(send_signal, UP, k_left):
                return
            k_left = min(10 ** 6, math.ceil(k_left * 2.19))
            if k_up * k_left >= 1000000:
                k_up = math.ceil(1000000 / k_left)


def horizontal_rectangle(
        send_signal: Callable[[str], bool],
        run_len: int,
        rows: int,
        start_horizontal: str,
        vertical: str,
) -> bool:
    current_horizontal = start_horizontal
    for _ in range(rows):
        if send_many(send_signal, current_horizontal, run_len):
            return True
        if send_signal(vertical):
            return True
        current_horizontal = LEFT if current_horizontal == RIGHT else RIGHT
    return False


def vertical_rectangle(
        send_signal: Callable[[str], bool],
        run_len: int,
        cols: int,
        start_vertical: str,
        horizontal: str,
) -> bool:
    current_vertical = start_vertical

    for _ in range(cols):
        if send_many(send_signal, current_vertical, run_len):
            return True
        if send_signal(horizontal):
            return True
        current_vertical = UP if current_vertical == DOWN else DOWN
    return False


def l_shapes(
        send_signal: Callable[[str], bool],
        horizontal_len: int,
        repeats: int,
        horizontal: str,
        vertical: str,
) -> bool:
    for _ in range(repeats):
        if send_many(send_signal, horizontal, horizontal_len):
            return True
        if send_signal(vertical):
            return True
    return False


def improved_hybrid_strategy(send_signal: Callable[[str], bool]) -> None:
    small_dims = [1, 3, 5, 8]
    diagonal_widths = [1, 2, 3, 5, 8, 13]
    k = 1

    while True:
        for rows in small_dims:
            if horizontal_rectangle(
                    send_signal=send_signal,
                    run_len=k,
                    rows=rows,
                    start_horizontal=RIGHT,
                    vertical=UP,
            ):
                return

        for cols in small_dims:
            if vertical_rectangle(
                    send_signal=send_signal,
                    run_len=k,
                    cols=cols,
                    start_vertical=UP,
                    horizontal=RIGHT,
            ):
                return

        for w in diagonal_widths:
            repeats = max(1, k // w)

            if l_shapes(
                    send_signal=send_signal,
                    horizontal_len=w,
                    repeats=repeats,
                    horizontal=RIGHT,
                    vertical=UP,
            ):
                return

        k = min(10 ** 6, math.ceil(k * 1.6))
