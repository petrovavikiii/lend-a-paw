// Make the big photo on a dog's page open full-screen (GLightbox).
// If the library does not load, the link still opens the picture by itself.

document.addEventListener("DOMContentLoaded", () => {
    if (typeof GLightbox === "undefined") {
        return;
    }

    GLightbox({ selector: ".glightbox" });
});
