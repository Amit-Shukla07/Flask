document.addEventListener('DOMContentLoaded', () => {
    const actionBtn = document.getElementById('click-btn');
    const msg = document.getElementById('message');

    if (actionBtn && msg) {
        actionBtn.addEventListener('click', () => {
            const time = new Date().toLocaleTimeString();
            msg.textContent = `JavaScript is active! Button clicked at ${time}`;
        });
    }
});