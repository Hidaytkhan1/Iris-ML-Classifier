const form = document.getElementById("predictionForm");
const loader = document.getElementById("loader");
const toast = document.getElementById("toast");
const resultCard = document.getElementById("resultCard");
const speciesImage = document.getElementById("speciesImage");
const speciesName = document.getElementById("speciesName");
const confidenceValue = document.getElementById("confidenceValue");
const confidenceBar = document.getElementById("confidenceBar");
const speciesDescription = document.getElementById("speciesDescription");
const speciesFact = document.getElementById("speciesFact");
const themeToggle = document.getElementById("themeToggle");

const showLoader = () => loader.classList.remove("hidden");
const hideLoader = () => loader.classList.add("hidden");

function showToast(message) {
    toast.textContent = message;
    toast.classList.remove("hidden");
    window.setTimeout(() => toast.classList.add("hidden"), 3600);
}

function updateThemeIcon() {
    const icon = themeToggle.querySelector("i");
    icon.className = document.body.classList.contains("dark")
        ? "fa-solid fa-sun"
        : "fa-solid fa-moon";
}

themeToggle.addEventListener("click", () => {
    document.body.classList.toggle("dark");
    localStorage.setItem(
        "iris-theme",
        document.body.classList.contains("dark") ? "dark" : "light"
    );
    updateThemeIcon();
});

if (localStorage.getItem("iris-theme") === "dark") {
    document.body.classList.add("dark");
}
updateThemeIcon();

form.addEventListener("reset", () => {
    resultCard.classList.add("hidden");
    confidenceBar.style.width = "0%";
});

form.addEventListener("submit", async (event) => {
    event.preventDefault();
    showLoader();

    const formData = new FormData(form);
    const payload = Object.fromEntries(formData.entries());

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload),
        });
        const data = await response.json();

        if (!response.ok || !data.success) {
            throw new Error(data.error || "Prediction failed");
        }

        const prediction = data.prediction;
        speciesName.textContent = prediction.species;
        confidenceValue.textContent = `${prediction.confidence}%`;
        confidenceBar.style.width = `${prediction.confidence}%`;
        speciesDescription.textContent = prediction.description;
        speciesFact.textContent = prediction.fact;
        speciesImage.src = `/static/images/${prediction.image}`;
        speciesImage.alt = `Iris ${prediction.species}`;
        resultCard.classList.remove("hidden");
        resultCard.scrollIntoView({ behavior: "smooth", block: "nearest" });
    } catch (error) {
        showToast(error.message);
    } finally {
        window.setTimeout(hideLoader, 450);
    }
});
