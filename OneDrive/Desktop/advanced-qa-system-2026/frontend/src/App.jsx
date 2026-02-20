import React, { useState } from "react";
import UploadBox from "./components/UploadBox";
import { uploadDocument } from "./api/upload";

export default function App() {
  const [documentId, setDocumentId] = useState(null);

  const handleUpload = async (file) => {
    try {
      const res = await uploadDocument(file);
      setDocumentId(res.document_id);
      alert("Document uploaded successfully!");
    } catch (err) {
      alert("Upload failed");
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 flex items-center justify-center">
      {!documentId ? (
        <UploadBox onUpload={handleUpload} />
      ) : (
        <div className="text-center">
          <h2 className="text-xl font-semibold mb-2">
            Document Ready ✅
          </h2>
          <p className="text-slate-400 text-sm">
            You can now ask questions
          </p>
        </div>
      )}
    </div>
  );
}
