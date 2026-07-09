export default function StatCard({
    title,
    value,
    icon: Icon,
    color = "text-blue-600"
}) {

    return (

        <div className="
            bg-white
            rounded-lg
            p-6
            shadow-sm
            border
            border-slate-200
            hover:shadow-md
            transition
        ">

            <div className="flex justify-between items-center">

                <div>

                    <p className="text-slate-500 text-sm">
                        {title}
                    </p>

                    <h2 className="text-3xl font-bold mt-2">
                        {value}
                    </h2>

                </div>

                <div className={color}>
                    <Icon size={34}/>
                </div>

            </div>

        </div>

    )

}
