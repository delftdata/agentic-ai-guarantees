from django.contrib.auth.validators import (
    ASCIIUsernameValidator,
    UnicodeUsernameValidator,
)
from django.core.exceptions import ValidationError
from django.test import TestCase


class ASCIIUsernameValidatorTests(TestCase):
    def setUp(self):
        self.validator = ASCIIUsernameValidator()

    def test_valid_usernames(self):
        """Test that valid usernames are accepted."""
        valid_usernames = [
            'valid_username',
            'user123',
            'user.name',
            'user+name',
            'user-name',
            'user@domain',
            'ValidUser',
            'a',
            'Z',
            '0',
            '_',
            '.',
            '@',
            '+',
            '-',
        ]
        for username in valid_usernames:
            with self.subTest(username=username):
                # Should not raise
                self.validator(username)

    def test_username_with_trailing_newline(self):
        """Test that usernames with trailing newline are rejected."""
        with self.assertRaises(ValidationError):
            self.validator('trailingnewline\n')

    def test_username_with_leading_newline(self):
        """Test that usernames with leading newline are rejected."""
        with self.assertRaises(ValidationError):
            self.validator('\nleadingnewline')

    def test_username_with_embedded_newline(self):
        """Test that usernames with embedded newline are rejected."""
        with self.assertRaises(ValidationError):
            self.validator('embedded\nnewline')

    def test_username_with_other_whitespace(self):
        """Test that usernames with other whitespace are rejected."""
        invalid_usernames = [
            'username\t',  # trailing tab
            '\tusername',  # leading tab
            'user name',   # space
            'username\r',  # carriage return
            'username\r\n',  # CRLF
        ]
        for username in invalid_usernames:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_empty_username(self):
        """Test that empty username is rejected."""
        with self.assertRaises(ValidationError):
            self.validator('')

    def test_username_with_invalid_characters(self):
        """Test that usernames with invalid characters are rejected."""
        invalid_usernames = [
            'user#name',
            'user$name',
            'user%name',
            'user&name',
            'user*name',
            'user(name',
            'user)name',
        ]
        for username in invalid_usernames:
            with self.subTest(username=username):
                with self.assertRaises(ValidationError):
                    self.validator(username)


class UnicodeUsernameValidatorTests(TestCase):
    def setUp(self):
        self.validator = UnicodeUsernameValidator()

    def test_valid_usernames(self):
        """Test that valid usernames are accepted."""
        valid_usernames = [
            'valid_username',
            'user123',
            'user.name',
            'user+name',
            'user-name',
            'user@domain',
            'ValidUser',
            'a',
            'Z',
            '0',
            '_',
            '.',
            '@',
            '+',
            '-',
        ]
        for username in valid_usernames:
            with self.subTest(username=username):
                # Should not raise
                self.validator(username)

    def test_valid_unicode_usernames(self):
        """Test that valid unicode usernames are accepted."""
        valid_usernames = [
            'üser',
            'user_café',
            'ñame',
            'user_123_😀',
        ]
        for username in valid_usernames:
            with self.subTest(username=username):
                # Should not raise
                self.validator(username)

    def test_username_with_trailing_newline(self):
        """Test that usernames with trailing newline are rejected."""
        with self.assertRaises(ValidationError):
            self.validator('trailingnewline\n')

    def test_username_with_leading_newline(self):
        """Test that usernames with leading newline are rejected."""
        with self.assertRaises(ValidationError):
            self.validator('\nleadingnewline')

    def test_username_with_embedded_newline(self):
        """Test that usernames with embedded newline are rejected."""
        with self.assertRaises(ValidationError):
            self.validator('embedded\nnewline')

    def test_username_with_other_whitespace(self):
        """Test that usernames with other whitespace are rejected."""
        invalid_usernames = [
            'username\t',  # trailing tab
            '\tusername',  # leading tab
            'user name',   # space
            'username\r',  # carriage return
            'username\r\n',  # CRLF
        ]
        for username in invalid_usernames:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_empty_username(self):
        """Test that empty username is rejected."""
        with self.assertRaises(ValidationError):
            self.validator('')

    def test_username_with_invalid_characters(self):
        """Test that usernames with invalid characters are rejected."""
        invalid_usernames = [
            'user#name',
            'user$name',
            'user%name',
            'user&name',
            'user*name',
            'user(name',
            'user)name',
        ]
        for username in invalid_usernames:
            with self.subTest(username=username):
                with self.assertRaises(ValidationError):
                    self.validator(username)
