import random


def simulate_worm(total_hosts: int = 100, attempts_per_host: int = 2, seed: int = 42) -> list[int]:
    rng = random.Random(seed)
    infected = {0}
    history = [len(infected)]
    step = 0

    print(f"\n--- Simulation: {total_hosts} hosts | {attempts_per_host} scan attempts/host/step ---")
    print(f"Step {step:02d}: {len(infected):3d}/{total_hosts} hosts infected")

    while len(infected) < total_hosts:
        step += 1
        newly_infected = set()

        for _ in infected:
            for _ in range(attempts_per_host):
                target = rng.randrange(total_hosts)
                if target not in infected:
                    newly_infected.add(target)

        infected.update(newly_infected)
        history.append(len(infected))
        print(f"Step {step:02d}: {len(infected):3d}/{total_hosts} hosts infected (+{len(newly_infected)})")

        if step > 100:
            break

    print(f"Network 100% compromised in {step} time steps.")
    return history


if __name__ == "__main__":
    simulate_worm(total_hosts=100, attempts_per_host=2, seed=42)
    simulate_worm(total_hosts=100, attempts_per_host=4, seed=42)