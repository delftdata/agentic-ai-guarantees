import re

from django.contrib.auth.validators import ASCIIUsernameValidator, UnicodeUsernameValidator
from django.core.exceptions import ValidationError
from django.test import TestCase


class ASCIIUsernameValidatorTests(TestCase):
    def setUp(self):
        self.validator = ASCIIUsernameValidator()

    def test_valid_usernames(self):
        """Valid usernames should pass validation."""
        valid_usernames = [
            'user',
            'User',
            'USER',
            'user123',
            'user.name',
            'user@domain',
            'user+tag',
            'user-name',
            'u',
            '_user',
            'user_name',
            'user.name@example.com',
            'user+test-name_123',
        ]
        for username in valid_usernames:
            with self.subTest(username=username):
                # Should not raise ValidationError
                self.validator(username)

    def test_trailing_newline_lf_rejected(self):
        """Username with trailing LF (Unix newline) should be rejected."""
        with self.assertRaises(ValidationError):
            self.validator('user\n')

    def test_trailing_newline_crlf_rejected(self):
        """Username with trailing CRLF (Windows newline) should be rejected."""
        with self.assertRaises(ValidationError):
            self.validator('user\r\n')

    def test_trailing_newline_cr_rejected(self):
        """Username with trailing CR (old Mac newline) should be rejected."""
        with self.assertRaises(ValidationError):
            self.validator('user\r')

    def test_leading_newline_rejected(self):
        """Username with leading newline should be rejected."""
        with self.assertRaises(ValidationError):
            self.validator('\nuser')

    def test_embedded_newline_rejected(self):
        """Username with embedded newline should be rejected."""
        with self.assertRaises(ValidationError):
            self.validator('user\nname')

    def test_trailing_tab_rejected(self):
        """Username with trailing tab should be rejected."""
        with self.assertRaises(ValidationError):
            self.validator('user\t')

    def test_trailing_space_rejected(self):
        """Username with trailing space should be rejected."""
        with self.assertRaises(ValidationError):
            self.validator('user ')

    def test_leading_space_rejected(self):
        """Username with leading space should be rejected."""
        with self.assertRaises(ValidationError):
            self.validator(' user')

    def test_various_newline_combinations_rejected(self):
        """Various newline combinations should all be rejected."""
        invalid_usernames_with_newlines = [
            'user\n',
            'user\r',
            'user\r\n',
            'user\n\n',
            'user\r\r',
            'user\r\n\r\n',
            'validuser\n',
            'validuser\r\n',
            '123\n',
            'user+tag\n',
            'user.name\r\n',
        ]
        for username in invalid_usernames_with_newlines:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_invalid_characters_rejected(self):
        """Usernames with invalid characters should be rejected."""
        invalid_usernames = [
            'user name',  # space in middle
            'user!',
            'user#',
            'user$',
            'user%',
            'user&',
            'user*',
            'user()',
            'user[]',
            'user{}',
            'user/',
            'user\\',
            'user|',
            'user?',
            'user:',
            'user;',
            'user,',
            'user<>',
            'user=',
            '',  # empty string
        ]
        for username in invalid_usernames:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_regex_uses_z_anchor(self):
        """Verify the validator uses \\Z anchor, not $ anchor."""
        # This test verifies the fix is in place by checking the regex pattern
        # The regex should not match strings with trailing newlines
        pattern = self.validator.regex
        
        # Valid username should match
        self.assertIsNotNone(pattern.match('validuser'))
        
        # Username with trailing newline should NOT match
        # ($ would match before the newline, \\Z would not)
        self.assertIsNone(pattern.match('validuser\n'))


class UnicodeUsernameValidatorTests(TestCase):
    def setUp(self):
        self.validator = UnicodeUsernameValidator()

    def test_valid_usernames(self):
        """Valid usernames should pass validation."""
        valid_usernames = [
            'user',
            'User',
            'USER',
            'user123',
            'user.name',
            'user@domain',
            'user+tag',
            'user-name',
            'u',
            '_user',
            'user_name',
            'user.name@example.com',
            'user+test-name_123',
        ]
        for username in valid_usernames:
            with self.subTest(username=username):
                # Should not raise ValidationError
                self.validator(username)

    def test_trailing_newline_lf_rejected(self):
        """Username with trailing LF (Unix newline) should be rejected."""
        with self.assertRaises(ValidationError):
            self.validator('user\n')

    def test_trailing_newline_crlf_rejected(self):
        """Username with trailing CRLF (Windows newline) should be rejected."""
        with self.assertRaises(ValidationError):
            self.validator('user\r\n')

    def test_trailing_newline_cr_rejected(self):
        """Username with trailing CR (old Mac newline) should be rejected."""
        with self.assertRaises(ValidationError):
            self.validator('user\r')

    def test_leading_newline_rejected(self):
        """Username with leading newline should be rejected."""
        with self.assertRaises(ValidationError):
            self.validator('\nuser')

    def test_embedded_newline_rejected(self):
        """Username with embedded newline should be rejected."""
        with self.assertRaises(ValidationError):
            self.validator('user\nname')

    def test_trailing_tab_rejected(self):
        """Username with trailing tab should be rejected."""
        with self.assertRaises(ValidationError):
            self.validator('user\t')

    def test_trailing_space_rejected(self):
        """Username with trailing space should be rejected."""
        with self.assertRaises(ValidationError):
            self.validator('user ')

    def test_leading_space_rejected(self):
        """Username with leading space should be rejected."""
        with self.assertRaises(ValidationError):
            self.validator(' user')

    def test_various_newline_combinations_rejected(self):
        """Various newline combinations should all be rejected."""
        invalid_usernames_with_newlines = [
            'user\n',
            'user\r',
            'user\r\n',
            'user\n\n',
            'user\r\r',
            'user\r\n\r\n',
            'validuser\n',
            'validuser\r\n',
            '123\n',
            'user+tag\n',
            'user.name\r\n',
        ]
        for username in invalid_usernames_with_newlines:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_invalid_characters_rejected(self):
        """Usernames with invalid characters should be rejected."""
        invalid_usernames = [
            'user name',  # space in middle
            'user!',
            'user#',
            'user$',
            'user%',
            'user&',
            'user*',
            'user()',
            'user[]',
            'user{}',
            'user/',
            'user\\',
            'user|',
            'user?',
            'user:',
            'user;',
            'user,',
            'user<>',
            'user=',
            '',  # empty string
        ]
        for username in invalid_usernames:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_regex_uses_z_anchor(self):
        """Verify the validator uses \\Z anchor, not $ anchor."""
        # This test verifies the fix is in place by checking the regex pattern
        # The regex should not match strings with trailing newlines
        pattern = self.validator.regex
        
        # Valid username should match
        self.assertIsNotNone(pattern.match('validuser'))
        
        # Username with trailing newline should NOT match
        # ($ would match before the newline, \\Z would not)
        self.assertIsNone(pattern.match('validuser\n'))
