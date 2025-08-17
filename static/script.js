async function generateModel() {
  const query = document.getElementById("query").value;

  const response = await fetch("/generate", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ query })
  });

  const data = await response.json();
  const viewer = document.getElementById("viewer");

  if (data.model_url) {
    viewer.src = data.model_url; // use embedUrl directly
  } else {
    alert("Model not found: " + (data.error || "Unknown error"));
  }
}
