import { useContext, useEffect, useMemo, useState } from "react";

import { Bot, Database, FileText, FolderOpen, Users } from "lucide-react";

import StatCard from "../../components/dashboard/StatCard";
import RecentActivity from "../../components/dashboard/RecentActivity";
import ServiceStatus from "../../components/dashboard/ServiceStatus";
import { AuthContext } from "../../contexts/AuthContext";
import DashboardLayout from "../../layouts/DashboardLayout";
import { getDocumentStats } from "../../services/document.service";

const dashboardCopy = {
  admin: {
    title: "Pilotage administrateur",
    description: "Gestion des documents, des utilisateurs et de l'assistant.",
  },
  directeur: {
    title: "Pilotage directeur",
    description: "Vue de synthese sur la base documentaire et l'activite RAG.",
  },
  collaborateur: {
    title: "Espace collaborateur",
    description: "Acces rapide a l'assistant et aux connaissances indexees.",
  },
};

export default function Dashboard() {
  const { user } = useContext(AuthContext);
  const [stats, setStats] = useState({
    documents: 0,
    chunks: 0,
  });

  useEffect(() => {
    getDocumentStats()
      .then(setStats)
      .catch(() => {
        setStats({ documents: 0, chunks: 0 });
      });
  }, []);

  const cards = useMemo(() => {
    const baseCards = [
      {
        title: "Documents",
        value: stats.documents,
        icon: FolderOpen,
        color: "text-blue-600",
        roles: ["admin", "directeur"],
      },
      {
        title: "Questions IA",
        value: "523",
        icon: Bot,
        color: "text-purple-600",
        roles: ["admin", "directeur", "collaborateur"],
      },
      {
        title: "Chunks",
        value: stats.chunks,
        icon: Database,
        color: "text-green-600",
        roles: ["admin", "directeur"],
      },
      {
        title: "Utilisateurs",
        value: "Admin",
        icon: Users,
        color: "text-orange-500",
        roles: ["admin"],
      },
      {
        title: "Role",
        value: user?.role || "-",
        icon: FileText,
        color: "text-slate-600",
        roles: ["collaborateur"],
      },
    ];

    return baseCards.filter((card) => card.roles.includes(user?.role));
  }, [stats, user?.role]);

  const copy = dashboardCopy[user?.role] || dashboardCopy.collaborateur;

  return (
    <DashboardLayout>
      <div className="mb-6">
        <h2 className="text-2xl font-semibold text-slate-900">{copy.title}</h2>
        <p className="mt-1 text-slate-500">{copy.description}</p>
      </div>

      <div className="mb-8 grid grid-cols-1 gap-6 md:grid-cols-2 xl:grid-cols-4">
        {cards.map((card) => (
          <StatCard
            key={card.title}
            title={card.title}
            value={card.value}
            icon={card.icon}
            color={card.color}
          />
        ))}
      </div>

      {user?.role === "collaborateur" ? (
        <section className="rounded-lg border border-slate-200 bg-white p-6">
          <h3 className="text-lg font-semibold text-slate-900">Assistant disponible</h3>
          <p className="mt-2 text-slate-500">
            Utilise l'assistant IA pour interroger les informations presentes dans les documents indexes.
          </p>
        </section>
      ) : (
        <div className="grid grid-cols-1 gap-6 xl:grid-cols-2">
          <RecentActivity />
          <ServiceStatus />
        </div>
      )}
    </DashboardLayout>
  );
}
