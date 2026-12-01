from django.contrib.auth import validators
from django.core.exceptions import ValidationError
from django.test import TestCase


class ASCIIUsernameValidatorTests(TestCase):
    def test_valid_usernames(self):
        validator = validators.ASCIIUsernameValidator()
        for username in ('east', 'west', 'north_west', 'Mary.Smith', 'user+site'):
            self.assertIsNone(validator(username))

    def test_invalid_usernames(self):
        validator = validators.ASCIIUsernameValidator()
        invalid_usernames = (
            'jean_-paul',  # contains hyphen and underscore
            'Раб',  # contains Cyrillic characters
            'جان',  # contains Arabic characters
        )
        for invalid_username in invalid_usernames:
            with self.assertRaises(ValidationError):
                validator(invalid_username)


class UnicodeUsernameValidatorTests(TestCase):
    def test_valid_usernames(self):
        validator = validators.UnicodeUsernameValidator()
        for username in ('east', 'west', 'north_west', 'Mary.Smith', 'user+site', 'Раб', 'جان'):
            self.assertIsNone(validator(username))

    def test_invalid_usernames(self):
        validator = validators.UnicodeUsernameValidator()
        invalid_usernames = (
            'jean_-paul',  # contains hyphen and underscore
        )
        for invalid_username in invalid_usernames:
            with self.assertRaises(ValidationError):
                validator(invalid_username)


class UsernameValidatorsTrailingNewlineTests(TestCase):
    """
    Tests for ASCIIUsernameValidator and UnicodeUsernameValidator
    to ensure they reject usernames with trailing newlines.
    
    See: https://github.com/django/django/issues/11099
    """

    def test_ascii_validator_rejects_trailing_newline(self):
        """ASCIIUsernameValidator should reject usernames with trailing newlines."""
        validator = validators.ASCIIUsernameValidator()
        # Test with trailing newline
        with self.assertRaises(ValidationError):
            validator('validusername\n')
        # Test with multiple trailing newlines
        with self.assertRaises(ValidationError):
            validator('validusername\n\n')

    def test_ascii_validator_accepts_valid_usernames(self):
        """ASCIIUsernameValidator should accept valid usernames."""
        validator = validators.ASCIIUsernameValidator()
        # These should not raise ValidationError
        validator('validusername')
        validator('valid.username')
        validator('valid+username')
        validator('valid-username')
        validator('valid@username')
        validator('valid_username')
        validator('123')
        validator('a')

    def test_unicode_validator_rejects_trailing_newline(self):
        """UnicodeUsernameValidator should reject usernames with trailing newlines."""
        validator = validators.UnicodeUsernameValidator()
        # Test with trailing newline
        with self.assertRaises(ValidationError):
            validator('validusername\n')
        # Test with multiple trailing newlines
        with self.assertRaises(ValidationError):
            validator('validusername\n\n')
        # Test with unicode characters and trailing newline
        with self.assertRaises(ValidationError):
            validator('válíd\n')

    def test_unicode_validator_accepts_valid_usernames(self):
        """UnicodeUsernameValidator should accept valid usernames."""
        validator = validators.UnicodeUsernameValidator()
        # These should not raise ValidationError
        validator('validusername')
        validator('valid.username')
        validator('valid+username')
        validator('valid-username')
        validator('valid@username')
        validator('valid_username')
        validator('123')
        validator('a')
        # Unicode characters should be accepted
        validator('válíd')
        validator('用户')
        validator('пользователь')

    def test_ascii_validator_rejects_embedded_newline(self):
        """ASCIIUsernameValidator should reject usernames with embedded newlines."""
        validator = validators.ASCIIUsernameValidator()
        with self.assertRaises(ValidationError):
            validator('valid\nusername')

    def test_unicode_validator_rejects_embedded_newline(self):
        """UnicodeUsernameValidator should reject usernames with embedded newlines."""
        validator = validators.UnicodeUsernameValidator()
        with self.assertRaises(ValidationError):
            validator('valid\nusername')
