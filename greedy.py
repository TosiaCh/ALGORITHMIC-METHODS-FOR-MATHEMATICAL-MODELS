import ast

from localSearch import local_search_solution
#data = {1: [1, 1], 2: [2, 9], 3: [2, 1], 4: [3, 3], 5: [3, 4], 6: [3, 5]}; L, N, U, T = 2, 6, 5, 14

def read_data(filename):
    params = {}

    with open(filename, "r") as file:
        for line in file:
            line = line.split("//")[0].strip().rstrip(";")
            if not line:
                continue

            key, value = line.split("=", 1)
            params[key.strip()] = ast.literal_eval(value.strip())

    N = params["N"]
    T = params["T"]
    L = params["L"]
    U = params["U"]

    ei = params["E"]
    pi = params["P"]

    data = {
        i + 1: [ei[i], pi[i]]
        for i in range(N)
    }

    return N, T, L, U, data

#selects avaliable time period with the lowest energy
def sort_all(data):
    sortedEnergy= dict(sorted(data.items(), key=lambda item: item[1][0]))
    return dict(list(sortedEnergy.items())[:1])

#selects a neighbour with lower energy of existing intervals 
def check_neighbours(candidate, data, candidates):

    first = min(candidate.keys())
    last = max(candidate.keys())
    neighbours = {}
    right = True
    left = True
    #preventing extentions that would connect intervals
    for other in candidates:
        if other is not candidate:
            if last + 1 == min(other) - 1:
                right = False
            if first - 1 == max(other) + 1:
                left = False

            
    if last + 1 in data and right:
        neighbours[last + 1] = data[last + 1]

    if first - 1 in data and left:
        neighbours[first - 1] = data[first - 1]
    
    to_add = sort_all(neighbours)

    return to_add

#extendes an interval, removes selected period from data
def grow(candidate, data, candidates):
    to_add = check_neighbours(candidate, data, candidates)

    if not to_add:
        return {}

    candidate.update(to_add)
    data.pop(list(to_add.keys())[0])

    return to_add

#checks if a new interval of minimum length L can be created around period x
def check_space(x, data, L, candidates):
    temp_data = data.copy()

    #temporarily exclude neighbours of existing intervals to prevent connections
    for candidate in candidates:
        first = min(candidate.keys())
        last = max(candidate.keys())

        temp_data.pop(first - 1, None)
        temp_data.pop(last + 1, None)

    if x not in temp_data:
        return False

    space = 1
    left = x-1
    right = x+1

    #count avaliable periods on both sides of x
    while left in temp_data:
        space+=1
        left-=1

    while right in temp_data:
        space+=1
        right+=1

    return space >= L

#selects next operation - extending an existing interval, creating a new one or merging two existing intervals
def check_prov(candidates, data, L, U):

    #candidates = current solution
    #candidate data structure = index of period: [energy, profit]
    #extensions = new options for candidates
    #extension data structure = potential new period number, current interval
    extensions = {}

    for candidate in candidates:
        #find possible extensions of intervals of len < U
        if len(candidate) < U:
            to_add = check_neighbours(candidate, data, candidates)
            if to_add:
                x=list(to_add.keys())[0]
                extensions[x]=candidate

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
                return left, {prov_x: data[prov_x]}

       #select an extension of an existing interval   
        if prov_x in extensions:
            candidate = extensions[prov_x]
            to_add = {prov_x: data[prov_x]}

            return candidate, to_add

        #select a new interval
        if check_space(prov_x, data, L, candidates):

            to_add={prov_x:data[prov_x]}
            return None, to_add
    return None, {}

#updates intervals, avaliable spots, energySum, profitSum
def handle_size(candidate, to_add, data, candidates, L, energySum, profitSum):
    
    if candidate is None:
        candidate = to_add.copy()
        candidates.append(candidate)

    else:
        #merge intervals if they become connected
        candidate.update(to_add)

        for other in candidates.copy():
            if other is not candidate:

                if max(candidate) + 1 == min(other) or min(candidate) - 1 == max(other):
                    candidate.update(other)
                    candidates.remove(other)

    data.pop(list(to_add.keys())[0])
    energySum += list(to_add.items())[0][1][0]
    profitSum += list(to_add.items())[0][1][1]
    stepsSum = len(candidate)
    #ensure interval reaches the minimum length L
    while stepsSum < L:

        to_add = grow(candidate, data, candidates)

        if not to_add:
            return None

        energySum += list(to_add.items())[0][1][0]
        profitSum += list(to_add.items())[0][1][1]

        stepsSum += 1
    return energySum, profitSum

#creates a solution using greedy heuristic
def greedy(input_data, L, U, T, use_local_search=True):

    data = input_data.copy()
    candidates = []

    energySum = 0
    profitSum = 0
   
    #continue untill the required total profit is reached
    while (profitSum < T):
        candidate, to_add = check_prov(candidates, data, L, U)

        if not to_add:
            return "Failed to find a feasible solution"

        result = handle_size(
            candidate, to_add, data, candidates,
            L, energySum, profitSum
        )

        if result is None:
            return "No solution"

        energySum, profitSum = result
    solution = sorted([sorted(candidate.keys()) for candidate in candidates]), energySum, profitSum

    #local search to improve the greedy solution
    if use_local_search:
        improved_solution = local_search_solution(solution, input_data, L, U, T)

        #only keep the local search result if it uses less energy
        if improved_solution[1] < solution[1]:
            solution = improved_solution

    #returns intervals in chronological order, total energy and profit
    return solution

if __name__ == "__main__":
    N, T, L, U, data = read_data("testData.dat")
    print(greedy(data, L, U, T))