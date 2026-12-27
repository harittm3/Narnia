const dot = document.getElementById("dot");
    let x = 100;
    let y = 100;

    document.addEventListener("keydown", (event) => {
        if (event.key === "ArrowRight") {
        x = x + 10;
        }
        if (event.key === "ArrowLeft") {
        x = x - 10;
        }
        if (event.key === "ArrowUp") {
        y = y - 10;
        }
        if (event.key === "ArrowDown") {
        y = y + 10;
        }
        dot.style.left = x + "px";
        dot.style.top = y + "px";
    });