
function JobDescription({ value, onChange }) {
  return (
    <section className="job-section" id="how-it-works">
      <div className="section-heading">
        <span className="step-number">02</span>
        <h2>Job description</h2>
        <p>Paste the job description you're targeting.</p>
      </div>

      <div className="textarea-container">
        <textarea
          placeholder="Paste the job description here..."
          value={value}
          onChange={(e) => onChange(e.target.value)}
          maxLength={5000}
        />

        <div className="textarea-footer">
          <span>{value.length}/5000 characters</span>

          <button
            type="button"
            onClick={() => onChange("")}
            disabled={!value}
          >
            Clear
          </button>
        </div>
      </div>
    </section>
  );
}

export default JobDescription;
