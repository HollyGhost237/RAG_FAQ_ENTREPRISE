import { useEffect, useState } from "react";
import { Loader2, Plus, Save, Trash2 } from "lucide-react";

import DashboardLayout from "../../layouts/DashboardLayout";
import {
  createUser,
  deleteUser,
  getRoles,
  getUsers,
  updateUser,
} from "../../services/user.service";

const emptyForm = {
  first_name: "",
  last_name: "",
  email: "",
  password: "",
  role: "collaborateur",
  is_active: true,
};

export default function Users() {
  const [users, setUsers] = useState([]);
  const [roles, setRoles] = useState([]);
  const [form, setForm] = useState(emptyForm);
  const [isLoading, setIsLoading] = useState(true);
  const [isSaving, setIsSaving] = useState(false);
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");

  const loadData = async () => {
    setIsLoading(true);
    setError("");

    try {
      const [usersData, rolesData] = await Promise.all([getUsers(), getRoles()]);
      setUsers(usersData.users || []);
      setRoles(rolesData.roles || []);
    } catch {
      setError("Impossible de charger les utilisateurs.");
    } finally {
      setIsLoading(false);
    }
  };

  useEffect(() => {
    let isActive = true;

    const loadInitialData = async () => {
      try {
        const [usersData, rolesData] = await Promise.all([getUsers(), getRoles()]);

        if (!isActive) return;

        setUsers(usersData.users || []);
        setRoles(rolesData.roles || []);
      } catch {
        if (isActive) {
          setError("Impossible de charger les utilisateurs.");
        }
      } finally {
        if (isActive) {
          setIsLoading(false);
        }
      }
    };

    loadInitialData();

    return () => {
      isActive = false;
    };
  }, []);

  const handleCreate = async (event) => {
    event.preventDefault();
    setIsSaving(true);
    setError("");
    setMessage("");

    try {
      await createUser(form);
      setForm(emptyForm);
      setMessage("Utilisateur cree avec succes.");
      await loadData();
    } catch {
      setError("Creation impossible. Verifie les champs et l'email.");
    } finally {
      setIsSaving(false);
    }
  };

  const handleUserChange = async (user, payload) => {
    setError("");
    setMessage("");

    try {
      await updateUser(user.id, payload);
      setMessage("Utilisateur mis a jour.");
      await loadData();
    } catch {
      setError("Mise a jour impossible.");
    }
  };

  const handleDelete = async (user) => {
    setError("");
    setMessage("");

    try {
      await deleteUser(user.id);
      setMessage("Utilisateur supprime.");
      await loadData();
    } catch {
      setError("Suppression impossible.");
    }
  };

  return (
    <DashboardLayout>
      <div className="space-y-6">
        <section>
          <h2 className="text-2xl font-semibold text-slate-900">Gestion des utilisateurs</h2>
          <p className="mt-1 text-slate-500">
            Creation des comptes et attribution des roles admin, directeur ou collaborateur.
          </p>
        </section>

        <form
          onSubmit={handleCreate}
          className="grid grid-cols-1 gap-4 rounded-lg border border-slate-200 bg-white p-5 md:grid-cols-2 xl:grid-cols-6"
        >
          <input
            required
            value={form.first_name}
            placeholder="Prenom"
            onChange={(event) => setForm({ ...form, first_name: event.target.value })}
            className="rounded-md border border-slate-300 px-3 py-2.5"
          />
          <input
            required
            value={form.last_name}
            placeholder="Nom"
            onChange={(event) => setForm({ ...form, last_name: event.target.value })}
            className="rounded-md border border-slate-300 px-3 py-2.5"
          />
          <input
            required
            type="email"
            value={form.email}
            placeholder="Email"
            onChange={(event) => setForm({ ...form, email: event.target.value })}
            className="rounded-md border border-slate-300 px-3 py-2.5"
          />
          <input
            required
            type="password"
            value={form.password}
            placeholder="Mot de passe"
            onChange={(event) => setForm({ ...form, password: event.target.value })}
            className="rounded-md border border-slate-300 px-3 py-2.5"
          />
          <select
            value={form.role}
            onChange={(event) => setForm({ ...form, role: event.target.value })}
            className="rounded-md border border-slate-300 px-3 py-2.5"
          >
            {roles.map((role) => (
              <option key={role.name} value={role.name}>
                {role.name}
              </option>
            ))}
          </select>
          <button
            type="submit"
            disabled={isSaving}
            className="flex items-center justify-center gap-2 rounded-md bg-blue-600 px-4 py-2.5 font-medium text-white hover:bg-blue-700 disabled:bg-blue-300"
          >
            {isSaving ? <Loader2 className="animate-spin" size={18} /> : <Plus size={18} />}
            Creer
          </button>
        </form>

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
            <h3 className="text-lg font-semibold text-slate-900">Comptes</h3>
          </div>

          {isLoading ? (
            <div className="flex items-center gap-2 px-5 py-8 text-slate-500">
              <Loader2 className="animate-spin" size={18} />
              Chargement des utilisateurs...
            </div>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full text-left text-sm">
                <thead className="bg-slate-50 text-slate-500">
                  <tr>
                    <th className="px-5 py-3 font-medium">Utilisateur</th>
                    <th className="px-5 py-3 font-medium">Email</th>
                    <th className="px-5 py-3 font-medium">Role</th>
                    <th className="px-5 py-3 font-medium">Statut</th>
                    <th className="px-5 py-3 font-medium">Actions</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-100">
                  {users.map((user) => (
                    <tr key={user.id}>
                      <td className="px-5 py-4 font-medium text-slate-900">
                        {user.first_name} {user.last_name}
                      </td>
                      <td className="px-5 py-4 text-slate-600">{user.email}</td>
                      <td className="px-5 py-4">
                        <select
                          value={user.role}
                          onChange={(event) =>
                            handleUserChange(user, { role: event.target.value })
                          }
                          className="rounded-md border border-slate-300 px-3 py-2"
                        >
                          {roles.map((role) => (
                            <option key={role.name} value={role.name}>
                              {role.name}
                            </option>
                          ))}
                        </select>
                      </td>
                      <td className="px-5 py-4">
                        <label className="inline-flex items-center gap-2 text-slate-700">
                          <input
                            type="checkbox"
                            checked={user.is_active}
                            onChange={(event) =>
                              handleUserChange(user, { is_active: event.target.checked })
                            }
                          />
                          {user.is_active ? "Actif" : "Inactif"}
                        </label>
                      </td>
                      <td className="px-5 py-4">
                        <div className="flex gap-2">
                          <button
                            type="button"
                            onClick={() => handleUserChange(user, {})}
                            className="rounded-md border border-slate-200 p-2 text-slate-600 hover:bg-slate-50"
                            title="Sauvegarder"
                          >
                            <Save size={16} />
                          </button>
                          <button
                            type="button"
                            onClick={() => handleDelete(user)}
                            className="rounded-md border border-red-200 p-2 text-red-600 hover:bg-red-50"
                            title="Supprimer"
                          >
                            <Trash2 size={16} />
                          </button>
                        </div>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </section>
      </div>
    </DashboardLayout>
  );
}
