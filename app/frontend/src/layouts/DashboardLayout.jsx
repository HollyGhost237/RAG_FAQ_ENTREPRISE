import Sidebar from "../components/layout/Sidebar";
import Header from "./Header";

export default function DashboardLayout({ children }) {
  return (
    <div className="flex min-h-screen flex-col bg-slate-100 lg:flex-row">
      <Sidebar />

      <div className="flex min-h-screen flex-1 flex-col overflow-hidden">
        <Header />

        <main className="flex-1 overflow-auto px-4 py-4 sm:px-6 lg:px-8">
          {children}
        </main>
      </div>
    </div>
  );
}
