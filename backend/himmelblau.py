import numpy as np
import matplotlib.pyplot as plt
import time

bounds = [(-5, 5), (-5, 5)]
#funkcja himmelblau
def himmelblau(x):
    x0,x1=x
    return (x0**2 +x1 - 11)**2 + (x0 + x1**2 -7)**2


def binary2real(binary, var_range):
    n_bits=len(binary)
    decimal= sum([bit * 2**i for i,bit in enumerate(reversed(binary))])
    min_val, max_val=var_range
    scaled=min_val + (decimal/((2**n_bits) -1))*(max_val - min_val)
    return scaled
def real2binary(value, var_range, n_bits):
    min_val, max_val=var_range
    decimal= round(((value-min_val)/(max_val-min_val))*(2**n_bits -1))
    bins= bin(decimal)[2:].zfill(n_bits)
    binary=[int(bin) for bin in bins]
    return binary


def initialize_population(n_pop, n_vars, n_bits):
    population=[]
    for i in range(n_pop):
        chromosome=[]
        for j in range(n_vars):
            gen= np.random.randint(0,2,n_bits).tolist()
            chromosome.append(gen)
        population.append(chromosome)
    return population

def fitness(chromosome, n_bits):
    x=[binary2real(chromosome[i], bounds[i]) for i in range(len(bounds))]
    return 1/(1 + himmelblau(x))


#selection methods

#roulette method
def roulette_selection(population, n_bits):
    fitnesses=np.array([fitness(chrom, n_bits) for chrom in population])
    prob=fitnesses/fitnesses.sum()
    selected_idx=np.random.choice(len(population), p=prob)
    return population[selected_idx]
#tournament method
def tournament_selection(population, n_bits,k=3):
   selected=np.random.choice(len(population),k, replace=False )
   best=selected[0]
   best_fit=fitness(population[best], n_bits)
   for i in selected[1:]:
       if fitness(population[i], n_bits ) > best_fit:
           best=i
           best_fit=fitness(population[i], n_bits )
   return population[best]

#best selection method           
def best_selection(population, n_bits, n_best=5):
    sorted_pop = sorted(population, key=lambda c: fitness(c, n_bits), reverse=True)
    return sorted_pop[np.random.randint(n_best)]

#crossover method 

#one point method
def one_point_crossover(parent1, parent2):
    n_genes=len(parent1)
    child1,child2=[],[]
    for i in range(n_genes):
        point=np.random.randint(1,len(parent1[i]))
        gen1=parent1[i][:point] + parent2[i][point:]
        gen2=parent1[i][point:] + parent2[i][:point]
        child1.append(gen1)
        child2.append(gen2)
    return child1,child2

#two point method 
def two_point_crossover(parent1, parent2):
    n_genes = len(parent1)
    child1, child2 = [], []
    for i in range(n_genes):
        p1 = np.random.randint(1, len(parent1[i]) - 1)
        p2 = np.random.randint(p1, len(parent1[i]))
        gen1 = parent1[i][:p1] + parent2[i][p1:p2] + parent1[i][p2:]
        gen2 = parent2[i][:p1] + parent1[i][p1:p2] + parent2[i][p2:]
        child1.append(gen1)
        child2.append(gen2)
    return child1, child2

#uniform method
def uniform_crossover(parent1, parent2):
    child1, child2 = [], []
    for g1, g2 in zip(parent1, parent2):
        c1, c2 = [], []
        for b1, b2 in zip(g1, g2):
            if np.random.rand() < 0.5:
                c1.append(b1)
                c2.append(b2)
            else:
                c1.append(b2)
                c2.append(b1)
        child1.append(c1)
        child2.append(c2)
    return child1, child2

#granular method
def granular_crossover(parent1, parent2, granule_size=3):
    child1, child2 = [], []
    for g1, g2 in zip(parent1, parent2):
        c1, c2 = g1[:], g2[:]
        i = 0
        while i < len(g1):
            if np.random.rand() < 0.5:
                c1[i:i+granule_size] = g2[i:i+granule_size]
                c2[i:i+granule_size] = g1[i:i+granule_size]
            i += granule_size
        child1.append(c1)
        child2.append(c2)
    return child1, child2

#mutate methods

def mutation_one_point(chromosome):
    gene_idx = np.random.randint(len(chromosome))
    bit_idx = np.random.randint(len(chromosome[gene_idx]))
    
    chromosome[gene_idx][bit_idx] = 1 - chromosome[gene_idx][bit_idx]

def mutation_boundary(chromosome):
    gene_idx = np.random.randint(len(chromosome))
    if np.random.rand() < 0.5:
        chromosome[gene_idx][0] = 1 - chromosome[gene_idx][0]
    else:
        chromosome[gene_idx][-1] = 1 - chromosome[gene_idx][-1]

def mutation_two_point(chromosome):
    for _ in range(2):
        gene_idx = np.random.randint(len(chromosome))
        bit_idx = np.random.randint(len(chromosome[gene_idx]))
        chromosome[gene_idx][bit_idx] = 1 - chromosome[gene_idx][bit_idx]

def inversion(chromosome):
    gene_idx = np.random.randint(len(chromosome))
    gene = chromosome[gene_idx]
    i, j = sorted(np.random.choice(len(gene), 2, replace=False))
    chromosome[gene_idx][i:j+1] = chromosome[gene_idx][i:j+1][::-1]


def gen_algorithm(n_pop=50, n_bits=16, n_gen=50, selection_method="roulette", crossover_method="one_point", mutation_method="one_point",
                  use_inversion=False, elite_size=2, maximize=False):
    n_vars=2
    population=initialize_population(n_pop, n_vars, n_bits)
    best_solution=None
    best_fitness=-np.inf
    history=[]

    def eval(chrom):
        f = fitness(chrom, n_bits)
        return f if not maximize else 1 - f

    start_time = time.time()   
    
    for gen in range(n_gen):
        sorted_pop = sorted(population, key=lambda c: eval(c), reverse=True)
        new_pop = sorted_pop[:elite_size] 
        for _ in range(n_pop//2):
             #selection
            if selection_method == "tournament":
                parent1 = tournament_selection(population, n_bits)
                parent2 = tournament_selection(population, n_bits)
            elif selection_method == "best":        
                parent1 = best_selection(population, n_bits)
                parent2 = best_selection(population, n_bits)
            else:
                parent1 = roulette_selection(population, n_bits)
                parent2 = roulette_selection(population, n_bits)

            #crossover
            if crossover_method == "two_point":
                child1, child2 = two_point_crossover(parent1, parent2)
            elif crossover_method == "uniform":
                child1, child2 = uniform_crossover(parent1, parent2)
            elif crossover_method == "granular":  
                child1, child2 = granular_crossover(parent1, parent2)
            else:
                child1, child2 = one_point_crossover(parent1, parent2)

            #mutation
            if mutation_method == "boundary":
                mutation_boundary(child1)
                mutation_boundary(child2)
            elif mutation_method == "two_point":  
                mutation_two_point(child1)
                mutation_two_point(child2)
            else:
                mutation_one_point(child1)
                mutation_one_point(child2)

            if use_inversion:          
                inversion(child1)
                inversion(child2)

            new_pop += [child1, child2]

        population = new_pop

        for chrom in population:
            f = eval(chrom)
            if f > best_fitness:
                best_fitness = f
                best_solution = chrom
 
        if maximize:
            history.append(best_fitness)    
        else:
            history.append(1/best_fitness - 1) 

    elapsed = time.time() - start_time

    best_x = [binary2real(best_solution[i], bounds[i]) for i in range(n_vars)]
    return best_x, history, elapsed