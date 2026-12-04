const button = document.querySelector("#add-button");
button.addEventListener("click", async () => {
  const name = document.querySelector("#item-name").value;
  const quantity = Number(document.querySelector("#item-quantity").value);
  const message = document.querySelector("#message");
  try {
    const response = await fetch("/api/items", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({name, quantity})
    });
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || "Request failed");
    const row = document.createElement("tr");
    row.innerHTML = `<td>${result.name}</td><td>${result.quantity}</td>`;
    document.querySelector("#items").appendChild(row);
    document.querySelector("#item-name").value = "";
    message.textContent = "Item added.";
  } catch (error) {
    message.textContent = error.message;
  }
});
