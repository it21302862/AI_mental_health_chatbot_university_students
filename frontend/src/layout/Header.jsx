import { ShieldCheck, Sparkles, UserCircle2 } from "lucide-react";

const Header = () => {
    return (
        <header className="flex items-center justify-between border-b border-slate-200 bg-[#f8f9fb] px-6 py-4">
            <div className="flex items-center gap-3">
                <div className="flex h-7 w-7 items-center justify-center rounded-full border border-slate-200 bg-white">
                    <ShieldCheck className="h-3.5 w-3.5 text-[#0f6ad3]" />
                </div>
                <div className="flex items-center gap-2 text-[13px] text-slate-500">
                    <span className="inline-flex items-center gap-1.5">
                        <span className="h-1.5 w-1.5 rounded-full bg-emerald-500" />
                        Private
                    </span>
                    <span className="text-slate-300">•</span>
                    <span className="inline-flex items-center gap-1.5">
                        <span className="h-1.5 w-1.5 rounded-full bg-emerald-500" />
                        Secure
                    </span>
                    <span className="text-slate-300">•</span>
                    <span className="inline-flex items-center gap-1.5">
                        <span className="h-1.5 w-1.5 rounded-full bg-emerald-500" />
                        AI Powered
                    </span>
                </div>
            </div>

            <div className="flex items-center gap-3 rounded-full border border-slate-200 bg-white px-3 py-2 shadow-sm">
                <div className="flex items-center gap-2 text-right">
                    <div>
                        <p className="text-[13px] font-semibold text-slate-800">Sanaya</p>
                        <p className="text-[11px] text-slate-500">Engineering Student</p>
                    </div>
                    <div className="flex h-9 w-9 items-center justify-center rounded-full bg-[#edf4ff] text-[#0f6ad3]">
                        <UserCircle2 className="h-7 w-7" />
                    </div>
                </div>
            </div>
        </header>
    );
};

export default Header;