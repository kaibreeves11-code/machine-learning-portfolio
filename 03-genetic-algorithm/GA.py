import random
POOL = "ABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890~!@#$%^&*()-_+`';:.,<>/?\\|qwertyuiopasdfghjklzxcvbnm "
TARGET = "Monkey need BANANA"
MUTATION = 0.10
POP = 1000

def fitness(individual):
    return sum(1 for gene, targetgene in zip(individual, TARGET) if gene == targetgene)
def makeababy(a,b):
    midpoint = random.randint(1,len(TARGET)-1)
    return a[:midpoint] + b[midpoint:]
def mutate(individual):
    genes = list(individual)
    for i in range(len(genes)):
        if random.random() < MUTATION:
            genes[i] = random.choice(POOL)
    return "".join(genes)
        
population = ["".join(random.choice(POOL) for _ in range(len(TARGET))) for _ in range(POP)]
generation = 0
while True:
    population = sorted(population, key=fitness, reverse=True)
    best = population[0]
    best_score=fitness(best)
    
    print(f"Gen: {generation} | Best individual: '{best}' | Score: {best_score/len(TARGET)}")
    if best == TARGET:
        print("Target reached!")
        break
    
    #Keep very best
    next_generation = population[:int(POP * 0.10)]
    
    #Fill the rest by repopulation with top 50% 
    mating_pool = population[:int(POP * 0.50)]
    
    while len(next_generation) < POP:
        parent_a = random.choice(mating_pool)
        parent_b = random.choice(mating_pool)
        

        child = makeababy(parent_a, parent_b)
        child = mutate(child)
        
        next_generation.append(child)
        
    population = next_generation
    generation += 1


