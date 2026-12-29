import { useState, useEffect } from 'react'
import './App.css'

function App() {

  const [health, setHealth] = useState("");
  const [error, setError] = useState("")

  useEffect(() => {
    async function loadMessage() {
      try {
        const response = await fetch("http://localhost:8000/health");
        if (!response.ok){
          throw new Error(`Response Status: ${response.status}`);
        }

        const result: {health: string} = await response.json();
        setHealth(result.health);
      } catch (err) {
        console.error(err)

        setError("Couldn't reach server")
      }
    }

    loadMessage();
  }, []);

  if (error !== ""){
    return <p>{error}</p>
  }

  return (
    <p>{health === '' ? 'Loading...' : health}</p>  
  )

}

export default App
