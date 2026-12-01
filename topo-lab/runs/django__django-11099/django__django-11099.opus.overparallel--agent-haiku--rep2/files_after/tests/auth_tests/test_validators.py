from django.contrib.auth.validators import (
    ASCIIUsernameValidator,
    UnicodeUsernameValidator,
)
from django.core.exceptions import ValidationError
from django.test import SimpleTestCase


class ASCIIUsernameValidatorTests(SimpleTestCase):
    validator = ASCIIUsernameValidator()

    def test_valid_usernames(self):
        """Test that valid usernames are accepted."""
        valid_usernames = [
            'user123',
            'john_doe',
            'jane.smith',
            'test+user',
            'admin-user',
            'a',
            'user@domain',
            '_user_',
            '+user+',
            '-user-',
            '.user.',
            'mixed_chars.123@test+user-name',
        ]
        for username in valid_usernames:
            with self.subTest(username=username):
                # Should not raise
                self.validator(username)

    def test_invalid_usernames(self):
        """Test that invalid usernames are rejected."""
        invalid_usernames = [
            'user name',  # space
            'user\nname',  # newline
            'user\ttab',  # tab
            'userñame',  # non-ASCII
            'user#hash',  # invalid character
            'user$dollar',  # invalid character
            'user%percent',  # invalid character
            'user&ampersand',  # invalid character
            'user*asterisk',  # invalid character
            'user(paren)',  # invalid character
        ]
        for username in invalid_usernames:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_trailing_newline_rejected(self):
        """Test that usernames with trailing newlines are rejected."""
        with self.assertRaises(ValidationError):
            self.validator('validuser\n')

    def test_leading_newline_rejected(self):
        """Test that usernames with leading newlines are rejected."""
        with self.assertRaises(ValidationError):
            self.validator('\nvaliduser')

    def test_embedded_newline_rejected(self):
        """Test that usernames with embedded newlines are rejected."""
        with self.assertRaises(ValidationError):
            self.validator('valid\nuser')

    def test_empty_username_rejected(self):
        """Test that empty usernames are rejected."""
        with self.assertRaises(ValidationError):
            self.validator('')


class UnicodeUsernameValidatorTests(SimpleTestCase):
    validator = UnicodeUsernameValidator()

    def test_valid_usernames(self):
        """Test that valid usernames are accepted."""
        valid_usernames = [
            'user123',
            'john_doe',
            'jane.smith',
            'test+user',
            'admin-user',
            'a',
            'user@domain',
            '_user_',
            '+user+',
            '-user-',
            '.user.',
            'mixed_chars.123@test+user-name',
            'userñame',  # Unicode allowed
            'user名前',  # Unicode characters
            'useräöü',  # German umlauts
        ]
        for username in valid_usernames:
            with self.subTest(username=username):
                # Should not raise
                self.validator(username)

    def test_invalid_usernames(self):
        """Test that invalid usernames are rejected."""
        invalid_usernames = [
            'user name',  # space
            'user\nname',  # newline
            'user\ttab',  # tab
            'user#hash',  # invalid character
            'user$dollar',  # invalid character
            'user%percent',  # invalid character
            'user&ampersand',  # invalid character
            'user*asterisk',  # invalid character
            'user(paren)',  # invalid character
        ]
        for username in invalid_usernames:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_trailing_newline_rejected(self):
        """Test that usernames with trailing newlines are rejected."""
        with self.assertRaises(ValidationError):
            self.validator('validuser\n')

    def test_leading_newline_rejected(self):
        """Test that usernames with leading newlines are rejected."""
        with self.assertRaises(ValidationError):
            self.validator('\nvaliduser')

    def test_embedded_newline_rejected(self):
        """Test that usernames with embedded newlines are rejected."""
        with self.assertRaises(ValidationError):
            self.validator('valid\nuser')

    def test_empty_username_rejected(self):
        """Test that empty usernames are rejected."""
        with self.assertRaises(ValidationError):
            self.validator('')
