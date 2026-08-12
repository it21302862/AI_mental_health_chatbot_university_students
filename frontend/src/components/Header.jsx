import { UserCircle2 } from "lucide-react";

const Header = () => {

    return (

        <header className="bg-white border-b px-8 py-5 flex justify-between items-center">

            <div>

                <h2 className="text-2xl font-bold text-slate-800">

                    Student Mental Health Assistant

                </h2>

                <p className="text-gray-500">

                    AI-powered emotional wellbeing support

                </p>

            </div>

            <div className="flex items-center gap-3">

                <UserCircle2 size={38}/>

                <div>

                    <p className="font-semibold">

                        Sanaya

                    </p>

                    <p className="text-sm text-gray-500">

                        Engineering Student

                    </p>

                </div>

            </div>

        </header>

    );

};

export default Header;