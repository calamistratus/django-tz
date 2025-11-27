from datetime import datetime, timedelta

from django.http import HttpResponse, JsonResponse, HttpResponseRedirect
from currency_site import login_user
from currency_site.settings import CURRENCY_API_LINK
from cache import get_last_requests, add_request, get_last_timestamp, set_last_timestamp

import requests


def get_rate(base_currency: str, needed_currency: str) -> float:
    """
    Return currency rate needed_currency / base_currency
    :param base_currency: str
    :param needed_currency: str
    :return: float
    """
    url = CURRENCY_API_LINK.replace('{base_currency}', base_currency)
    data = requests.get(url)
    if data.status_code == 200:
        data = data.json()
    else:
        raise Exception(f'Error with API, link:{url}, status_code:{data.status_code}')
    rate = float(data[base_currency][needed_currency])
    add_request(
        base_currency=base_currency,
        needed_currency=needed_currency,
        timestamp=datetime.now(),
        rate=rate
    )
    return rate

def get_current_usd(request) -> HttpResponse | HttpResponseRedirect:
    """
    Function to get current RUB / USD
    :param request: Django request object
    :return: HttpResponse object or HttpResponseRedirect object if just registered
    """
    user_id = login_user(request=request, response=HttpResponseRedirect('/get-current-usd/'))
    if type(user_id) is HttpResponseRedirect:
        return user_id

    timestamp = get_last_timestamp(user_id)
    if datetime.now() - timestamp >= timedelta(seconds=10):
        set_last_timestamp(user_id)
        dollars_per_rub = get_rate(base_currency='rub', needed_currency='usd')
        answer = {'rate': dollars_per_rub,
                  'last_requests':get_last_requests(10)}
        return JsonResponse(answer)
    else:
        return HttpResponse(f'Please, wait {10 - (datetime.now() - timestamp).seconds} more seconds')
