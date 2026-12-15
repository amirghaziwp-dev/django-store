const feedback = document.getElementById('feedback');
let timer;
function notify(text, error = false) {
    feedback.textContent = text;
    feedback.hidden = false;
    feedback.classList.toggle('failed', error);
    clearTimeout(timer);
    timer = setTimeout(() => feedback.hidden = true, 2800);
}

async function updateSections(response, selectors) {
    if (!response.ok || response.redirected) throw new Error();
    const page = new DOMParser().parseFromString(await response.text(), 'text/html');
    for (const selector of selectors) {
        document.querySelector(selector).replaceWith(page.querySelector(selector));
    }
}

const digits = n => n.toLocaleString('fa-IR');
document.addEventListener('submit', async event => {
    const form = event.target;
    const profile = form.hasAttribute('data-profile');
    if (!profile && !form.matches('form[action^="/order/"]')) return;
    event.preventDefault();
    if (form.dataset.busy) return;
    form.dataset.busy = '1';
    const page = document.querySelector('main').dataset.page;
    try {
        const body = new FormData(form);
        if (event.submitter?.name) body.set(event.submitter.name, event.submitter.value);
        const response = await fetch(form.getAttribute('action') || location.href, {
            method: 'POST', body,
            headers: {'X-Requested-With': 'XMLHttpRequest'}
        });
        if (response.redirected || response.status === 403) {
            notify('لطفاً دوباره وارد حساب شوید.', true);
            return;
        }
        if (!response.ok) throw new Error();
        if (profile) {
            await updateSections(response, ['main']);
            showFieldErrors();
            notify(document.querySelector('.errorlist') ? 'اطلاعات فرم را بررسی کنید.' : 'پروفایل ذخیره شد.', !!document.querySelector('.errorlist'));
            return;
        }
        const data = await response.json();
        if (data.error) return notify(data.message, true);
        if ('liked' in data) {
            document.querySelectorAll('form[action="' + form.getAttribute('action') + '"] .heart').forEach(button => {
                button.classList.toggle('liked', data.liked);
                button.setAttribute('aria-label', data.liked ? 'حذف از علاقه‌مندی‌ها' : 'لایک محصول');
            });
            const count = document.getElementById('likes-count');
            if (count) count.textContent = digits(data.count);
            if (page === 'likes') await updateSections(await fetch(location.href), ['.grid']);
        } else if ('cart_count' in data) {
            document.querySelector('.cart b').textContent = digits(data.cart_count);
            if (page === 'cart') await updateSections(await fetch(location.href), ['main']);
        } else {
            await updateSections(await fetch(location.href), ['#comments', '#comments-count']);
        }
        notify(data.message);
    } catch {
        notify('نتیجه دریافت نشد. صفحه را تازه کنید.', true);
    } finally {
        delete form.dataset.busy;
    }
});
