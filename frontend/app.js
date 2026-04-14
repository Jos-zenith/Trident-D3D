const API_BASE = "http://127.0.0.1:8000";

const healthButton = document.getElementById("health-btn");
const healthOutput = document.getElementById("health-output");
const catalogButton = document.getElementById("catalog-btn");
const catalogList = document.getElementById("catalog-list");

healthButton.addEventListener("click", async () => {
  healthOutput.textContent = "Loading...";
  try {
    const response = await fetch(`${API_BASE}/health`);
    const data = await response.json();
    healthOutput.textContent = JSON.stringify(data, null, 2);
  } catch (error) {
    healthOutput.textContent = `Backend unreachable: ${error.message}`;
  }
});

catalogButton.addEventListener("click", async () => {
  catalogList.innerHTML = "";
  try {
    const response = await fetch(`${API_BASE}/api/v1/catalog`);
    const data = await response.json();

    if (!Array.isArray(data.datasets) || data.datasets.length === 0) {
      const item = document.createElement("li");
      item.textContent = "No datasets registered yet.";
      catalogList.appendChild(item);
      return;
    }

    data.datasets.forEach((dataset) => {
      const item = document.createElement("li");
      item.textContent = `${dataset.name} (${dataset.owner}) - ${dataset.status}`;
      catalogList.appendChild(item);
    });
  } catch (error) {
    const item = document.createElement("li");
    item.textContent = `Failed to load catalog: ${error.message}`;
    catalogList.appendChild(item);
  }
});
