import numpy as np
import matplotlib.pyplot as plt
import time

bounds = [(-5, 5), (-5, 5)]
#funkcja himmelblau
def himmelblau(x):
    # uogólnienie fukcji himmelblau z 2 zmiennych na N zmiennych/ jednak bez 2 nie dziala - trzeba cos zmienic 
    res = 0
    for i in range(0, len(x) - 1, 2):
        res += (x[i]**2 + x[i+1] - 11)**2 + (x[i] + x[i+1]**2 - 7)**2
    return res


# usuniete: binary2real
# usuniete: real2binary


def initialize_population(n_pop, n_vars):
    population=[]
    for i in range(n_pop):
        chromosome = [np.random.uniform(bounds[j][0], bounds[j][1]) for j in range(n_vars)]
        population.append(chromosome)
    return population

def fitness(chromosome):
    # nie ma juz n_bits
    return 1/(1 + himmelblau(chromosome))


#selection methods

#roulette method
def roulette_selection(population):
    fitnesses=np.array([fitness(chrom) for chrom in population])
    prob=fitnesses/fitnesses.sum()
    selected_idx=np.random.choice(len(population), p=prob)
    return list(population[selected_idx])
#tournament method
def tournament_selection(population, k=3):
   selected=np.random.choice(len(population),k, replace=False )
   best=selected[0]
   best_fit=fitness(population[best])
   for i in selected[1:]:
       if fitness(population[i]) > best_fit:
           best=i
           best_fit=fitness(population[i])
   return list(population[best])

#best selection method           
def best_selection(population, n_best=5):
    sorted_pop = sorted(population, key=lambda c: fitness(c), reverse=True)
    return list(sorted_pop[np.random.randint(0, min(n_best, len(population)))])

#crossover method 

# arithmetic crossover 
def arithmetic_crossover(parent1, parent2, alpha=0.5):
    p1, p2 = np.array(parent1), np.array(parent2)
    child1 = alpha * p1 + (1 - alpha) * p2
    child2 = (1 - alpha) * p1 + alpha * p2
    return child1.tolist(), child2.tolist()

# average crossover 
def average_crossover(parent1, parent2):
    p1, p2 = np.array(parent1), np.array(parent2)
    child = (p1 + p2) / 2
    return child.tolist(), child.tolist()

#linear crossover
def linear_crossover(parent1, parent2):
    p1, p2 = np.array(parent1), np.array(parent2)
    z = [
        0.5 * p1 + 0.5 * p2,
        1.5 * p1 - 0.5 * p2,
        -0.5 * p1 + 1.5 * p2
    ]
    z.sort(key=lambda c: fitness(c.tolist()), reverse=True)
    return z[0].tolist(), z[1].tolist()

# Mieszające typu alfa
def blx_alpha_crossover(parent1, parent2, alpha=0.3):
    child1, child2 = [], []
    for i in range(len(parent1)):
        diff = abs(parent1[i] - parent2[i])
        low = min(parent1[i], parent2[i]) - alpha * diff
        high = max(parent1[i], parent2[i]) + alpha * diff
        child1.append(np.random.uniform(low, high))
        child2.append(np.random.uniform(low, high))
    return child1, child2

#mieszające typu alfa i beta
def blx_alpha_beta_crossover(parent1, parent2, alpha=0.3, beta=0.3):
    child1, child2 = [], []
    for i in range(len(parent1)):
        p_min, p_max = (parent1[i], parent2[i]) if parent1[i] < parent2[i] else (parent2[i], parent1[i])
        diff = p_max - p_min
        #[p_min - alpha*diff, p_max + beta*diff]
        low = p_min - alpha * diff
        high = p_max + beta * diff
        child1.append(np.random.uniform(low, high))
        child2.append(np.random.uniform(low, high))
    return child1, child2

# usunięte: one_point_crossover, two_point_crossover, uniform_crossover, granular_crossover


#mutate methods

# gaussian mutation 
def mutation_gauss(chromosome, sigma=0.1):
    mutated = np.array(chromosome) + np.random.normal(0, sigma, len(chromosome))
    for i in range(len(mutated)):
        mutated[i] = np.clip(mutated[i], bounds[i][0], bounds[i][1])
    return mutated.tolist()

# uniform mutation 
def mutation_uniform(chromosome):
    idx = np.random.randint(len(chromosome))
    chromosome[idx] = np.random.uniform(bounds[idx][0], bounds[idx][1])
    return chromosome

# usunięte: mutation_one_point, mutation_boundary, mutation_two_point


def inversion(chromosome):
    if len(chromosome) < 2: return chromosome
    i, j = sorted(np.random.choice(len(chromosome), 2, replace=False))
    chromosome[i:j+1] = chromosome[i:j+1][::-1]
    return chromosome


def gen_algorithm(n_pop=50, n_gen=50, n_vars=2, selection_method="roulette", crossover_method="arithmetic", mutation_method="gauss",
                  use_inversion=False, elite_size=2, maximize=False, alpha=0.5,beta=0.3, sigma=0.1):
    population=initialize_population(n_pop, n_vars)
    best_solution=None
    best_fitness=-np.inf
    history=[]

    def eval(chrom):
        f = fitness(chrom)
        return f if not maximize else 1 - f

    start_time = time.time()   
    
    for gen in range(n_gen):
        sorted_pop = sorted(population, key=lambda c: eval(c), reverse=True)
        new_pop = [list(c) for c in sorted_pop[:elite_size]] 
        
        while len(new_pop) < n_pop:
             #selection
            if selection_method == "tournament":
                parent1 = tournament_selection(population)
                parent2 = tournament_selection(population)
            elif selection_method == "best":        
                parent1 = best_selection(population)
                parent2 = best_selection(population)
            else:
                parent1 = roulette_selection(population)
                parent2 = roulette_selection(population)

            #crossover
            if crossover_method == "average":
                child1, child2 = average_crossover(parent1, parent2)   
            elif crossover_method == "linear":
                child1, child2 = linear_crossover(parent1, parent2)
            elif crossover_method == "blx_alpha":
                child1, child2 = blx_alpha_crossover(parent1, parent2, alpha)
            elif crossover_method == "blx_alpha_beta":
                child1, child2 = blx_alpha_beta_crossover(parent1, parent2, alpha, beta) #alpha jako beta jeśli nie ma osobnego pola
            else: # domyślnie arytmetyczne
                child1, child2 = arithmetic_crossover(parent1, parent2, alpha)

            #mutation
            if mutation_method == "uniform":
                child1 = mutation_uniform(child1)
                child2 = mutation_uniform(child2)
            else: # domyślnie gauss
                child1 = mutation_gauss(child1, sigma)
                child2 = mutation_gauss(child2, sigma)

            if use_inversion:          
                child1 = inversion(child1)
                child2 = inversion(child2)

            new_pop.append(child1)
            if len(new_pop) < n_pop:
                new_pop.append(child2)

        population = new_pop

        for chrom in population:
            f = eval(chrom)
            if f > best_fitness:
                best_fitness = f
                best_solution = list(chrom)
 
        if maximize:
            history.append(best_fitness)    
        else:
            history.append(1/best_fitness - 1) 

    elapsed = time.time() - start_time

    best_x = best_solution
    return best_x, history, elapsed