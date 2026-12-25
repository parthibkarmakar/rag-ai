import { useState } from "react";
import { uploadDocument } from "../services/api";

function DocumentUpload() {
  const [status, setStatus] = useState("");

  const handleFileUpload = async (event) => {
    const file = event.target.files[0];

    if (!file) return;

    try {
      setStatus("Uploading document...");

      const data = await uploadDocument(file);

      setStatus(data.message);
    } catch (error) {
      setStatus("Upload failed: " + error.message);
    }

    event.target.value = "";
  };

  return (
    <div className="bg-white border border-slate-200 rounded-xl p-6 mt-6">
      <h3 className="text-lg font-semibold text-slate-800">
        Upload Documents
      </h3>

      <p className="text-sm text-slate-500 mt-1">
        Upload PDF, DOCX, or TXT files to start asking questions.
      </p>

      <input
        type="file"
        accept=".pdf,.docx,.txt"
        onChange={handleFileUpload}
        className="mt-5 block w-full text-sm text-slate-600"
      />

      {status && (
        <p className="mt-4 text-sm text-blue-600">
          {status}
        </p>
      )}
    </div>
  );
}

export default DocumentUpload;