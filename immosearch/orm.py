"""Realtor and real estate filtering."""

from peewee import Model, ForeignKeyField

from filedb import File
from mdb import Customer
from openimmodb import Immobilie
from peeweeplus import MySQLDatabaseProxy


__all__ = ["DATABASES", "Blacklist"]


DATABASE = MySQLDatabaseProxy("immosearch")

# All databases the WSGI handlers query. Each request keeps one connection
# per database open (peeweeplus.connected) instead of one per query.
DATABASES = (
    DATABASE,
    Customer._meta.database,  # mdb
    Immobilie._meta.database,  # openimmodb
    File._meta.database,  # filedb (attachments)
)


class ImmoSearchModel(Model):
    """Basic database model for immosearch."""

    class Meta:  # pylint: disable=C0111,R0903
        database = DATABASE
        schema = DATABASE.database


class Blacklist(ImmoSearchModel):
    """List of users to apprehend ImmoSearch serving data for."""

    customer = ForeignKeyField(
        Customer, column_name="customer", related_name="immosearch", lazy_load=False
    )
