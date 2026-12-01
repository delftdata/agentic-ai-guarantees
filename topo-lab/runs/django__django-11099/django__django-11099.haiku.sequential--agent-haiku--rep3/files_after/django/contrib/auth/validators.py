import re
from django.core.exceptions import ValidationError
from django.utils.translation import gettext as _


class ASCIIUsernameValidator:
    """
    Validate that the username contains only ASCII letters, numbers and @/./+/-/_ characters.
    """
    regex = r'\A[\w.@+-]+\Z'
    message = _(
        'Enter a valid username. This value may contain only English letters, '
        'numbers, and @/./+/-/_ characters.'
    )
    flags = re.ASCII

    def __call__(self, value):
        if not re.match(self.regex, value, self.flags):
            raise ValidationError(self.message, code='invalid')


class UnicodeUsernameValidator:
    """
    Validate that the username contains only unicode letters, numbers and @/./+/-/_ characters.
    """
    regex = r'\A[\w.@+-]+\Z'
    message = _(
        'Enter a valid username. This value may contain only letters, '
        'numbers, and @/./+/-/_ characters.'
    )
    flags = 0

    def __call__(self, value):
        if not re.match(self.regex, value, self.flags):
            raise ValidationError(self.message, code='invalid')


def ascii_username_validator(value):
    validator = ASCIIUsernameValidator()
    return validator(value)


def unicode_username_validator(value):
    validator = UnicodeUsernameValidator()
    return validator(value)
