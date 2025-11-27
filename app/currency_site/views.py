import uuid

from django.http import HttpResponseRedirect

from cache import get_user, add_user


def login_user(request, response: HttpResponseRedirect) -> HttpResponseRedirect | str:
    """
    Checks for user id in redis
    :param request: Django request object
    :param response: HttpResponse object with a link to the same page
    :return: Either HttpResponseRedirect if account is just registered, or user_id str
    """
    user_id = request.COOKIES.get('user_id')
    if not get_user(user_id):
        user_id = str(uuid.uuid4())
        add_user(user_id)
        response.set_cookie('user_id', user_id)
        return response
    return user_id
