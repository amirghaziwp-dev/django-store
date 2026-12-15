from django.utils import translation


def shop_language(get_response):
    def middleware(request):
        language = 'en-us' if request.path_info.startswith('/admin/') else 'fa'
        with translation.override(language):
            request.LANGUAGE_CODE = language
            return get_response(request)

    return middleware
