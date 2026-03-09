from tqdm import tqdm

from engine import SnakeBlindTorusEnv
from strategies import improved_hybrid_strategy

if __name__ == "__main__":
    wins = 0
    pbar = tqdm(range(1, 5000))
    for i in pbar:
        env = SnakeBlindTorusEnv(
            max_area=10**6,
        )

        result = env.run_strategy(improved_hybrid_strategy)
        if result:
            wins += 1

        pbar.set_postfix({"proba": f"{wins} / {i} wins"})
    print(f"Wins: {wins}")
