import axios from "axios";

const AI_BASE_URL = "http://127.0.0.1:8000";

const aiAxios = axios.create({
  baseURL: AI_BASE_URL,
  timeout: 30000,
});

export const fetchDailyPlan = async (memory = {}) => {
  try {
    const response = await aiAxios.post("/daily-plan", memory);
    return response.data;
  } catch (error) {
    console.error("AI Service Error - Daily Plan:", error.message);
    throw error;
  }
};

export const fetchMCQs = async (subject, concept) => {
  try {
    const response = await aiAxios.post("/mcqs", { subject, concept });
    return response.data;
  } catch (error) {
    console.error("AI Service Error - MCQs:", error.message);
    throw error;
  }
};

export const chatWithTutor = async (payload) => {
  try {
    const response = await aiAxios.post("/chat", payload);
    return response.data;
  } catch (error) {
    console.error("AI Service Error - Chat:", error.message);
    throw error;
  }
};

export const submitProgressToAI = async (progress) => {
  try {
    const response = await aiAxios.post("/submit-progress", progress);
    return response.data;
  } catch (error) {
    console.error("AI Service Error - Submit Progress:", error.message);
    throw error;
  }
};
