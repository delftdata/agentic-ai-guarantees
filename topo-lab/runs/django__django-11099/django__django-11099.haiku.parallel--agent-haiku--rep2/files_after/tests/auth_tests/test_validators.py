import re
import unittest

from django.contrib.auth.validators import ASCIIUsernameValidator, UnicodeUsernameValidator
from django.core.exceptions import ValidationError


class ASCIIUsernameValidatorTestCase(unittest.TestCase):
    def setUp(self):
        self.validator = ASCIIUsernameValidator()

    def test_valid_username(self):
        """Test that valid usernames are accepted."""
        valid_usernames = [
            'user',
            'user123',
            'user.name',
            'user@example',
            'user+name',
            'user-name',
            'user_name',
            'USER',
            '_user',
            '123',
        ]
        for username in valid_usernames:
            with self.subTest(username=username):
                # Should not raise ValidationError
                self.validator(username)

    def test_invalid_characters(self):
        """Test that invalid characters are rejected."""
        invalid_usernames = [
            'user name',  # space
            'user#name',  # hash
            'user$name',  # dollar
            'user&name',  # ampersand
            'user!name',  # exclamation
            'user(name)',  # parentheses
        ]
        for username in invalid_usernames:
            with self.subTest(username=username):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_trailing_newline_rejected(self):
        """Test that usernames with trailing newlines are rejected."""
        invalid_usernames = [
            'validuser\n',
            'user\n',
            'admin\n',
            'test\n',
        ]
        for username in invalid_usernames:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_leading_newline_rejected(self):
        """Test that usernames with leading newlines are rejected."""
        invalid_usernames = [
            '\nvaliduser',
            '\nuser',
            '\nadmin',
            '\ntest',
        ]
        for username in invalid_usernames:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_embedded_newline_rejected(self):
        """Test that usernames with embedded newlines are rejected."""
        invalid_usernames = [
            'valid\nuser',
            'user\nname',
            'admin\ntest',
            'test\n\nuser',
        ]
        for username in invalid_usernames:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_multiple_trailing_newlines_rejected(self):
        """Test that usernames with multiple trailing newlines are rejected."""
        invalid_usernames = [
            'validuser\n\n',
            'user\n\n\n',
            'admin\n\n',
        ]
        for username in invalid_usernames:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_carriage_return_rejected(self):
        """Test that usernames with carriage returns are rejected."""
        invalid_usernames = [
            'validuser\r',
            'user\r',
            '\ruser',
            'user\rname',
        ]
        for username in invalid_usernames:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_tab_character_rejected(self):
        """Test that usernames with tab characters are rejected."""
        invalid_usernames = [
            'validuser\t',
            'user\t',
            '\tuser',
            'user\tname',
        ]
        for username in invalid_usernames:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_regex_uses_absolute_anchors(self):
        """Test that the validator regex uses \\A and \\Z anchors."""
        regex_pattern = self.validator.regex.pattern
        self.assertIn(r'\A', regex_pattern, "Regex should use \\A anchor")
        self.assertIn(r'\Z', regex_pattern, "Regex should use \\Z anchor")
        # Should NOT use ^ and $ for the outer anchors
        # (there might be ^ inside character classes like [^...] but outer should be \A and \Z)


class UnicodeUsernameValidatorTestCase(unittest.TestCase):
    def setUp(self):
        self.validator = UnicodeUsernameValidator()

    def test_valid_username(self):
        """Test that valid usernames are accepted."""
        valid_usernames = [
            'user',
            'user123',
            'user.name',
            'user@example',
            'user+name',
            'user-name',
            'user_name',
            'USER',
            '_user',
            '123',
            'üser',  # unicode character
            'ñame',  # unicode character
            '用户',  # Chinese characters
        ]
        for username in valid_usernames:
            with self.subTest(username=username):
                # Should not raise ValidationError
                self.validator(username)

    def test_invalid_characters(self):
        """Test that invalid characters are rejected."""
        invalid_usernames = [
            'user name',  # space
            'user#name',  # hash
            'user$name',  # dollar
            'user&name',  # ampersand
            'user!name',  # exclamation
        ]
        for username in invalid_usernames:
            with self.subTest(username=username):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_trailing_newline_rejected(self):
        """Test that usernames with trailing newlines are rejected."""
        invalid_usernames = [
            'validuser\n',
            'user\n',
            'admin\n',
            'üser\n',
            '用户\n',
        ]
        for username in invalid_usernames:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_leading_newline_rejected(self):
        """Test that usernames with leading newlines are rejected."""
        invalid_usernames = [
            '\nvaliduser',
            '\nuser',
            '\nadmin',
            '\nüser',
            '\n用户',
        ]
        for username in invalid_usernames:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_embedded_newline_rejected(self):
        """Test that usernames with embedded newlines are rejected."""
        invalid_usernames = [
            'valid\nuser',
            'user\nname',
            'admin\ntest',
            'üser\nname',
            '用\n户',
        ]
        for username in invalid_usernames:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_multiple_trailing_newlines_rejected(self):
        """Test that usernames with multiple trailing newlines are rejected."""
        invalid_usernames = [
            'validuser\n\n',
            'user\n\n\n',
            'admin\n\n',
            'üser\n\n',
        ]
        for username in invalid_usernames:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_carriage_return_rejected(self):
        """Test that usernames with carriage returns are rejected."""
        invalid_usernames = [
            'validuser\r',
            'user\r',
            '\ruser',
            'user\rname',
            'üser\r',
        ]
        for username in invalid_usernames:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_tab_character_rejected(self):
        """Test that usernames with tab characters are rejected."""
        invalid_usernames = [
            'validuser\t',
            'user\t',
            '\tuser',
            'user\tname',
            'üser\t',
        ]
        for username in invalid_usernames:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_regex_uses_absolute_anchors(self):
        """Test that the validator regex uses \\A and \\Z anchors."""
        regex_pattern = self.validator.regex.pattern
        self.assertIn(r'\A', regex_pattern, "Regex should use \\A anchor")
        self.assertIn(r'\Z', regex_pattern, "Regex should use \\Z anchor")
