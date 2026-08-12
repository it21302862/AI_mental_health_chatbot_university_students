import React from "react";

const ChatMessage = ({ sender, text }) => {

    const isBot = sender === "bot";

    return (

        <div
            className={`flex ${
                isBot ? "justify-start" : "justify-end"
            } mb-4`}
        >

            <div
                className={`max-w-2xl rounded-2xl px-5 py-3 shadow-sm whitespace-pre-wrap
                ${
                    isBot
                        ? "bg-white border text-gray-800"
                        : "bg-blue-600 text-white"
                }`}
            >

                {text}

            </div>

        </div>

    );

};

export default ChatMessage;