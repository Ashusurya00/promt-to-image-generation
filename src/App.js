import { useState } from "react";

function App() {
  const [prompt, setPrompt] = useState("");
  const [img, setImg] = useState("");

  const generate = async () => {
    const res = await fetch("http://localhost:8000/generate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ prompt })
    });
    const data = await res.json();
    setImg("http://localhost:8000/" + data.image_path);
  };

  return (
    <div className="p-6">
      <input type="text" placeholder="Enter prompt" value={prompt}
        onChange={(e) => setPrompt(e.target.value)} />
      <button onClick={generate}>Generate</button>
      {img && <img src={img} alt="generated" />}
    </div>
  );
}

export default App;
