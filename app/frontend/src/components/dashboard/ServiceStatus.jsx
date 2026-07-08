const services=[

    "API",

    "PostgreSQL",

    "ChromaDB",

    "Ollama"

];

export default function ServiceStatus(){

    return(

        <div className="bg-white rounded-2xl p-6 shadow-sm border border-slate-200">

            <h2 className="text-xl font-semibold mb-5">

                Etat des services

            </h2>

            <div className="space-y-4">

                {services.map((service,index)=>(

                    <div
                        key={index}
                        className="flex justify-between"
                    >

                        <span>

                            {service}

                        </span>

                        <span className="text-green-600 font-semibold">

                            En ligne

                        </span>

                    </div>

                ))}

            </div>

        </div>

    )

}