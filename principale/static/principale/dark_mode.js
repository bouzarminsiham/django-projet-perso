document.addEventListener("DOMContentLoaded", () => {
    const modeBtn = document.querySelector(".mode");

    if (!modeBtn) {
        console.error("Bouton .mode introuvable !");
        return;
    }

    // Appliquer le thème sauvegardé
    if (localStorage.getItem("theme") === "dark") {
        document.body.classList.add("dark-mode");
    }

    // Toggle au clic
    modeBtn.addEventListener("click", () => {
        document.body.classList.toggle("dark-mode");

        if (document.body.classList.contains("dark-mode")) {
            localStorage.setItem("theme", "dark");
        } else {
            localStorage.setItem("theme", "light");
        }
    });
});
