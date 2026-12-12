from greedy import greedy, read_data
import matplotlib.pyplot as plt
from pathlib import Path
import numpy as np


instances = []
energy_greedy = []
energy_ls = []

for file in Path("small_instances2").glob("*.dat"):

    N,T,L,U, data = read_data(file)
    solution_greedy = greedy(data, L, U, T, use_local_search = False)
    solution_ls = greedy(data, L, U, T, use_local_search = True)

    instances.append(file.stem)
    energy_greedy.append(solution_greedy[1])
    energy_ls.append(solution_ls[1])


x = np.arange(len(instances))

plt.figure(figsize=(12, 5))

plt.bar(x - 0.18, energy_greedy, width=0.36, color ="#033349",  label="Greedy")
plt.bar(x + 0.18, energy_ls, width=0.36, color = "#55BCEC", label="Greedy + LS")

plt.xticks(x, instances)
plt.xlabel("instance size $N$")
plt.ylabel("energy")
plt.title("greedy vs greedy + local search")

plt.legend()
plt.tight_layout()
plt.savefig("greedy_comparison.pdf")
plt.show()