document.querySelectorAll(".heart-button").forEach((button) => {
    button.addEventListener("click", () => {
        button.classList.toggle("saved");
    });
});

const grid = document.querySelector(".destination-grid");
const next = document.querySelector(".carousel-next");
const prev = document.querySelector(".carousel-prev");

if (grid && next && prev) {
    next.addEventListener("click", () => {
        grid.append(grid.firstElementChild);
    });
    prev.addEventListener("click", () => {
        grid.prepend(grid.lastElementChild);
    });
}

const menuToggle = document.querySelector(".menu-toggle");
const navLinks = document.querySelector(".nav-links");
if (menuToggle && navLinks) {
    menuToggle.addEventListener("click", () => {
        const open = menuToggle.getAttribute("aria-expanded") === "true";
        menuToggle.setAttribute("aria-expanded", String(!open));
        navLinks.classList.toggle("open", !open);
    });
}

document.querySelectorAll(".password-toggle").forEach((button) => {
    button.addEventListener("click", () => {
        const input = button.parentElement.querySelector("input");
        const show = input.type === "password";
        input.type = show ? "text" : "password";
        button.setAttribute("aria-label", show ? "Hide password" : "Show password");
    });
});
