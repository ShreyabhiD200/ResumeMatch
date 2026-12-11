
import { useRef, useState } from "react";

function ResumeUpload({ file, onFileChange }) {
  const inputRef = useRef(null);
  const [error, setError] = useState("");
  const [isDragging, setIsDragging] = useState(false);

  const validateFile = (selectedFile) => {
    setError("");

    if (!selectedFile) return;

    if (
      selectedFile.type !== "application/pdf" &&
      !selectedFile.name.toLowerCase().endsWith(".pdf")
    ) {
      setError("Please upload a PDF file only.");
      return;
    }

    if (selectedFile.size > 5 * 1024 * 1024) {
      setError("File size must not exceed 5 MB.");
      return;
    }

    if (selectedFile.size === 0) {
      setError("The selected file is empty.");
      return;
    }

    onFileChange(selectedFile);
  };

  const handleDrop = (event) => {
    event.preventDefault();
    setIsDragging(false);
    validateFile(event.dataTransfer.files[0]);
  };

  const removeFile = () => {
    onFileChange(null);
    setError("");

    if (inputRef.current) {
      inputRef.current.value = "";
    }
  };

  return (
    <section className="upload-section" id="analyzer">
      <div className="section-heading">
        <span className="step-number">01</span>
        <h2>Upload your resume</h2>
        <p>Start by uploading your latest resume.</p>
      </div>

      <div
        className={`upload-box ${isDragging ? "dragging" : ""}`}
        onDragOver={(e) => {
          e.preventDefault();
          setIsDragging(true);
        }}
        onDragLeave={() => setIsDragging(false)}
        onDrop={handleDrop}
      >
        {file ? (
          <div className="uploaded-file">
            <div className="file-icon">PDF</div>

            <div className="file-details">
              <strong>{file.name}</strong>
              <span>
                {(file.size / (1024 * 1024)).toFixed(2)} MB
              </span>
            </div>

            <button
              className="browse-button"
              type="button"
              onClick={() => inputRef.current.click()}
            >
              Replace
            </button>

            <button
              className="remove-file"
              onClick={removeFile}
              type="button"
            >
              Remove
            </button>
          </div>
        ) : (
          <>
            <div className="upload-icon">↑</div>

            <h3>Drag and drop your resume here</h3>

            <p>or</p>

            <button
              className="browse-button"
              type="button"
              onClick={() => inputRef.current.click()}
            >
              Browse Files
            </button>

            <span className="file-hint">
              PDF only · Maximum file size: 5 MB
            </span>
          </>
        )}

        <input
          ref={inputRef}
          type="file"
          accept=".pdf,application/pdf"
          hidden
          onChange={(e) => {
            validateFile(e.target.files[0]);
            e.target.value = "";
          }}
        />
      </div>

      {error && <p className="error-message">{error}</p>}
    </section>
  );
}

export default ResumeUpload;
