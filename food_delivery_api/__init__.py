# ====================================================
# M5 Django REST Framework Assessment
# Project: food_delivery_api
# Package Init & Python 3.14 Compatibility Patch
# ====================================================

import copy
from django.template.context import BaseContext

def patched_copy(self):
    """
    Python 3.14 / 3.13 compatibility patch for copying Django template contexts.
    Newer Python versions restrict super() attribute writing, which broke Django's old implementation.
    """
    duplicate = BaseContext()
    duplicate.__class__ = self.__class__
    duplicate.__dict__ = copy.copy(self.__dict__)
    duplicate.dicts = self.dicts[:]
    return duplicate

# Apply monkey patch
BaseContext.__copy__ = patched_copy
