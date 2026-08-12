import {

    Bot,

    User,

    Copy,

    Check

} from "lucide-react";

import { useState } from "react";

import SourceList from "./SourceList";

const MessageBubble = ({ message }) => {

    const [copied, setCopied] = useState(false);

    const copyMessage = () => {

        navigator.clipboard.writeText(message.text);

        setCopied(true);

        setTimeout(() => {

            setCopied(false);

        }, 2000);

    };

    const isBot = message.sender === "bot";

    return (

        <div

            className={`flex gap-4 ${
                isBot ? "" : "justify-end"
            }`}

        >

            {

                isBot &&

                <div

                    className="w-11 h-11 rounded-full bg-blue-600 flex items-center justify-center text-white shrink-0"

                >

                    <Bot size={20}/>

                </div>

            }

            <div className="max-w-3xl">

                <div

                    className={`rounded-2xl px-5 py-4 shadow-sm leading-7

                    ${
                        isBot

                            ?

                            "bg-white border border-gray-200"

                            :

                            "bg-blue-600 text-white"

                    }`}

                >

                    {message.text}

                </div>

                {

                    isBot &&

                    <div className="mt-2 flex items-center gap-3">

                        <button

                            onClick={copyMessage}

                            className="text-gray-500 hover:text-blue-600"

                        >

                            {

                                copied

                                    ?

                                    <Check size={16}/>

                                    :

                                    <Copy size={16}/>

                            }

                        </button>

                    </div>

                }

                {

                    isBot &&

                    message.sources?.length > 0 &&

                    <SourceList

                        sources={message.sources}

                    />

                }

            </div>

            {

                !isBot &&

                <div

                    className="w-11 h-11 rounded-full bg-gray-700 flex items-center justify-center text-white shrink-0"

                >

                    <User size={20}/>

                </div>

            }

        </div>

    );

};

export default MessageBubble;