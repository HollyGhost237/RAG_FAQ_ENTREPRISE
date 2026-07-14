import { useContext, useEffect, useMemo, useState } from "react";
import { Bot, Loader2, Send, Trash2, User } from "lucide-react";

import DashboardLayout from "../../layouts/DashboardLayout";
import { AuthContext } from "../../contexts/AuthContext";
import { askQuestion } from "../../services/chat.service";

export default function Chat() {
  const { user } = useContext(AuthContext);
  const storageKey = useMemo(() => `digiplus-chat-${user?.id || "guest"}`, [user?.id]);
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState(() => {
    const savedMessages = localStorage.getItem(storageKey);
    return savedMessages ? JSON.parse(savedMessages) : [];
  });
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    localStorage.setItem(storageKey, JSON.stringify(messages));
  }, [messages, storageKey]);

  const handleSubmit = async (event) => {
    event.preventDefault();

    const cleanQuestion = question.trim();
    if (!cleanQuestion) return;

    setMessages((current) => [
      ...current,
      { role: "user", content: cleanQuestion },
    ]);
    setQuestion("");
    setIsLoading(true);
    setError("");

    try {
      const response = await askQuestion(cleanQuestion);
      setMessages((current) => [
        ...current,
        {
          role: "assistant",
          content: response.reponse,
          sources: response.sources || [],
        },
      ]);
    } catch {
      setError("Impossible d'obtenir une reponse du RAG. Verifie le backend et Ollama.");
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <DashboardLayout>
      <div className="flex h-[calc(100vh-12rem)] flex-col rounded-lg border border-slate-200 bg-white sm:h-[calc(100vh-10rem)]">
        <div className="border-b border-slate-200 px-5 py-4">
          <div className="flex items-center justify-between gap-4">
            <div>
              <h2 className="text-lg font-semibold text-slate-900">Assistant RAG</h2>
              <p className="text-sm text-slate-500">
                Pose une question sur les documents indexes.
              </p>
            </div>
            <button
              type="button"
              onClick={() => setMessages([])}
              className="flex items-center gap-2 rounded-md border border-slate-200 px-3 py-2 text-sm text-slate-600 hover:bg-slate-50"
            >
              <Trash2 size={16} />
              Effacer
            </button>
          </div>
        </div>

        <div className="flex-1 space-y-4 overflow-auto px-5 py-5">
          {messages.length === 0 && (
            <div className="rounded-lg border border-dashed border-slate-300 p-6 text-slate-500">
              Ajoute d'abord des PDF dans Documents, puis demande a l'IA de retrouver les informations.
            </div>
          )}

          {messages.map((message, index) => {
            const isUser = message.role === "user";
            const Icon = isUser ? User : Bot;

            return (
              <div
                key={`${message.role}-${index}`}
                className={`flex gap-3 ${isUser ? "justify-end" : "justify-start"}`}
              >
                {!isUser && (
                  <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-md bg-slate-100 text-slate-700">
                    <Icon size={18} />
                  </div>
                )}

                <div
                  className={`max-w-3xl rounded-lg px-4 py-3 ${
                    isUser
                      ? "bg-blue-600 text-white"
                      : "border border-slate-200 bg-slate-50 text-slate-800"
                  }`}
                >
                  <p className="whitespace-pre-wrap">{message.content}</p>

                  {!isUser && message.sources?.length > 0 && (
                    <div className="mt-3 flex flex-wrap gap-2">
                      {message.sources.map((source, sourceIndex) => (
                        <span
                          key={`${source.source}-${source.page}-${sourceIndex}`}
                          className="rounded-md bg-white px-2 py-1 text-xs text-slate-600"
                        >
                          {source.source} - page {source.page}
                        </span>
                      ))}
                    </div>
                  )}
                </div>
              </div>
            );
          })}

          {isLoading && (
            <div className="flex items-center gap-2 text-slate-500">
              <Loader2 className="animate-spin" size={18} />
              Recherche dans les documents...
            </div>
          )}

          {error && (
            <div className="rounded-md border border-red-200 bg-red-50 px-4 py-3 text-red-700">
              {error}
            </div>
          )}
        </div>

        <form onSubmit={handleSubmit} className="border-t border-slate-200 p-4">
          <div className="flex flex-col gap-3 sm:flex-row">
            <input
              value={question}
              onChange={(event) => setQuestion(event.target.value)}
              placeholder="Ex: Combien coute le serveur par mois ?"
              className="min-w-0 flex-1 rounded-md border border-slate-300 px-4 py-3 focus:border-blue-500 focus:outline-none focus:ring-2 focus:ring-blue-100"
            />
            <button
              type="submit"
              disabled={isLoading || !question.trim()}
              className="flex items-center justify-center gap-2 rounded-md bg-blue-600 px-5 py-3 font-medium text-white hover:bg-blue-700 disabled:cursor-not-allowed disabled:bg-blue-300"
            >
              <Send size={18} />
              Envoyer
            </button>
          </div>
        </form>
      </div>
    </DashboardLayout>
  );
}
