import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:8000/api",
});

export const getDailyPlan = () => API.get("/plan");

export const chatTutor = (payload) => API.post("/chat", payload);

export const submitProgress = (payload) => API.post("/progress", payload);

export const getProgress = (params) => API.get("/progress", { params });

export const getTheory = (payload) => API.post("/theory", payload);

export const getMcqs = (payload) => API.post("/mcqs", payload);
