#Amout of time periods
N = 6
# Minimum and maximum periods
L = 2
U = 5
# Minimum profit
T = 14
# Profit
P = [1, 9, 1, 3, 4, 5]
# Energy
E = [1, 2, 2, 3, 3, 3]

def add_energy_profit_interval(solution_intervals):
    energy_profit_matrix = []

    for i in range(len(solution_intervals)):
        energy_profit_matrix.append((
            solution_intervals[i],
            get_energy(solution_intervals[i]),
            get_profit(solution_intervals[i])
        ))
    return energy_profit_matrix

def get_energy(interval):
    intervalRange = interval[1] - interval[0] + 1
    energy = 0

    for i in range(intervalRange):
        energy += E[interval[0] - 1 + i]

    return energy

def get_profit(interval):
    intervalRange = interval[1] - interval[0] + 1
    profit = 0
    for i in range(intervalRange):
        profit += P[interval[0] - 1 + i]

    return profit

def add_potential_neighbours(energy_profit_matrix):

    for i in range(len(energy_profit_matrix)):

        (start, end), energy, profit = energy_profit_matrix[i]

        last_interval_end = 0
        next_interval_start = N + 1

        if i > 0:
            (_, last_interval_end), _, _ = energy_profit_matrix[i - 1]

        if i < len(energy_profit_matrix) - 1:
            (next_interval_start, _), _, _ = energy_profit_matrix[i + 1]

        current_length = end - start + 1

        while current_length < U:

            potential_extensions = []

            if start > 1 and start - 1 > last_interval_end:
                potential_extensions.append(
                    (start - 1, end, E[start - 2])
                )

            if end < N and end + 1 < next_interval_start:
                potential_extensions.append(
                    (start, end + 1, E[end])
                )

            if not potential_extensions:
                break

            new_start, new_end, additional_energy = min(
                potential_extensions,
                key=lambda extension: extension[2]
            )

            start = new_start
            end = new_end

            energy += additional_energy
            profit = get_profit((start, end))

            current_length = end - start + 1

            energy_profit_matrix[i] = (
                (start, end),
                energy,
                profit
            )

    return energy_profit_matrix


def exceeds_threshold(profit):
    return profit >= T


def remove_useless_intervals(energy_profit_matrix):
    profit_sum = 0

    #sort for best profit / energy ratio
    sorted_energy_matrix = sorted(energy_profit_matrix, key=lambda x: x[2] / x[1], reverse=True)
    feasible_matrix = []

    for i in range(len(sorted_energy_matrix)):
        (_, _), _, profit = sorted_energy_matrix[i]
        profit_sum += profit

        feasible_matrix.append(sorted_energy_matrix[i])

        if exceeds_threshold(profit_sum):
            break

    return feasible_matrix


def get_edges(feasible_intervals):
    edges = []
    for i in range(len(feasible_intervals)):
        edges.append((feasible_intervals[i][0]))
    return edges


def get_energy_profit_edges(edges):
    energy_profit_matrix = []
    for i in range(len(edges)):
        (start, end) = edges[i]
        energy_profit_matrix.append((start, E[start - 1], P[start - 1]))
        energy_profit_matrix.append((end, E[end - 1], P[end - 1]))
    return energy_profit_matrix


def improve_feasible_intervals(feasible_intervals):
    #remove the most energy consuming edge as long as the solution stays feasible
    #if no edge can be removed anymore end alg

    while True:

        total_profit = sum(
            profit for _, _, profit in feasible_intervals
        )

        best_improvement = None
        best_energy_saving = 0

        for i in range(len(feasible_intervals)):

            (start, end), energy, profit = feasible_intervals[i]

            current_length = end - start + 1

            potential_reductions = []

            # interval can only get shorter if it stays at least L long
            if current_length > L:
                # cut off left edge
                potential_reductions.append((start + 1, end))
                # cut off right edge
                potential_reductions.append((start, end - 1))

            for new_start, new_end in potential_reductions:

                new_energy = get_energy((new_start, new_end))
                new_profit = get_profit((new_start, new_end))

                new_total_profit = total_profit - profit + new_profit

                if not exceeds_threshold(new_total_profit):
                    continue

                energy_saving = energy - new_energy

                if energy_saving > best_energy_saving:
                    best_energy_saving = energy_saving
                    best_improvement = (i, new_start, new_end, new_energy, new_profit)

        if best_improvement is None:
            break

        i, new_start, new_end, new_energy, new_profit = best_improvement

        feasible_intervals[i] = (
            (new_start, new_end),
            new_energy,
            new_profit
        )

    return feasible_intervals


def local_search(solution_intervals, n, l, u, t, p, e):
    global N, L, U, T, P, E
    N, L, U, T, P, E = n, l, u, t, p, e

    energy_profit_matrix = add_energy_profit_interval(solution_intervals)

    # First add all potential neighbours
    add_potential_neighbours(energy_profit_matrix)

    # Second remove intervals
    feasible_intervals = remove_useless_intervals(energy_profit_matrix)

    # Third improve kept intervals
    improved_intervals = improve_feasible_intervals(feasible_intervals)

    return improved_intervals


#converts a greedy/grasp solution and data into the format of the local search
def convert_to_local_search(solution, data):
    intervals, _, _ = solution

    #[[1, 2, 3, 4]] -> [(1, 4)]
    solution_intervals = []
    for interval in intervals:
        solution_intervals.append((interval[0], interval[-1]))

    p = []
    e = []
    for i in range(1, len(data) + 1):
        e.append(data[i][0])
        p.append(data[i][1])

    return solution_intervals, p, e


#converts the result of the local search back into the greedy/grasp format
def convert_from_local_search(improved_intervals):
    intervals = []
    energy_sum = 0
    profit_sum = 0

    #sort by start so intervals are in chronological order again
    for (start, end), energy, profit in sorted(improved_intervals):
        intervals.append(list(range(start, end + 1)))
        energy_sum += energy
        profit_sum += profit

    return intervals, energy_sum, profit_sum


#runs the local search on a solution from greedy or grasp
def local_search_solution(solution, data, L, U, T):
    solution_intervals, p, e = convert_to_local_search(solution, data)

    improved_intervals = local_search(solution_intervals, len(data), L, U, T, p, e)

    return convert_from_local_search(improved_intervals)


if __name__ == "__main__":
    local_search([(2, 3), (4, 5)], N, L, U, T, P, E)