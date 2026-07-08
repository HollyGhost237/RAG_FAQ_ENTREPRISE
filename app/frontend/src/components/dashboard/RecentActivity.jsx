const activities = [

    "RH.pdf indexé",

    "Guide React ajouté",

    "Contrat Client modifié",

    "Politique Qualité supprimée"

];

export default function RecentActivity(){

    return(

        <div className="bg-white rounded-2xl p-6 shadow-sm border border-slate-200">

            <h2 className="text-xl font-semibold mb-5">

                Activité récente

            </h2>

            <div className="space-y-4">

                {activities.map((activity,index)=>(

                    <div
                        key={index}
                        className="flex items-center gap-3"
                    >

                        <div className="w-2 h-2 rounded-full bg-green-500"/>

                        <span>{activity}</span>

                    </div>

                ))}

            </div>

        </div>

    )

}