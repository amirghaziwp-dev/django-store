function showFieldErrors() {
    document.querySelectorAll('mdui-text-field[data-server-error]').forEach(field => {
        field.setCustomValidity(field.dataset.serverError);
        field.addEventListener('input', () => {
            field.setCustomValidity('');
            field.parentElement.querySelector('.errorlist')?.remove();
        }, { once: true });
    });
}
customElements.whenDefined('mdui-text-field').then(showFieldErrors);
