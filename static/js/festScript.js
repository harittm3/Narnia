const dot = document.getElementById("dot");
let x = 100;
let y = 100;

const ws = new WebSocket("ws://" + location.host + "/ws");

function drawDot() {
    dot.style.left = x + "px";
    dot.style.top = y + "px";
}

ws.onmessage = (event) => {
    const data = JSON.parse(event.data);
    x = data.x;
    y = data.y;
    drawDot();
};

document.addEventListener("keydown", (event) => {
    if (event.key === "ArrowRight") x = x + 10;
    else if (event.key === "ArrowLeft") x = x - 10;
    else if (event.key === "ArrowUp") y = y - 10;
    else if (event.key === "ArrowDown") y = y + 10;
    else return;

    drawDot();
    if (ws.readyState === WebSocket.OPEN) {
        ws.send(JSON.stringify({ x: x, y: y }));
    }
});