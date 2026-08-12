import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:8000",
});

export const sendMessage = async (message) => {

  const response = await API.post("/chat", {
    user_id: "student001",
    message,
  });

  return response.data;
};