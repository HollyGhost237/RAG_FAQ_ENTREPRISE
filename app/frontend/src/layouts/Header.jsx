import { useContext } from "react";
import { Bell, Search } from "lucide-react";

import { AuthContext } from "../contexts/AuthContext";

const roleLabels = {
  admin: "Administrateur",
  directeur: "Directeur",
  collaborateur: "Collaborateur",
};

export default function Header() {
  const { user } = useContext(AuthContext);
  const firstName = user?.first_name || "Utilisateur";
  const initials = `${user?.first_name?.[0] || ""}${user?.last_name?.[0] || ""}` || "U";

  return (
    <header className="mb-8 flex items-center justify-between">
      <div>
        <h1 className="text-3xl font-bold text-slate-800">Bonjour {firstName}</h1>
        <p className="mt-1 text-slate-500">Bienvenue sur DigiPlus Knowledge Hub</p>
      </div>

      <div className="flex items-center gap-4">
        <div className="relative">
          <Search size={18} className="absolute left-3 top-3 text-slate-400" />
          <input
            type="text"
            placeholder="Rechercher..."
            className="w-72 rounded-md border border-slate-300 py-2.5 pl-10 pr-4 focus:outline-none focus:ring-2 focus:ring-blue-500"
          />
        </div>

        <button className="relative rounded-md border border-slate-200 bg-white p-3 hover:bg-slate-100">
          <Bell size={20} />
        </button>

        <div className="flex items-center gap-3">
          <div className="flex h-11 w-11 items-center justify-center rounded-full bg-blue-600 font-bold text-white">
            {initials.toUpperCase()}
          </div>
          <div>
            <p className="font-semibold">{firstName}</p>
            <p className="text-sm text-slate-500">
              {roleLabels[user?.role] || user?.role || "Utilisateur"}
            </p>
          </div>
        </div>
      </div>
    </header>
  );
}
