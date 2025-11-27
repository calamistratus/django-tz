from redis import Redis
from currency_site.settings import REDIS_PORT_INNER, REDIS_PASSWORD

redis_client = Redis(
    host='redis',
    port=REDIS_PORT_INNER,
    db=0,
    decode_responses=True,
    password=REDIS_PASSWORD
)