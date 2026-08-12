import { Brain, BookOpen, HeartHandshake, Moon } from "lucide-react";

const cards = [
    {
        icon: Brain,
        title: "Manage Stress",
        text: "Learn techniques for handling academic stress.",
    },
    {
        icon: BookOpen,
        title: "Study Better",
        text: "Improve concentration and productivity.",
    },
    {
        icon: HeartHandshake,
        title: "Talk Freely",
        text: "Share your thoughts in a safe environment.",
    },
    {
        icon: Moon,
        title: "Sleep & Wellness",
        text: "Build healthier routines and habits.",
    },
];

const WelcomeScreen = () => {
    return (
        <div className="flex h-full items-center justify-center px-8 py-10">
            <div className="w-full max-w-[1040px] text-center">
                <h1 className="text-[52px] font-semibold tracking-[-0.06em] text-slate-800">
                    Student Mental Health Assistant
                </h1>
                <p className="mt-4 text-[20px] text-slate-500">
                    Personalized mental wellbeing support for university students.
                </p>

                <div className="mt-12 grid gap-5 md:grid-cols-2 xl:grid-cols-4">
                    {cards.map((card) => {
                        const Icon = card.icon;

                        return (
                            <div
                                key={card.title}
                                className="rounded-[22px] border border-slate-200 bg-white/60 p-6 shadow-[0_1px_0_rgba(15,23,42,0.02)] transition duration-200 hover:-translate-y-1 hover:shadow-lg"
                            >
                                <div className="mx-auto mb-5 flex h-12 w-12 items-center justify-center rounded-full border border-[#dfeaf9] bg-[#edf4ff] text-[#1d78d8]">
                                    <Icon className="h-6 w-6" />
                                </div>
                                <h3 className="text-[18px] font-semibold text-slate-800">{card.title}</h3>
                                <p className="mt-3 text-[15px] leading-6 text-slate-500">{card.text}</p>
                            </div>
                        );
                    })}
                </div>
            </div>
        </div>
    );
};

export default WelcomeScreen;