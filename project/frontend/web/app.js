const API_URL = "http://127.0.0.1:8000";

async function login(username, password) {
  const form = new URLSearchParams();
  form.append("username", username);
  form.append("password", password);

  const response = await fetch(`${API_URL}/auth/login`, {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: form,
  });
  return response.json();
}

async function loadEmployees() {
  const tokenData = await login("manager", "manager123");
  const response = await fetch(`${API_URL}/employees`, {
    headers: { Authorization: `Bearer ${tokenData.access_token}` },
  });
  const data = await response.json();
  document.getElementById("output").textContent = JSON.stringify(data, null, 2);
}

document.getElementById("loadEmployees").addEventListener("click", loadEmployees);
