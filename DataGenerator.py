import random, re

def main():
    f1 = open("config.txt", "r").read()

    # Parse key = value pairs
    pairs = dict(re.findall(r'(\w+)\s*=\s*([^\s;]+)', f1))

    # Convert to variables
    instancesDirectory = pairs['instancesDirectory']
    fileNamePrefix = pairs['fileNamePrefix']
    fileNameExtension = pairs['fileNameExtension']
    numInstances = int(pairs['numInstances'])

    N = int(pairs['N'])

    EnergyCostMin = int(pairs['EnergyCostMin'])
    EnergyCostMax = int(pairs['EnergyCostMax'])

    ProfitMin = int(pairs['ProfitMin'])
    ProfitMax = int(pairs['ProfitMax'])

    ThresholdMin = int(pairs['ThresholdMin'])
    ThresholdMax = int(pairs['ThresholdMax'])

    LowerTimeLimitMin = int(pairs['LowerTimeLimitMin'])
    LowerTimeLimitMax = int(pairs['LowerTimeLimitMax'])

    for i in range(numInstances):
        T, L, U, E, P = generate_data(N, EnergyCostMin, EnergyCostMax, ProfitMin, ProfitMax, ThresholdMin,
                                        ThresholdMax, LowerTimeLimitMin, LowerTimeLimitMax)


        with open(fileNamePrefix + str(i) + "." + fileNameExtension, "w") as f:
            f.write(f'''N={N}; //Planning horizon\nT={T}; //Minimum Profit\nL={L}; //Minimum Uptime\nU={U};\n\nE={E};\nP={P};''')



def generate_data(N,EnergyCostMin, EnergyCostMax, ProfitMin, ProfitMax, ThresholdMin, ThresholdMax, LowerTimeLimitMin, LowerTimeLimitMax):
    EnergyCosts = []
    Profits = []
    for i in range(N):
        EnergyCosts.append(random.choice(range(EnergyCostMin, EnergyCostMax)))
        Profits.append(random.choice(range(ProfitMin, ProfitMax)))

    Threshold = random.randint(ThresholdMin, ThresholdMax)

    LowerTimeLimit = random.randint(LowerTimeLimitMin, LowerTimeLimitMax)
    UpperTimeLimit = random.randint(LowerTimeLimit, N)

    return Threshold, LowerTimeLimit, UpperTimeLimit, EnergyCosts, Profits


if __name__ == '__main__':
    main()

