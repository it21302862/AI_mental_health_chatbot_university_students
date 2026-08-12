import { Bot } from "lucide-react";

const TypingIndicator = () => {

    return (

        <div className="flex gap-4 mt-5">

            <div

                className="w-11 h-11 rounded-full bg-blue-600 flex items-center justify-center text-white"

            >

                <Bot size={20}/>

            </div>

            <div

                className="bg-white rounded-2xl px-6 py-5 shadow-sm"

            >

                <div className="flex gap-2">

                    <span

                        className="w-3 h-3 bg-blue-500 rounded-full animate-bounce"

                    />

                    <span

                        className="w-3 h-3 bg-blue-500 rounded-full animate-bounce delay-150"

                    />

                    <span

                        className="w-3 h-3 bg-blue-500 rounded-full animate-bounce delay-300"

                    />

                </div>

            </div>

        </div>

    );

};

export default TypingIndicator;