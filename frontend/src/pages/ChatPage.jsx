import Sidebar from "../layout/Sidebar";
import Header from "../layout/Header";
import ChatWindow from "../components/ChatWindow";

const ChatPage = () => {

    return (

        <div className="h-screen flex bg-slate-100">

            <Sidebar/>

            <div className="flex flex-col flex-1">

                <Header/>

                <ChatWindow/>

            </div>

        </div>

    );

};

export default ChatPage;