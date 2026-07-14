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
    <header className="mb-4 flex flex-col gap-4 border-b border-slate-200 bg-white px-4 py-4 sm:px-6 lg:mb-8 lg:flex-row lg:items-center lg:justify-between lg:px-8">
      <div>
        <h1 className="text-2xl font-bold text-slate-800 sm:text-3xl">Bonjour {firstName}</h1>
        <p className="mt-1 text-sm text-slate-500 sm:text-base">Bienvenue sur DigiPlus Knowledge Hub</p>
      </div>

      <div className="flex flex-col gap-3 sm:flex-row sm:items-center">
        <div className="relative w-full sm:w-64 lg:w-72">
          <Search size={18} className="absolute left-3 top-3 text-slate-400" />
          <input
            type="text"
            placeholder="Rechercher..."
            className="w-full rounded-md border border-slate-300 py-2.5 pl-10 pr-4 focus:outline-none focus:ring-2 focus:ring-blue-500"
          />
        </div>

        <div className="flex items-center gap-3">
          <button className="relative rounded-md border border-slate-200 bg-white p-3 hover:bg-slate-100">
            <Bell size={20} />
          </button>

          <div className="flex items-center gap-3">
            <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-full bg-blue-600 font-bold text-white">
              {initials.toUpperCase()}
            </div>
            <div className="min-w-0">
              <p className="truncate font-semibold">{firstName}</p>
              <p className="truncate text-sm text-slate-500">
                {roleLabels[user?.role] || user?.role || "Utilisateur"}
              </p>
            </div>
          </div>
        </div>
      </div>
    </header>
  );
}
