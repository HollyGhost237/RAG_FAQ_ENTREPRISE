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
    <aside className="w-full border-b border-slate-200 bg-white lg:h-screen lg:w-64 lg:flex lg:flex-col lg:border-b-0 lg:border-r">
      <div className="flex h-20 items-center border-b px-6">
        <div>
          <h1 className="text-2xl font-bold text-blue-600">DigiPlus AI</h1>
          <p className="text-sm text-slate-500">Knowledge Hub</p>
        </div>
      </div>

      <nav className="flex flex-wrap gap-2 px-4 py-4 lg:flex-1 lg:flex-col lg:space-y-2 lg:px-4 lg:py-6">
        {visibleMenus.map((menu) => {
          const Icon = menu.icon;

          return (
            <NavLink
              key={menu.path}
              to={menu.path}
              className={({ isActive }) =>
                `flex items-center justify-center gap-3 rounded-md px-3 py-3 transition sm:px-4 lg:justify-start ${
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

      <div className="border-t p-4 lg:mt-auto">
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
