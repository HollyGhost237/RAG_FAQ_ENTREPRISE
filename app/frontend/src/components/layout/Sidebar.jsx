import { useContext } from "react";
import { NavLink } from "react-router-dom";

import {
  Bot,
  FolderOpen,
  LayoutDashboard,
  LogOut,
  Settings,
  Users,
} from "lucide-react";

import { AuthContext } from "../../contexts/AuthContext";

const menus = [
  {
    name: "Dashboard",
    path: "/dashboard",
    icon: LayoutDashboard,
    roles: ["admin", "directeur", "collaborateur"],
  },
  {
    name: "Documents",
    path: "/documents",
    icon: FolderOpen,
    roles: ["admin"],
  },
  {
    name: "Assistant IA",
    path: "/chat",
    icon: Bot,
    roles: ["admin", "directeur", "collaborateur"],
  },
  {
    name: "Utilisateurs",
    path: "/users",
    icon: Users,
    roles: ["admin"],
  },
  {
    name: "Parametres",
    path: "/settings",
    icon: Settings,
    roles: ["admin", "directeur", "collaborateur"],
  },
];

export default function Sidebar() {
  const { logout, user } = useContext(AuthContext);
  const visibleMenus = menus.filter((menu) => menu.roles.includes(user?.role));

  return (
    <aside className="flex h-screen w-64 flex-col border-r border-slate-200 bg-white">
      <div className="flex h-20 items-center border-b px-6">
        <div>
          <h1 className="text-2xl font-bold text-blue-600">DigiPlus AI</h1>
          <p className="text-sm text-slate-500">Knowledge Hub</p>
        </div>
      </div>

      <nav className="flex-1 space-y-2 px-4 py-6">
        {visibleMenus.map((menu) => {
          const Icon = menu.icon;

          return (
            <NavLink
              key={menu.path}
              to={menu.path}
              className={({ isActive }) =>
                `flex items-center gap-3 rounded-md px-4 py-3 transition ${
                  isActive
                    ? "bg-blue-600 text-white shadow-sm"
                    : "text-slate-700 hover:bg-slate-100"
                }`
              }
            >
              <Icon size={20} />
              <span className="font-medium">{menu.name}</span>
            </NavLink>
          );
        })}
      </nav>

      <div className="border-t p-4">
        <button
          onClick={logout}
          className="flex w-full items-center justify-center gap-2 rounded-md bg-red-50 py-3 text-red-600 transition hover:bg-red-100"
        >
          <LogOut size={18} />
          Deconnexion
        </button>
      </div>
    </aside>
  );
}
