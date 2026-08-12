import {
    FileText,
    ExternalLink
} from "lucide-react";

const SourceList = ({ sources }) => {

    if (!sources?.length) return null;

    return (

        <div className="mt-4">

            <div className="mb-2 text-sm font-semibold text-gray-600">

                Sources

            </div>

            <div className="space-y-2">

                {

                    sources.map((source, index) => (

                        <div

                            key={index}

                            className="flex items-center justify-between rounded-xl border bg-gray-50 px-4 py-3"

                        >

                            <div className="flex items-center gap-3">

                                <FileText

                                    className="text-blue-600"

                                    size={18}

                                />

                                <span className="text-sm">

                                    {source}

                                </span>

                            </div>

                            <ExternalLink

                                size={16}

                                className="text-gray-400"

                            />

                        </div>

                    ))

                }

            </div>

        </div>

    );

};

export default SourceList;