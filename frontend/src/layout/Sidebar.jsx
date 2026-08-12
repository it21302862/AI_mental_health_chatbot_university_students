import {
    BarChart3,
    BookHeart,
    Leaf,
    Settings,
    MessageSquare,
    ShieldCheck,
    Sparkles,
    Plus,
} from "lucide-react";

const menuItems = [
    { label: "Dashboard", icon: BarChart3, active: true },
    { label: "Talk Therapy", icon: MessageSquare, active: false },
    { label: "Wellness", icon: Leaf, active: false },
    { label: "Settings", icon: Settings, active: false },
];

const recentChats = [
    { label: "Exam Stress", icon: BookHeart },
    { label: "Anxiety", icon: Sparkles },
    { label: "Burnout", icon: ShieldCheck },
];

const Sidebar = () => {
    return (
        <aside className="flex w-72 flex-col border-r border-slate-200 bg-[#f7f8fa]">
            <div className="border-b border-slate-200 p-5">
                <div className="flex items-center gap-3">
                    <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-[#1d78d8] shadow-sm">
                        <Sparkles className="h-5 w-5 text-white" />
                    </div>
                    <div>
                        <h2 className="text-[26px] font-semibold tracking-[-0.04em] text-slate-800">Lumina AI</h2>
                        <p className="text-[11px] text-slate-500">Your Study Companion</p>
                    </div>
                </div>
            </div>

            <nav className="px-3 py-5">
                <ul className="space-y-1">
                    {menuItems.map(({ label, icon: Icon, active }) => (
                        <li key={label}>
                            <button
                                className={[
                                    "flex w-full items-center gap-3 rounded-xl px-3 py-3 text-left text-[15px] font-medium transition",
                                    active
                                        ? "bg-[#e9f1fb] text-slate-800 shadow-sm"
                                        : "text-slate-600 hover:bg-slate-200/60",
                                ].join(" ")}
                            >
                                <Icon className="h-4 w-4" />
                                <span>{label}</span>
                            </button>
                        </li>
                    ))}
                </ul>
            </nav>

            <div className="px-3 pb-4 pt-2">
                <p className="mb-3 px-2 text-[11px] font-semibold uppercase tracking-[0.18em] text-slate-400">
                    Recent chats
                </p>
                <div className="space-y-2">
                    {recentChats.map(({ label, icon: Icon }) => (
                        <button
                            key={label}
                            className="flex w-full items-center gap-3 rounded-xl px-3 py-2.5 text-left text-[15px] text-slate-700 transition hover:bg-slate-200/70"
                        >
                            <Icon className="h-4 w-4 text-slate-500" />
                            <span>{label}</span>
                        </button>
                    ))}
                </div>
            </div>

            <div className="mt-auto p-4">
                <button className="flex w-full items-center justify-center gap-2 rounded-xl bg-[#0f6ad3] px-4 py-3 text-[15px] font-semibold text-white shadow-sm transition hover:bg-[#0d5eb8]">
                    <Plus className="h-4 w-4" />
                    Start New Session
                </button>
            </div>
        </aside>
    );
};

export default Sidebar;