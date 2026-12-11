
import { useState } from "react";

import Navbar from "./components/Navbar";
import Hero from "./components/Hero";
import ResumeUpload from "./components/ResumeUpload";
import JobDescription from "./components/JobDescription";
import ResultsDashboard from "./components/ResultsDashboard";

import "./App.css";

function App() {
  const [resume, setResume] = useState(null);
  const [jobDescription, setJobDescription] = useState("");
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState(null);
  const [error, setError] = useState("");

  const handleAnalyze = async () => {
    if (!resume || !jobDescription.trim()) return;

    setLoading(true);
    setResults(null);
    setError("");

    try {
      const formData = new FormData();
      formData.append("resume", resume);
      formData.append("job_description", jobDescription);

      const response = await fetch("http://localhost:8000/analyze", {
        method: "POST",
        body: formData,
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Something went wrong. Please try again.");
      }

      setResults(data);
    } catch (err) {
      setError(
        err.message || "Unable to connect to the server. Please try again."
      );
    } finally {
      setLoading(false);
    }
  };

  const canAnalyze = resume && jobDescription.trim().length > 0;

  return (
    <>
      <Navbar />

      <main>
        <Hero />

        <div className="analyzer-container">
          <div className="analyzer-heading">
            <h2>Let's improve your resume.</h2>
            <p>
              Provide your resume and target job description
              to get started.
            </p>
          </div>

          <ResumeUpload
            file={resume}
            onFileChange={setResume}
          />

          <JobDescription
            value={jobDescription}
            onChange={setJobDescription}
          />

          <div className="analyze-container">
            <button
              className="analyze-button"
              onClick={handleAnalyze}
              disabled={!canAnalyze || loading}
            >
              {loading ? "Analyzing..." : "Analyze Resume →"}
            </button>

            <p>
              Your resume and job description are required.
            </p>
          </div>

          {error && (
            <p className="error-message" role="alert">
              {error}
            </p>
          )}

          {results && <ResultsDashboard results={results} />}
        </div>
      </main>

      <footer className="footer" id="about">
        <h3>ResumeMatch</h3>
        <p>Helping you take the next step in your career.</p>
        <span>© 2026 ResumeMatch.</span>
      </footer>
    </>
  );
}

export default App;
