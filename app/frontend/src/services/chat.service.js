import api from "../api/axios";

export const askQuestion = async (question) => {
    const response = await api.post("/query", {
        question
    });

    return response.data;
};
