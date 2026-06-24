function addNotificationBell() {
  
  
  
    // Try to find topbar; fallback to body
  const topbar = document.querySelector(".swagger-ui") || document.body;

  if (!topbar) { 
    setTimeout(addNotificationBell, 500); // retry after 0.5s
    return;
  }
  
  const bell = document.createElement("div");
  bell.innerHTML = "🔔";
  bell.style.position = "absolute";
  bell.style.right = "20px";
  bell.style.top = "12px";
  bell.style.fontSize = "24px";
  bell.style.cursor = "pointer";

  bell.onclick = function () {
    alert("New Notification!");
  };

  topbar.appendChild(bell);
}

window.addEventListener("load", addNotificationBell);



