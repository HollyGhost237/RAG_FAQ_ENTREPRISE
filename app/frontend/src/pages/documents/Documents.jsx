import { useEffect, useState } from "react";
import { FileText, Loader2, Upload, Database } from "lucide-react";

import DashboardLayout from "../../layouts/DashboardLayout";
import {
  getDocumentStats,
  getDocuments,
  uploadDocument,
} from "../../services/document.service";

const formatSize = (bytes) => {
  if (!bytes) return "0 Ko";
  return `${(bytes / 1024).toFixed(1)} Ko`;
};

export default function Documents() {
  const [documents, setDocuments] = useState([]);
  const [stats, setStats] = useState({ documents: 0, chunks: 0 });
  const [selectedFile, setSelectedFile] = useState(null);
  const [accessLevel, setAccessLevel] = useState("all");
  const [isLoading, setIsLoading] = useState(true);
  const [isUploading, setIsUploading] = useState(false);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const loadData = async () => {
    setIsLoading(true);
    setError("");

    try {
      const [documentsData, statsData] = await Promise.all([
        getDocuments(),
        getDocumentStats(),
      ]);

      setDocuments(documentsData.documents || []);
      setStats(statsData);
    } catch {
      setError("Impossible de charger les documents depuis le backend.");
    } finally {
      setIsLoading(false);
    }
  };

  useEffect(() => {
    loadData();
  }, []);

  const handleUpload = async (event) => {
    event.preventDefault();

    if (!selectedFile) {
      setError("Choisis un fichier PDF avant de lancer l'indexation.");
      return;
    }

    setIsUploading(true);
    setError("");
    setMessage("");

    try {
      const result = await uploadDocument(selectedFile, accessLevel);
      setMessage(
        `${result.fichier} indexe avec ${result.chunks} chunks. Base totale: ${result.total_base} chunks.`
      );
      setSelectedFile(null);
      event.target.reset();
      await loadData();
    } catch {
      setError("L'indexation a echoue. Verifie que le backend et Ollama sont demarres.");
    } finally {
      setIsUploading(false);
    }
  };

  return (
    <DashboardLayout>
      <div className="space-y-6">
        <section className="grid grid-cols-1 gap-4 lg:grid-cols-3">
          <div className="rounded-lg border border-slate-200 bg-white p-5">
            <p className="text-sm text-slate-500">Documents PDF</p>
            <div className="mt-3 flex items-center justify-between">
              <strong className="text-3xl text-slate-900">{stats.documents}</strong>
              <FileText className="text-blue-600" size={30} />
            </div>
          </div>

          <div className="rounded-lg border border-slate-200 bg-white p-5">
            <p className="text-sm text-slate-500">Chunks indexes</p>
            <div className="mt-3 flex items-center justify-between">
              <strong className="text-3xl text-slate-900">{stats.chunks}</strong>
              <Database className="text-emerald-600" size={30} />
            </div>
          </div>

          <form
            onSubmit={handleUpload}
            className="rounded-lg border border-slate-200 bg-white p-5"
          >
            <label className="block text-sm font-medium text-slate-700">
              Ajouter un PDF au RAG
            </label>
            <input
              type="file"
              accept="application/pdf"
              onChange={(event) => setSelectedFile(event.target.files?.[0] || null)}
              className="mt-3 block w-full text-sm text-slate-600 file:mr-4 file:rounded-md file:border-0 file:bg-blue-50 file:px-4 file:py-2 file:text-blue-700"
            />
            <label className="mt-3 block text-sm font-medium text-slate-700">
              Niveau d’accès
            </label>
            <select
              value={accessLevel}
              onChange={(event) => setAccessLevel(event.target.value)}
              className="mt-2 block w-full rounded-md border border-slate-300 px-3 py-2 text-sm text-slate-700"
            >
              <option value="all">Tous les collaborateurs</option>
              <option value="collaborateur">Collaborateurs uniquement</option>
              <option value="directeur">Directeurs et administrateurs</option>
            </select>
            <button
              type="submit"
              disabled={isUploading}
              className="mt-4 flex w-full items-center justify-center gap-2 rounded-md bg-blue-600 px-4 py-2.5 font-medium text-white hover:bg-blue-700 disabled:cursor-not-allowed disabled:bg-blue-300"
            >
              {isUploading ? <Loader2 className="animate-spin" size={18} /> : <Upload size={18} />}
              {isUploading ? "Indexation..." : "Indexer le document"}
            </button>
          </form>
        </section>

        {message && (
          <div className="rounded-md border border-emerald-200 bg-emerald-50 px-4 py-3 text-emerald-700">
            {message}
          </div>
        )}

        {error && (
          <div className="rounded-md border border-red-200 bg-red-50 px-4 py-3 text-red-700">
            {error}
          </div>
        )}

        <section className="rounded-lg border border-slate-200 bg-white">
          <div className="border-b border-slate-200 px-5 py-4">
            <h2 className="text-lg font-semibold text-slate-900">Documents disponibles</h2>
          </div>

          {isLoading ? (
            <div className="flex items-center gap-2 px-5 py-8 text-slate-500">
              <Loader2 className="animate-spin" size={18} />
              Chargement des documents...
            </div>
          ) : documents.length === 0 ? (
            <p className="px-5 py-8 text-slate-500">
              Aucun document indexe pour le moment.
            </p>
          ) : (
            <div className="divide-y divide-slate-100">
              {documents.map((document) => (
                <div
                  key={document.filename}
                  className="flex items-center justify-between px-5 py-4"
                >
                  <div className="flex items-center gap-3">
                    <FileText className="text-blue-600" size={22} />
                    <div>
                      <p className="font-medium text-slate-900">{document.filename}</p>
                      <p className="text-sm text-slate-500">{formatSize(document.size)}</p>
                      <p className="text-xs uppercase tracking-wide text-slate-400">
                        Niveau: {document.access_level || "all"}
                      </p>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          )}
        </section>
      </div>
    </DashboardLayout>
  );
}
