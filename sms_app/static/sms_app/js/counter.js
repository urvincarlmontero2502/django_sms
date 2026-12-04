document.addEventListener("DOMContentLoaded", () => {
    const textarea = document.getElementById("id_message_body");
    const counter = document.getElementById("char-counter");

    if (!textarea || !counter) {
        return;
    }

    const maxLength = parseInt(textarea.getAttribute("maxlength"), 10) || 1600;

    const updateCounter = () => {
        const currentLength = textarea.value.length;
        counter.textContent = `${currentLength} / ${maxLength}`;
    };

    textarea.addEventListener("input", updateCounter);
    updateCounter();
});
