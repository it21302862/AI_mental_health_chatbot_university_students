import { useEffect, useRef } from "react";

import ChatInput from "./ChatInput";
import ChatMessage from "./ChatMessage";
import WelcomeScreen from "./WelcomeScreen";
import TypingIndicator from "./TypingIndicator";

import { useChat } from "../hooks/useChat";

const ChatWindow = () => {

    const {

        messages,

        loading,

        sendMessage

    } = useChat();

    const bottomRef = useRef(null);

    useEffect(() => {

        bottomRef.current?.scrollIntoView({

            behavior: "smooth"

        });

    }, [messages, loading]);

    return (

        <div className="flex flex-col h-full">

            <div className="flex-1 overflow-y-auto">

                {

                    messages.length === 0 ?

                        <WelcomeScreen/>

                        :

                        <div className="max-w-5xl mx-auto py-8 px-6">

                            {

                                messages.map((message, index) => (

                                    <ChatMessage

                                        key={index}

                                        message={message}

                                    />

                                ))

                            }

                            {

                                loading &&

                                <TypingIndicator/>

                            }

                            <div ref={bottomRef}/>

                        </div>

                }

            </div>

            <ChatInput

                onSend={sendMessage}

                loading={loading}

            />

        </div>

    );

};

export default ChatWindow;