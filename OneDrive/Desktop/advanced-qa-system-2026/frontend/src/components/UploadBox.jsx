import React, { useState } from "react";

export default function UploadBox({ onUpload }) {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleUpload = async () => {
    if (!file) return;
    setLoading(true);
    await onUpload(file);
    setLoading(false);
  };

  return (
    <div className="border border-slate-700 rounded-xl p-8 bg-slate-900 w-full max-w-md">
      <h2 className="text-xl font-semibold mb-4">
        Upload a Document
      </h2>

      <input
        type="file"
        accept=".pdf,.txt"
        onChange={(e) => setFile(e.target.files[0])}
        className="block w-full text-sm text-slate-300
          file:mr-4 file:py-2 file:px-4
          file:rounded-lg file:border-0
          file:bg-slate-800 file:text-slate-100
          hover:file:bg-slate-700"
      />

      <button
        onClick={handleUpload}
        disabled={!file || loading}
        className="mt-4 w-full bg-indigo-600 hover:bg-indigo-500 disabled:bg-slate-700 text-white py-2 rounded-lg transition"
      >
        {loading ? "Uploading..." : "Upload Document"}
      </button>
    </div>
  );
}
