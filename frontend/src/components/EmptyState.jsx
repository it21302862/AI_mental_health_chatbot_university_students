import { FaRobot } from "react-icons/fa";

function EmptyState() {

    return (

        <div className="h-full flex flex-col items-center justify-center text-gray-500">

            <FaRobot
                size={90}
                className="text-blue-600"
            />

            <h1 className="mt-8 text-3xl font-bold">

                Hello 👋

            </h1>

            <p className="mt-4 text-lg">

                How are you feeling today?

            </p>

            <p className="mt-2">

                I'm here to support your mental wellbeing.

            </p>

        </div>

    );

}

export default EmptyState;