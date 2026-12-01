import re

from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _


class ASCIIUsernameValidator:
    """
    Validate that the username contains only ASCII letters, numbers and the characters:
    . @ + - _
    """
    regex = r'\A[\w.@+-]+\Z'
    message = _(
        'Enter a valid username. This value may contain only ASCII letters, '
        'numbers, and the characters: . @ + - _'
    )
    flags = re.ASCII

    def __call__(self, value):
        if not re.match(self.regex, value, self.flags):
            raise ValidationError(self.message, code='invalid')


class UnicodeUsernameValidator:
    """
    Validate that the username contains only Unicode letters, numbers and the characters:
    . @ + - _
    """
    regex = r'\A[\w.@+-]+\Z'
    message = _(
        'Enter a valid username. This value may contain only letters, '
        'numbers, and the characters: . @ + - _'
    )
    flags = 0

    def __call__(self, value):
        if not re.match(self.regex, value, self.flags):
            raise ValidationError(self.message, code='invalid')
