from fastapi import FastAPI
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

from db.database import engine, Base
from routers import users, posts, comments, ws,like,share

# Create tables
Base.metadata.create_all(bind=engine)

# FastAPI app
app = FastAPI(docs_url=None)


# CORS
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # Vite default
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Static folder
app.mount("/static", StaticFiles(directory="static"), name="static")

# Custom Swagger with notification bell
@app.get("/docs", include_in_schema=False)
async def custom_swagger():
    swagger = get_swagger_ui_html(openapi_url=app.openapi_url, title="BlogHub Docs")
    html = swagger.body.decode("utf-8")

    custom_script = """
 <script>
    function addNotificationBell() {
    // Find the topbar; fallback to body
    const topbar = document.querySelector(".swagger-ui") 
                || document.querySelector(".swagger-ui") 
                || document.body;

    if (!topbar) {
        setTimeout(addNotificationBell, 500); // retry after 0.5s
        return;
    }

    // Prevent adding multiple bells
    if (document.getElementById("swagger-bell")) return;

    // Wrapper for bell + badge + dropdown
    const wrapper = document.createElement("div");
    wrapper.style.position = "relative";
    wrapper.style.display = "inline-block";
    wrapper.style.margin = "0 auto"; // center horizontally
     wrapper.style.marginLeft = "900px";
     wrapper.style.marginTop = "30px";          // space from badges/title
 

    // Bell icon
    const bell = document.createElement("div");
    bell.id = "swagger-bell";
    bell.innerHTML = "🔔";
    bell.style.fontSize = "28px";
    bell.style.cursor = "pointer";
    bell.style.textAlign = "center";
    wrapper.appendChild(bell);

    // Badge
    const badge = document.createElement("span");
    badge.id = "swagger-badge";
    badge.innerText = "0";
    badge.style.position = "absolute";
    badge.style.top = "-5px";
    badge.style.right = "-5px";
    badge.style.background = "red";
    badge.style.color = "white";
    badge.style.borderRadius = "50%";
    badge.style.padding = "2px 6px";
    badge.style.fontSize = "12px";
    badge.style.fontWeight = "bold";
    wrapper.appendChild(badge);

    // Dropdown for notifications
    const dropdown = document.createElement("div");
    dropdown.id = "swagger-dropdown";
    dropdown.style.position = "absolute";
    dropdown.style.top = "35px";
    dropdown.style.left = "50%";
    dropdown.style.transform = "translateX(-50%)"; // center under bell
    dropdown.style.width = "300px";
    dropdown.style.maxHeight = "250px";
    dropdown.style.overflowY = "auto";
    dropdown.style.background = "white";
    dropdown.style.border = "1px solid #ccc";
    dropdown.style.boxShadow = "0 2px 8px rgba(0,0,0,0.15)";
    dropdown.style.display = "none";
    wrapper.appendChild(dropdown);

    bell.onclick = function () {
        dropdown.style.display = dropdown.style.display === "none" ? "block" : "none";
        badge.innerText = "0";
    };

    // Add the wrapper to the topbar
    topbar.appendChild(wrapper);

    // WebSocket (example)
    const ws_url = location.protocol.replace("http", "ws") + "//" + location.host + "/ws/notifications";
    const socket = new WebSocket(ws_url);

    const notifications = [];

    socket.onmessage = function (event) {
        const msg = event.data;
        notifications.unshift(msg);
        if (notifications.length > 7) notifications.pop();
        dropdown.innerHTML = notifications.map(n => "<div style='padding:5px;border-bottom:1px solid #eee;'>" + n + "</div>").join("");

        if (dropdown.style.display === "none") {
            badge.innerText = parseInt(badge.innerText || "0") + 1;
        }
    };
}

window.addEventListener("load", addNotificationBell);
    </script>

    """

    html = html.replace("</body>", custom_script + "</body>")
    return HTMLResponse(html)



# routers
app.include_router(users.router)
app.include_router(posts.router)
app.include_router(comments.router)
app.include_router(ws.router)
app.include_router(like.router)
app.include_router(share.router)

