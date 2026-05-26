import React, { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [file, setFile] = useState(null);
  const [results, setResults] = useState([]);

  const handleUpload = async () => {
    const formData = new FormData();
    formData.append("file", file);

    const res = await axios.post("https://fact-check-app-9zpr.onrender.com/upload", formData);
    setResults(res.data);
  };

  return (
    <div className="container">
      <div className="card">
        <h2 className="title">Fact Check AI</h2>

        <input
          type="file"
          className="file-input"
          onChange={(e) => setFile(e.target.files[0])}
        />

        <button className="button" onClick={handleUpload}>
          Upload & Verify
        </button>

        <div className="result">
          {results.map((item, index) => (
            <div key={index} className="claim">
              <p><b>Claim:</b> {item.claim}</p>

              <p className={
                item.status === "Verified"
                  ? "verified"
                  : item.status === "Inaccurate"
                  ? "inaccurate"
                  : "false"
              }>
                Status: {item.status}
              </p>

              <p><b>Info:</b> {item.info}</p>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

export default App;