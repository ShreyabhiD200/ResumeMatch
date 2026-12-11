
function ResultsDashboard({ results }) {
  const matchedSkills = results.matched_skills || [];
  const missingSkills = results.missing_skills || [];
  const requiredSkills = results.required_skills || [];
  const preferredSkills = results.preferred_skills || [];
  const unspecifiedSkills = results.unspecified_job_skills || [];
  const recommendations = results.recommendations || [];

  return (
    <section className="results-section" id="results">

      {/* Section heading */}
      <div className="results-heading">
        <div>
          <span className="step-number">03</span>
          <h2>Analysis overview</h2>
          <p>Here are the results of your resume analysis.</p>
        </div>
      </div>

      {/* Text similarity score */}
      <div className="score-card">
        <div className="score-circle">
          <span>{results.match_score}%</span>
        </div>

        <div>
          <h3>Text Similarity Score</h3>
          <p>
            This score measures the textual similarity between
            your resume and the job description. It is not a
            measure of your hiring probability.
          </p>
        </div>
      </div>

      {/* Skill coverage score */}
      <div className="score-card">
        <div className="score-circle">
          <span>{results.skill_coverage}%</span>
        </div>

        <div>
          <h3>Skill Coverage</h3>
          <p>
            This represents the percentage of detected skills
            in the job description that were also detected
            in your resume. It does not measure proficiency.
          </p>
        </div>
      </div>

      {/* Matched and missing skills */}
      <div className="skills-grid">

        <div className="skill-card">
          <h3>✓ Matched Skills</h3>

          <ul className="matched-skills">
            {matchedSkills.length > 0 ? (
              matchedSkills.map((skill) => (
                <li key={skill}>{skill}</li>
              ))
            ) : (
              <li>No matching skills detected.</li>
            )}
          </ul>
        </div>

        <div className="skill-card">
          <h3>＋ Missing Skills</h3>

          <ul className="missing-skills">
            {missingSkills.length > 0 ? (
              missingSkills.map((skill) => (
                <li key={skill}>{skill}</li>
              ))
            ) : (
              <li>No missing skills detected.</li>
            )}
          </ul>
        </div>

      </div>

      {/* Job requirement categories */}
      <div className="skills-grid">

        <div className="skill-card">
          <h3>Required Skills</h3>

          <ul className="missing-skills">
            {requiredSkills.length > 0 ? (
              requiredSkills.map((skill) => (
                <li key={skill}>{skill}</li>
              ))
            ) : (
              <li>No explicitly required skills detected.</li>
            )}
          </ul>
        </div>

        <div className="skill-card">
          <h3>Preferred Skills</h3>

          <ul className="matched-skills">
            {preferredSkills.length > 0 ? (
              preferredSkills.map((skill) => (
                <li key={skill}>{skill}</li>
              ))
            ) : (
              <li>No preferred skills detected.</li>
            )}
          </ul>
        </div>

      </div>

      {/* Unspecified skills */}
      <div className="skill-card">
        <h3>Other Job Skills</h3>

        <p>
          These skills were detected in the job description,
          but their requirement category could not be determined.
        </p>

        <ul>
          {unspecifiedSkills.length > 0 ? (
            unspecifiedSkills.map((skill) => (
              <li key={skill}>{skill}</li>
            ))
          ) : (
            <li>No unspecified skills detected.</li>
          )}
        </ul>
      </div>

      {/* Recommendations */}
      <div className="recommendations-card">
        <h3>Recommendations</h3>

        <ul>
          {recommendations.length > 0 ? (
            recommendations.map((recommendation, index) => (
              <li key={index}>{recommendation}</li>
            ))
          ) : (
            <li>No recommendations available.</li>
          )}
        </ul>
      </div>

      {/* Disclaimer */}
      <p className="results-disclaimer">
        Note: Skill detection and requirement classification
        are keyword-based. Review the results manually before
        making decisions about your resume.
      </p>

    </section>
  );
}

export default ResultsDashboard;
