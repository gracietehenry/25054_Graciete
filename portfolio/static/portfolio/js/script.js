
document.addEventListener("DOMContentLoaded", function () {
    console.log("Personal Portfolio Website berhasil dibuka!");

    const currentYear = new Date().getFullYear();
    const yearElement = document.getElementById("current-year");

    if (yearElement) {
        yearElement.textContent = currentYear;
    }
});
