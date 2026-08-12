import { useState } from "react";
import { ArrowUp } from "lucide-react";

const ChatInput = ({ onSend, loading }) => {
    const [message, setMessage] = useState("");

    const send = () => {
        if (!message.trim() || loading) return;

        onSend(message);
        setMessage("");
    };

    const handleKeyDown = (e) => {
        if (e.key === "Enter" && !e.shiftKey) {
            e.preventDefault();
            send();
        }
    };

    return (
        <div className="border-t border-slate-200 bg-[#f9fafb] px-4 pb-5 pt-6">
            <div className="mx-auto max-w-[980px]">
                <div className="flex items-center gap-3 rounded-[18px] border border-slate-200 bg-white px-4 py-3 shadow-sm">
                    <textarea
                        rows={1}
                        value={message}
                        placeholder="Ask anything about your mental wellbeing..."
                        onChange={(e) => setMessage(e.target.value)}
                        onKeyDown={handleKeyDown}
                        className="flex-1 resize-none border-0 bg-transparent px-2 py-2 text-[16px] text-slate-700 outline-none placeholder:text-slate-400"
                    />
                    <button
                        onClick={send}
                        disabled={loading}
                        className="flex h-12 w-12 items-center justify-center rounded-xl bg-[#0f6ad3] text-white shadow-sm transition hover:bg-[#0d5eb8] disabled:cursor-not-allowed disabled:opacity-60"
                    >
                        <ArrowUp className="h-5 w-5" />
                    </button>
                </div>
                <p className="mt-3 text-center text-[11px] text-slate-400">
                    AI responses are supportive but do not replace professional medical advice.
                </p>
            </div>
        </div>
    );
};

export default ChatInput;