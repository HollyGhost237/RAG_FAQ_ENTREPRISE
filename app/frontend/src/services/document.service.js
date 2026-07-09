import api from "../api/axios";

export const getDocuments = async () => {
    const response = await api.get("/documents");
    return response.data;
};

export const getDocumentStats = async () => {
    const response = await api.get("/documents/stats");
    return response.data;
};

export const uploadDocument = async (file) => {
    const formData = new FormData();
    formData.append("file", file);

    const response = await api.post("/documents/index", formData, {
        headers: {
            "Content-Type": "multipart/form-data"
        }
    });

    return response.data;
};
