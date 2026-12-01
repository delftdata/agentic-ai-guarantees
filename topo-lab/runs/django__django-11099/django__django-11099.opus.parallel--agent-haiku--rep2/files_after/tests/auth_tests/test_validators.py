from django.contrib.auth.validators import ASCIIUsernameValidator, UnicodeUsernameValidator
from django.core.exceptions import ValidationError
from django.test import TestCase


class ASCIIUsernameValidatorTests(TestCase):
    """Tests for ASCIIUsernameValidator"""

    def setUp(self):
        self.validator = ASCIIUsernameValidator()

    def test_valid_usernames(self):
        """Test that valid usernames are accepted"""
        valid_usernames = [
            'username',
            'user.name',
            'user@example',
            'user+name',
            'user-name',
            'user_name',
            'user123',
            '123',
            'U',
            '_user',
            '.user',
            '+user',
            '-user',
            'user.name@example+test-case_123',
        ]
        for username in valid_usernames:
            with self.subTest(username=username):
                # Should not raise
                self.validator(username)

    def test_invalid_usernames(self):
        """Test that invalid usernames are rejected"""
        invalid_usernames = [
            'user name',      # Space
            'user#name',      # Invalid character
            'user$name',      # Invalid character
            'user%name',      # Invalid character
            'user&name',      # Invalid character
            'user*name',      # Invalid character
            'user(name)',     # Parentheses
            'user[name]',     # Brackets
            'user{name}',     # Braces
            'user|name',      # Pipe
            'user\\name',     # Backslash
            'user/name',      # Forward slash
            'user:name',      # Colon
            'user;name',      # Semicolon
            'user"name',      # Quote
            "user'name",      # Single quote
            'user`name',      # Backtick
            'user~name',      # Tilde
            'user=name',      # Equals
            'user<name>',     # Angle brackets
            'user,name',      # Comma
            'user?name',      # Question mark
            'user!name',      # Exclamation
            'ñoño',           # Non-ASCII
            'мир',            # Cyrillic
            '用户',             # Chinese
        ]
        for username in invalid_usernames:
            with self.subTest(username=username):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_trailing_newline_rejected(self):
        """Test that usernames with trailing newline are rejected"""
        usernames_with_trailing_newline = [
            'username\n',
            'user.name\n',
            'user+name\n',
            'user-name\n',
            'user_name\n',
            'user123\n',
            'valid\n',
        ]
        for username in usernames_with_trailing_newline:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_leading_newline_rejected(self):
        """Test that usernames with leading newline are rejected"""
        usernames_with_leading_newline = [
            '\nusername',
            '\nuser.name',
            '\nuser+name',
        ]
        for username in usernames_with_leading_newline:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_newline_in_middle_rejected(self):
        """Test that usernames with newline in the middle are rejected"""
        usernames_with_middle_newline = [
            'user\nname',
            'user.na\nme',
            'use\nrname',
        ]
        for username in usernames_with_middle_newline:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_multiple_trailing_newlines_rejected(self):
        """Test that usernames with multiple trailing newlines are rejected"""
        usernames_with_multiple_newlines = [
            'username\n\n',
            'username\n\n\n',
        ]
        for username in usernames_with_multiple_newlines:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_whitespace_variants_rejected(self):
        """Test that usernames with various whitespace are rejected"""
        usernames_with_whitespace = [
            'username\r',       # Carriage return
            'username\r\n',     # Windows newline
            'username\t',       # Tab
            'username ',        # Trailing space
            ' username',        # Leading space
        ]
        for username in usernames_with_whitespace:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_empty_string_rejected(self):
        """Test that empty string is rejected"""
        with self.assertRaises(ValidationError):
            self.validator('')


class UnicodeUsernameValidatorTests(TestCase):
    """Tests for UnicodeUsernameValidator"""

    def setUp(self):
        self.validator = UnicodeUsernameValidator()

    def test_valid_ascii_usernames(self):
        """Test that valid ASCII usernames are accepted"""
        valid_usernames = [
            'username',
            'user.name',
            'user@example',
            'user+name',
            'user-name',
            'user_name',
            'user123',
            '123',
            'U',
        ]
        for username in valid_usernames:
            with self.subTest(username=username):
                # Should not raise
                self.validator(username)

    def test_valid_unicode_usernames(self):
        """Test that valid Unicode usernames are accepted"""
        valid_usernames = [
            'ñoño',
            'мир',
            '用户',
            'ユーザー',
            'उपयोगकर्ता',
            '사용자',
        ]
        for username in valid_usernames:
            with self.subTest(username=username):
                # Should not raise
                self.validator(username)

    def test_invalid_usernames(self):
        """Test that invalid usernames are rejected"""
        invalid_usernames = [
            'user name',      # Space
            'user#name',      # Invalid character
            'user$name',      # Invalid character
            'user%name',      # Invalid character
            'user&name',      # Invalid character
            'user*name',      # Invalid character
            'user(name)',     # Parentheses
            'user[name]',     # Brackets
            'user{name}',     # Braces
            'user|name',      # Pipe
            'user\\name',     # Backslash
            'user/name',      # Forward slash
            'user:name',      # Colon
            'user;name',      # Semicolon
            'user"name',      # Quote
            "user'name",      # Single quote
            'user`name',      # Backtick
            'user~name',      # Tilde
            'user=name',      # Equals
            'user<name>',     # Angle brackets
            'user,name',      # Comma
            'user?name',      # Question mark
            'user!name',      # Exclamation
        ]
        for username in invalid_usernames:
            with self.subTest(username=username):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_trailing_newline_rejected(self):
        """Test that usernames with trailing newline are rejected"""
        usernames_with_trailing_newline = [
            'username\n',
            'ñoño\n',
            'мир\n',
            '用户\n',
            'valid\n',
        ]
        for username in usernames_with_trailing_newline:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_leading_newline_rejected(self):
        """Test that usernames with leading newline are rejected"""
        usernames_with_leading_newline = [
            '\nusername',
            '\nñoño',
            '\nмир',
        ]
        for username in usernames_with_leading_newline:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_newline_in_middle_rejected(self):
        """Test that usernames with newline in the middle are rejected"""
        usernames_with_middle_newline = [
            'user\nname',
            'ñoñ\nо',
            'ми\nр',
        ]
        for username in usernames_with_middle_newline:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_multiple_trailing_newlines_rejected(self):
        """Test that usernames with multiple trailing newlines are rejected"""
        usernames_with_multiple_newlines = [
            'username\n\n',
            'ñoño\n\n\n',
        ]
        for username in usernames_with_multiple_newlines:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_whitespace_variants_rejected(self):
        """Test that usernames with various whitespace are rejected"""
        usernames_with_whitespace = [
            'username\r',       # Carriage return
            'username\r\n',     # Windows newline
            'username\t',       # Tab
            'username ',        # Trailing space
            ' username',        # Leading space
        ]
        for username in usernames_with_whitespace:
            with self.subTest(username=repr(username)):
                with self.assertRaises(ValidationError):
                    self.validator(username)

    def test_empty_string_rejected(self):
        """Test that empty string is rejected"""
        with self.assertRaises(ValidationError):
            self.validator('')
