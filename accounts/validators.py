from django.core.exceptions import ValidationError

import re

def validation_iranian_cellphone(value):
    """
    validate the format of an iranian cellphone number.
    """
    pattern=r'^09[0-9]{9}$'
    if not re.match(pattern , value):
        raise ValidationError("Enter a valid cellphone number")
