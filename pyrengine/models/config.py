import datetime

import pytz

from pyrengine.utils import cache
from pyrengine.extensions import db

class Config(db.Model):
    __tablename__ = 'pbconfig'

    id = db.Column(db.String(50), primary_key=True)
    value = db.Column(db.UnicodeText)

    def __init__(self, id, value):
        self.id = id
        self.value = value

# # config values are cached


# def get_all():
#     """
#     Fetch all config options, not cached
#     """
#     dbsession = DBSession()
#     all = dbsession.query(Config).all()
#     return all


def get(key, force=False):
    """
    Get settings value, set "force" to True to update corresponding value in the cache
    """
    value = cache.get_value(key)
    if value is None or force is True:
        dbsession = db.session
        c = dbsession.query(Config).get(key)
        if c is not None:
            v = c.value
            cache.set_value(key, v)
            value = v

    # Any tzinfo instance means the value was already converted and cached.
    # Note: pytz.UTC is a plain tzinfo, not a DstTzInfo, so checking for
    # DstTzInfo re-converted the cached object and raised AttributeError.
    if key == 'timezone' and not isinstance(value, datetime.tzinfo):
        # convert timezone string to the timezone object
        try:
            value = pytz.timezone(value)
        except (pytz.exceptions.UnknownTimeZoneError, AttributeError, TypeError):
            value = pytz.UTC
        cache.set_value(key, value)

    return cache.get_value(key)


def set(key, value):
    is_transaction = False
    dbsession = db.session

    c = dbsession.query(Config).get(key)
    if c is None:
        c = Config(key, value)
        dbsession.add(c)
    else:
        c.value = value

    if is_transaction:
        transaction.commit()

    cache.set_value(key, value)
