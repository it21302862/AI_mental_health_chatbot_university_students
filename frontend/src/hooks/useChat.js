import { useState } from "react";
import { sendMessage } from "../services/api";

export const useChat = () => {

    const [messages,setMessages]=useState([]);

    const [loading,setLoading]=useState(false);

    const send=async(message)=>{

        setMessages(prev=>[
            ...prev,
            {
                sender:"user",
                text:message
            }
        ]);

        setLoading(true);

        const result=await sendMessage(message);

        setMessages(prev=>[
            ...prev,
            {
                sender:"bot",
                text:result.response
            }
        ]);

        setLoading(false);

    };

    return{

        messages,

        loading,

        send

    };

};