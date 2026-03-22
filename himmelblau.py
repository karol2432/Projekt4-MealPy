import numpy as np
import matplotlib.pyplot as plt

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

#mutate methods

def mutation_one_point(chromosome):
    gene_idx = np.random.randint(len(chromosome))
    bit_idx = np.random.randint(len(chromosome[gene_idx]))
    
    chromosome[gene_idx][bit_idx] = 1 - chromosome[gene_idx][bit_idx]


def gen_algorithm(n_pop=50, n_bits=16, n_gen=50):
    n_vars=2
    population=initialize_population(n_pop, n_vars, n_bits)
    best_solution=None
    best_fitness=-np.inf
    history=[]
    for gen in range(n_gen):
        new_pop=[]
        for _ in range(n_pop//2):
            parent1=roulette_selection(population, n_bits)
            parent2=roulette_selection(population, n_bits)
            child1,child2=one_point_crossover(parent1, parent2)
            mutation_one_point(child1)
            mutation_one_point(child2)
            new_pop += [child1,child2]
        population=new_pop
        for chrom in population:
            f=fitness(chrom, n_bits)
            if f>best_fitness:
                best_fitness=f
                best_solution=chrom
        history.append(1/best_fitness -1)
    best_x=[binary2real(best_solution[i], bounds[i]) for i in range(n_vars)]
    return best_x, history



if __name__ == "__main__":
    solution, history = gen_algorithm()
    print("Najlepsze rozwiązanie:", solution)
    
    plt.plot(history)
    plt.xlabel('Generacja')
    plt.ylabel('Wartość funkcji Himmelblau')
    plt.title('Postęp algorytmu genetycznego')
    plt.show()
