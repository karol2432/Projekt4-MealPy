import { useState, useEffect } from "react";
import { Line } from "react-chartjs-2";
import Chart from "chart.js/auto";

const styles = {
 pageWrapper: {
    // Brak margin i paddingu, który mógłby tworzyć paski
    margin: 0,
    padding: '40px 0', 
    textAlign: 'center',
    minHeight: '100vh',
    width: '100%',
    backgroundColor: '#1abc9c', // Ten sam kolor morski
    display: 'flex',
    flexDirection: 'column',
    alignItems: 'center',
    boxSizing: 'border-box'
  },
  title: {
    textAlign: 'center',
    color: '#2e2e4e', // Biały napis będzie super wyglądał na morskim
    marginBottom: '20px',
    textTransform: 'uppercase',
    letterSpacing: '2px',
    fontSize: '28px',
    textShadow: '1px 1px 2px rgba(0,0,0,0.2)' // Lekki cień dla czytelności
  },
  container: {
    maxWidth: '900px',
    width: '90%',
    padding: '30px',
    backgroundColor: '#ffffff', // Biała karta zostaje dla kontrastu
    borderRadius: '8px',
    boxShadow: '0 10px 25px rgba(0,0,0,0.2)',
    color: '#333'
  },
  section: {
    display: 'grid',
    gridTemplateColumns: '1fr 1fr',
    gap: '15px',
    marginBottom: '20px',
    padding: '15px',
    backgroundColor: '#f4f4f4',
    borderRadius: '4px',
    border: '1px solid #ddd'
  },
  label: {
    display: 'block',
    marginBottom: '5px',
    fontWeight: 'bold',
    fontSize: '13px'
  },
  input: {
    padding: '8px',
    borderRadius: '4px',
    border: '1px solid #ccc',
    width: '100%',
    boxSizing: 'border-box'
  },
  button: {
    width: '100%',
    padding: '12px',
    backgroundColor: '#2e2e4e',
    color: 'white',
    border: 'none',
    borderRadius: '4px',
    fontSize: '16px',
    fontWeight: 'bold',
    cursor: 'pointer',
    transition: 'background 0.2s'
  },
  resultCard: {
    marginTop: '25px',
    padding: '20px',
    backgroundColor: '#fff',
    borderRadius: '4px',
    borderLeft: '5px solid #1a1a2e',
    boxShadow: '0 2px 5px rgba(0,0,0,0.1)'
  }
};

