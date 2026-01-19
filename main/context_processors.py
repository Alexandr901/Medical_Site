from .models import SiteSetting


def site_info(request):
    try:
        site_settings = SiteSetting.objects.first()
    except:
        site_settings = None

    return {
        "site_settings": site_settings,
    }
