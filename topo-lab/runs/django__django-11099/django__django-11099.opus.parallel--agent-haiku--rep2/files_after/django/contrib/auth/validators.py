import re

from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _


class ASCIIUsernameValidator:
    """
    Validator for ASCII usernames. Allows alphanumeric characters, as well as
    @, +, ., and - characters.
    """
    regex = r'\A[\w.@+-]+\Z'
    message = _('Enter a valid username. This value may contain only English letters, numbers, and @/./+/-/_ characters.')
    flags = 0

    def __call__(self, value):
        if not re.match(self.regex, value, self.flags):
            raise ValidationError(self.message, code='invalid')


class UnicodeUsernameValidator:
    """
    Validator for Unicode usernames. Allows unicode alphanumeric characters, as
    well as @, +, ., and - characters.
    """
    regex = r'\A[\w.@+-]+\Z'
    message = _('Enter a valid username. This value may contain only letters, numbers, and @/./+/-/_ characters.')
    flags = re.UNICODE

    def __call__(self, value):
        if not re.match(self.regex, value, self.flags):
            raise ValidationError(self.message, code='invalid')
