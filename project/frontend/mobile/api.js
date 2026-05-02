import axios from "axios";

const API_URL = "http://192.168.1.100:8000";

export async function login(username, password) {
  const payload = new URLSearchParams({ username, password });
  const { data } = await axios.post(`${API_URL}/auth/login`, payload, {
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
  });
  return data.access_token;
}

export async function getDashboard(token) {
  const { data } = await axios.get(`${API_URL}/dashboard`, {
    headers: { Authorization: `Bearer ${token}` },
  });
  return data;
}
