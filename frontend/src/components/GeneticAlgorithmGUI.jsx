import { useState } from "react";
import { Line } from "react-chartjs-2";
import Chart from "chart.js/auto";

function GeneticAlgorithmGUI() {
  const [population, setPopulation] = useState(50);
  const [generations, setGenerations] = useState(50)
  
  const [sigma, setSigma] = useState(0.1); 
  const [alpha, setAlpha] = useState(0.5); 
  const [nVars, setNVars] = useState(2);   

  const [selection, setSelection] = useState("roulette");
  const [crossover, setCrossover] = useState("one_point");
  const [mutation, setMutation] = useState("one_point");

  const [eliteSize, setEliteSize] = useState(2);
  const [useInversion, setUseInversion] = useState(false);
  const [maximize, setMaximize] = useState(false);
  const [elapsed, setElapsed] = useState(null);

  const [solution, setSolution] = useState(null);
  const [history, setHistory] = useState([]);

  const runAlgorithm = async () => {
    const response = await fetch("/run", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        population,
        generations,
        n_vars: nVars, 
        alpha,        
        sigma,         
        selection,
        crossover,
        mutation,
        elite_size: eliteSize,
        use_inversion: useInversion,
        maximize
      }),
    });

    const data = await response.json();
    setSolution(data.solution);
    setHistory(data.history);
    setElapsed(data.elapsed);
  };

  const saveResults = () => {
    const data = {
      solution,
      history,
      elapsed,
      config: { population, generations, selection, crossover, mutation, nVars, sigma, alpha, eliteSize, useInversion, maximize }    };
    const blob = new Blob([JSON.stringify(data, null, 2)], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "results.json";
    a.click();
  };

  return (
    <div>

      <div>
        Number of Variables:
        <input 
          type="number" 
          value={nVars} 
          onChange={(e) => setNVars(Number(e.target.value))} 
        />
      </div>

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
          <option value="best">best</option> 
        </select>
      </div>

      <div>
        Crossover:
        <select onChange={(e) => setCrossover(e.target.value)}>
          <option value="arithmetic">arithmetic</option>
          <option value="average">average</option>
        </select>
      </div>

      <div>
        Alpha Parameter (crossover):
        <input 
          type="number" 
          step="0.1" 
          value={alpha} 
          onChange={(e) => setAlpha(Number(e.target.value))} 
        />
      </div>

      <div>
        Mutation:
        <select onChange={(e) => setMutation(e.target.value)}>
          <option value="gauss">gauss</option>
          <option value="uniform">uniform</option>
        </select>
      </div>

      <div>
        Sigma Parameter (mutation):
        <input 
          type="number" 
          step="0.1" 
          value={sigma} 
          onChange={(e) => setSigma(Number(e.target.value))} 
        />
      </div>

      <div>
        Elite size:
        <input 
        type="number" 
        value={eliteSize} 
        onChange={(e) => setEliteSize(Number(e.target.value))} 
        />
      </div>

      <div>
        Inversion: 
        <input 
        type="checkbox" 
        checked={useInversion} 
        onChange={(e) => setUseInversion(e.target.checked)} 
        />
      </div>

      <div>
        Maximize: 
        <input 
        type="checkbox" 
        checked={maximize} 
        onChange={(e) => setMaximize(e.target.checked)} 
        />
      </div>

      <button onClick={runAlgorithm}>Run</button>

      {solution && (
        <div>
          <h3>Best solution: {solution.join(", ")}</h3>
          {elapsed !== null && <p>Czas obliczeń: {elapsed.toFixed(3)}s</p>}
          <button onClick={saveResults}>Zapisz wyniki</button>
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