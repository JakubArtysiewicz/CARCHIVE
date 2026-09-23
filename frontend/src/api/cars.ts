import { api } from "./client";

export interface Car {
    id: number;
    name: string;
    is_concept: boolean;
    concept_year: number | null;
    year_from: number | null;
    year_to: number | null;
}

export async function getCars(): Promise<Car[]> {
    const response = await api.get<Car[]>("/cars/");
    return response.data;
}