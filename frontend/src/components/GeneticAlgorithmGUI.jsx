import { useState } from "react";
import { Line } from "react-chartjs-2";
import Chart from "chart.js/auto";

function GeneticAlgorithmGUI() {
  const [population, setPopulation] = useState(50);
  const [generations, setGenerations] = useState(50);
  const [selection, setSelection] = useState("roulette");
  const [crossover, setCrossover] = useState("one_point");
  const [mutation, setMutation] = useState("one_point");

  const [solution, setSolution] = useState(null);
  const [history, setHistory] = useState([]);

  const runAlgorithm = async () => {
    const response = await fetch("http://localhost:5000/run", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        population,
        generations,
        selection,
        crossover,
        mutation,
      }),
    });

    const data = await response.json();
    setSolution(data.solution);
    setHistory(data.history);
  };

  return (
    <div>
      <div>
        Population:
        <input
          type="number"
          value={population}
          onChange={(e) => setPopulation(Number(e.target.value))}
        />
      </div>

      <div>
        Generations:
        <input
          type="number"
          value={generations}
          onChange={(e) => setGenerations(Number(e.target.value))}
        />
      </div>

      <div>
        Selection:
        <select onChange={(e) => setSelection(e.target.value)}>
          <option value="roulette">roulette</option>
          <option value="tournament">tournament</option>
        </select>
      </div>

      <div>
        Crossover:
        <select onChange={(e) => setCrossover(e.target.value)}>
          <option value="one_point">one_point</option>
          <option value="two_point">two_point</option>
          <option value="uniform">uniform</option>
        </select>
      </div>

      <div>
        Mutation:
        <select onChange={(e) => setMutation(e.target.value)}>
          <option value="one_point">one_point</option>
          <option value="boundary">boundary</option>
        </select>
      </div>

      <button onClick={runAlgorithm}>Run</button>

      {solution && (
        <div>
          <h3>Best solution: {solution.join(", ")}</h3>

          <Line
            data={{
              labels: history.map((_, i) => i),
              datasets: [
                {
                  label: "Fitness",
                  data: history,
                },
              ],
            }}
          />
        </div>
      )}
    </div>
  );
}

export default GeneticAlgorithmGUI;