function GeneticAlgorithmGUI() {
  const [population, setPopulation] = useState(50);
  const [generations, setGenerations] = useState(50);
  const [sigma, setSigma] = useState(0.1); 
  const [alpha, setAlpha] = useState(0.3); 
  const [beta, setBeta] = useState(0.3);
  const [nVars, setNVars] = useState(2);   

  const [selection, setSelection] = useState("roulette");
  const [crossover, setCrossover] = useState("arithmetic");
  const [mutation, setMutation] = useState("gauss");

  const [eliteSize, setEliteSize] = useState(2);
  const [useInversion, setUseInversion] = useState(false);
  const [maximize, setMaximize] = useState(false);
  const [elapsed, setElapsed] = useState(null);

  const [solution, setSolution] = useState(null);
  const [history, setHistory] = useState([]);

  useEffect(() => {
    document.body.style.backgroundColor = '#1abc9c';
    return () => { document.body.style.backgroundColor = null; };
  }, []);

  const runAlgorithm = async () => {
    const response = await fetch("http://127.0.0.1:5000/run", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        population, generations, n_vars: nVars, alpha, beta, sigma,
        selection, crossover, mutation, elite_size: eliteSize,
        use_inversion: useInversion, maximize
      }),
    });
    const data = await response.json();
    setSolution(data.solution);
    setHistory(data.history);
    setElapsed(data.elapsed);
  };

  const saveResults = () => {
    const data = { solution, history, elapsed, config: { population, generations, selection, crossover, mutation, nVars, sigma, alpha, beta, eliteSize, useInversion, maximize } };
    const blob = new Blob([JSON.stringify(data, null, 2)], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url; a.download = "results.json"; a.click();
  };

  return (
    <div style={styles.pageWrapper}>
      <div style={styles.container}>
        <h2 style={styles.title}>Genetic Algorithm</h2>

        <div style={styles.section}>
          <div>
            <label style={styles.label}>Number of Variables:</label>
            <input style={styles.input} type="number" value={nVars} onChange={(e) => setNVars(Number(e.target.value))} />
          </div>
          <div>
            <label style={styles.label}>Population Size:</label>
            <input style={styles.input} type="number" value={population} onChange={(e) => setPopulation(Number(e.target.value))} />
          </div>
          <div>
            <label style={styles.label}>Generations:</label>
            <input style={styles.input} type="number" value={generations} onChange={(e) => setGenerations(Number(e.target.value))} />
          </div>
          <div>
            <label style={styles.label}>Elite Size:</label>
            <input style={styles.input} type="number" value={eliteSize} onChange={(e) => setEliteSize(Number(e.target.value))} />
          </div>
        </div>

        <div style={styles.section}>
          <div>
            <label style={styles.label}>Selection:</label>
            <select style={styles.input} value={selection} onChange={(e) => setSelection(e.target.value)}>
              <option value="roulette">Roulette</option>
              <option value="tournament">Tournament</option>
              <option value="best">Best</option>
            </select>
          </div>
          <div>
            <label style={styles.label}>Crossover:</label>
            <select style={styles.input} value={crossover} onChange={(e) => setCrossover(e.target.value)}>
              <option value="arithmetic">Arithmetic</option>
              <option value="average">Average</option>
              <option value="linear">Linear</option>
              <option value="blx_alpha">BLX-Alpha</option>
              <option value="blx_alpha_beta">BLX-Alpha-Beta</option>
            </select>
          </div>
        </div>

        <div style={styles.section}>
          <div>
            <label style={styles.label}>Mutation:</label>
            <select style={styles.input} value={mutation} onChange={(e) => setMutation(e.target.value)}>
              <option value="gauss">Gauss</option>
              <option value="uniform">Uniform</option>
            </select>
          </div>
          <div>
            <label style={styles.label}>Sigma:</label>
            <input style={styles.input} type="number" step="0.1" value={sigma} onChange={(e) => setSigma(Number(e.target.value))} />
          </div>
          
          {(crossover === "arithmetic" || crossover.includes("blx")) && (
            <div>
              <label style={styles.label}>Alpha:</label>
              <input style={styles.input} type="number" step="0.1" value={alpha} onChange={(e) => setAlpha(Number(e.target.value))} />
            </div>
          )}

          {crossover === "blx_alpha_beta" && (
            <div>
              <label style={styles.label}>Beta:</label>
              <input style={styles.input} type="number" step="0.1" value={beta} onChange={(e) => setBeta(Number(e.target.value))} />
            </div>
          )}
        </div>

        <div style={{...styles.section, gridTemplateColumns: '1fr 1fr'}}>
          <div style={{display: 'flex', alignItems: 'center', gap: '10px'}}>
            <input type="checkbox" checked={useInversion} onChange={(e) => setUseInversion(e.target.checked)} />
            <label style={{fontSize: '13px', fontWeight: 'bold'}}>Inversion</label>
          </div>
          <div style={{display: 'flex', alignItems: 'center', gap: '10px'}}>
            <input type="checkbox" checked={maximize} onChange={(e) => setMaximize(e.target.checked)} />
            <label style={{fontSize: '13px', fontWeight: 'bold'}}>Maximize</label>
          </div>
        </div>

        <button 
          style={styles.button} 
          onClick={runAlgorithm}
          onMouseOver={(e) => e.target.style.backgroundColor = '#3e3e5e'}
          onMouseOut={(e) => e.target.style.backgroundColor = '#2e2e4e'}
        >
          Run Algorithm
        </button>

        {solution && (
          <div style={styles.resultCard}>
            <h3 style={{marginTop: 0}}>Results</h3>
            <p style={{fontSize: '14px'}}><strong>Best solution:</strong> {solution.map(v => v.toFixed(6)).join(" | ")}</p>
            <p style={{fontSize: '14px'}}><strong>Time:</strong> {elapsed?.toFixed(4)}s</p>
            <button onClick={saveResults} style={{...styles.button, padding: '5px', width: 'auto', fontSize: '12px'}}>Save JSON</button>
            
            <div style={{marginTop: '20px'}}>
              <Line
                data={{
                  labels: history.map((_, i) => i),
                  datasets: [{
                    label: maximize ? "Fitness" : "Value",
                    data: history,
                    borderColor: "#1a1a2e",
                    backgroundColor: "rgba(26, 26, 46, 0.1)",
                    fill: true,
                    tension: 0.1
                  }]
                }}
              />
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default GeneticAlgorithmGUI;