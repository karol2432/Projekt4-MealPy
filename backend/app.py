from flask import Flask, request, jsonify
from flask_cors import CORS
from himmelblau import gen_algorithm

app= Flask(__name__)
CORS(app)

@app.route("/run", methods=["POST"])
def run():
    data=request.json
    solution, history, elapsed=gen_algorithm(n_pop=data.get("population",50), 
                                    n_bits=data.get("n_bits", 16),
                                    n_gen=data.get("generations",50),
                                    selection_method=data.get("selection","roulette"),
                                    crossover_method=data.get("crossover","one_point"),
                                    mutation_method=data.get("mutation","one_point"),
                                    use_inversion=data.get("use_inversion", False),
                                    elite_size=data.get("elite_size", 2),
                                    maximize=data.get("maximize", False)
                                    )
    return jsonify({
        "solution": solution,
        "history": history,
        "elapsed": elapsed
    })

if __name__ == "__main__":
    app.run(debug=True)