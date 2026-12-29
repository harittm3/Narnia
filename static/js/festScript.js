const ws = new WebSocket("ws://" + location.host + "/ws");
const dots = {};
let myId = null;
let x = 100;
let y = 100;

function placeDot(id, left, top) {
    if (!dots[id]) {
        dots[id] = document.createElement("div");
        dots[id].className = "dot";
        document.body.appendChild(dots[id]);
    }
    dots[id].style.left = left + "px";
    dots[id].style.top = top + "px";
}

ws.onmessage = (event) => {
    const data = JSON.parse(event.data);

    if (data.type === "welcome") {
        myId = data.id;
        for (const id in data.players) {
            placeDot(id, data.players[id].x, data.players[id].y);
        }
    } else if (data.type === "move" && data.id !== myId) {
        placeDot(data.id, data.x, data.y);
    } else if (data.type === "leave") {
        if (dots[data.id]) dots[data.id].remove();
        delete dots[data.id];
    }
};

document.addEventListener("keydown", (event) => {
    if (myId === null || ws.readyState !== WebSocket.OPEN) return;

    if (event.key === "ArrowRight") x = x + 10;
    else if (event.key === "ArrowLeft") x = x - 10;
    else if (event.key === "ArrowUp") y = y - 10;
    else if (event.key === "ArrowDown") y = y + 10;
    else return;

    placeDot(myId, x, y);
    ws.send(JSON.stringify({ x: x, y: y }));
});