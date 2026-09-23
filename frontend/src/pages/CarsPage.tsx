import { useEffect, useState } from "react";
import { getCars, type Car } from "../api/cars";

export default function CarsPage() {
    const [cars, setCars] = useState<Car[]>([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState<string | null>(null);

    useEffect(() => {
        getCars()
            .then(setCars)
            .catch(() => setError("Nie udało się pobrać samochodów"))
            .finally(() => setLoading(false));
    }, []);

    if (loading) {
        return <p>Ładowanie...</p>;
    }

    if (error) {
        return <p>{error}</p>;
    }

    return (
        <main>
            <h1>Samochody</h1>

            {cars.map((car) => (
                <article key={car.id}>
                    <h2>{car.name}</h2>

                    <p>
                        {car.year_from ?? "?"} –{" "}
                        {car.year_to ?? "obecnie"}
                    </p>

                    {car.is_concept && (
                        <p>Concept: {car.concept_year}</p>
                    )}
                </article>
            ))}
        </main>
    );
}