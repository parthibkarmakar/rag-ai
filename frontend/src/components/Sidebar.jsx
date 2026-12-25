function Sidebar() {
  return (
    <aside className="w-64 min-h-[calc(100vh-73px)] bg-white border-r border-slate-200 p-5">
      <h2 className="text-lg font-semibold text-slate-800 mb-6">
        Workspace
      </h2>

      <nav className="space-y-3">
        <button className="w-full text-left px-4 py-2 rounded-lg bg-blue-50 text-blue-700 font-medium">
          Chat
        </button>

        <button className="w-full text-left px-4 py-2 rounded-lg text-slate-600 hover:bg-slate-100">
          Documents
        </button>

        <button className="w-full text-left px-4 py-2 rounded-lg text-slate-600 hover:bg-slate-100">
          History
        </button>
      </nav>
    </aside>
  );
}

export default Sidebar;