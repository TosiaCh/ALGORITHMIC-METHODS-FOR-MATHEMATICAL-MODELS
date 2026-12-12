import random

from greedy import check_neighbours, check_space, handle_size
from localSearch import local_search_solution

def build_legal_moves(candidates, data, L, U):
    legal_moves = []
    extensions = {}

    for candidate in candidates:
        # find possible extensions of intervals of len < U
        if len(candidate) < U:
            to_add = check_neighbours(candidate, data, candidates)
            if to_add:
                x = list(to_add.keys())[0]
                extensions[x] = candidate

    #Sort all periods by energy, cheepest first
    sortedEnergy = dict(sorted(data.items(), key=lambda item: item[1][0]))

    #prov_x = period number
    for prov_x in sortedEnergy:
        left = None
        right = None

        #checks if prov_x is next to an existing interval
        for candidate in candidates:
            if max(candidate) == prov_x - 1:
                left = candidate

            if min(candidate) == prov_x + 1:
                right = candidate

        #check if two intervals can be merged
        if left is not None and right is not None:
            if len(left) + len(right) + 1 <= U:
                legal_moves.append((left, {prov_x: data[prov_x]}))

       #select an extension of an existing interval
        if prov_x in extensions:
            candidate = extensions[prov_x]
            legal_moves.append((candidate, {prov_x: data[prov_x]}))

        #select a new interval
        if check_space(prov_x, data, L, candidates):
            legal_moves.append((None, {prov_x: data[prov_x]}))
    return legal_moves


def get_energy(move):
    (x, (energy, profit)), = move[1].items()
    return energy


def get_energy_threshold(moves_energy, alpha):
    energies = [energy for move, energy in moves_energy]
    min_energy = min(energies)
    max_energy = max(energies)

    return min_energy + alpha * (max_energy - min_energy)

def choose_random_move(moves, alpha, rng):
    #no legal move left
    if not moves:
        return None

    moves_energy = []
    for move in moves:
        moves_energy.append((move, get_energy(move)))

    energy_threshold = get_energy_threshold(moves_energy,alpha)

    rcl = []
    for move in moves_energy:
        if move[1] <= energy_threshold:
            rcl.append(move[0])
    return rng.choice(rcl)


def construction_phase(input_data, L, U, T, alpha,rng):
    data = input_data.copy()
    candidates = []

    energySum = 0
    profitSum = 0

    while (profitSum < T):
        #build valid next moves
        moves = build_legal_moves(candidates, data, L, U)
        
        #choose randomly from moves that fall into alpha 
        move = choose_random_move(moves, alpha, rng)

        if move is None:
            return None
        candidate, to_add = move

        result = handle_size(candidate, to_add, data, candidates,
                             L, energySum, profitSum)

        if result is None:
            return None
        energySum, profitSum = result

    # returns intervals in chronological order, total energy and profit
    return sorted([sorted(candidate.keys()) for candidate in candidates]), energySum, profitSum


def grasp(input_data, L, U, T, iterations=100, alpha=0.3, use_local_search=True):
    rng = random.Random()
    best_solution = None

    for i in range(iterations):
        # This is the same as greedy except with alpha, it returns a possible solution
        solution = construction_phase(input_data, L, U, T, alpha,rng)

        #construction failed, try again
        if solution is None:
            continue

        #local search so that it finds the best distribution of periods
        if use_local_search:
            improved_solution = local_search_solution(solution, input_data, L, U, T)

            #only keep the local search result if it uses less energy
            if improved_solution[1] < solution[1]:
                solution = improved_solution

        #best solution (lowest energy) found so far
        if best_solution is None or solution[1] < best_solution[1]:
            best_solution = solution

    return best_solution