from django.contrib.auth.validators import ASCIIUsernameValidator, UnicodeUsernameValidator
from django.core.exceptions import ValidationError
from django.test import TestCase


class ASCIIUsernameValidatorTestCase(TestCase):
    """Test cases for ASCIIUsernameValidator."""

    def setUp(self):
        self.validator = ASCIIUsernameValidator()

    def test_valid_username(self):
        """Test that a valid ASCII username passes validation."""
        self.validator('testuser')

    def test_valid_username_with_dot(self):
        """Test that a valid username with a dot passes validation."""
        self.validator('test.user')

    def test_valid_username_with_at(self):
        """Test that a valid username with @ passes validation."""
        self.validator('test@user')

    def test_valid_username_with_plus(self):
        """Test that a valid username with + passes validation."""
        self.validator('test+user')

    def test_valid_username_with_hyphen(self):
        """Test that a valid username with hyphen passes validation."""
        self.validator('test-user')

    def test_valid_username_with_underscore(self):
        """Test that a valid username with underscore passes validation."""
        self.validator('test_user')

    def test_valid_username_with_numbers(self):
        """Test that a valid username with numbers passes validation."""
        self.validator('testuser123')

    def test_username_with_trailing_newline(self):
        """Test that a username with trailing newline is rejected."""
        with self.assertRaises(ValidationError):
            self.validator('testuser\n')

    def test_username_with_trailing_carriage_return(self):
        """Test that a username with trailing carriage return is rejected."""
        with self.assertRaises(ValidationError):
            self.validator('testuser\r')

    def test_username_with_trailing_newline_and_carriage_return(self):
        """Test that a username with trailing CRLF is rejected."""
        with self.assertRaises(ValidationError):
            self.validator('testuser\r\n')

    def test_username_with_multiple_trailing_newlines(self):
        """Test that a username with multiple trailing newlines is rejected."""
        with self.assertRaises(ValidationError):
            self.validator('testuser\n\n')

    def test_username_with_leading_newline(self):
        """Test that a username with leading newline is rejected."""
        with self.assertRaises(ValidationError):
            self.validator('\ntestuser')

    def test_username_with_embedded_newline(self):
        """Test that a username with embedded newline is rejected."""
        with self.assertRaises(ValidationError):
            self.validator('test\nuser')

    def test_username_with_trailing_space(self):
        """Test that a username with trailing space is rejected."""
        with self.assertRaises(ValidationError):
            self.validator('testuser ')

    def test_username_with_leading_space(self):
        """Test that a username with leading space is rejected."""
        with self.assertRaises(ValidationError):
            self.validator(' testuser')

    def test_username_with_embedded_space(self):
        """Test that a username with embedded space is rejected."""
        with self.assertRaises(ValidationError):
            self.validator('test user')

    def test_username_with_invalid_character(self):
        """Test that a username with invalid characters is rejected."""
        with self.assertRaises(ValidationError):
            self.validator('test#user')

    def test_empty_username(self):
        """Test that an empty username is rejected."""
        with self.assertRaises(ValidationError):
            self.validator('')

    def test_username_with_only_newline(self):
        """Test that a username consisting only of newline is rejected."""
        with self.assertRaises(ValidationError):
            self.validator('\n')


class UnicodeUsernameValidatorTestCase(TestCase):
    """Test cases for UnicodeUsernameValidator."""

    def setUp(self):
        self.validator = UnicodeUsernameValidator()

    def test_valid_username(self):
        """Test that a valid ASCII username passes validation."""
        self.validator('testuser')

    def test_valid_username_with_dot(self):
        """Test that a valid username with a dot passes validation."""
        self.validator('test.user')

    def test_valid_username_with_at(self):
        """Test that a valid username with @ passes validation."""
        self.validator('test@user')

    def test_valid_username_with_plus(self):
        """Test that a valid username with + passes validation."""
        self.validator('test+user')

    def test_valid_username_with_hyphen(self):
        """Test that a valid username with hyphen passes validation."""
        self.validator('test-user')

    def test_valid_username_with_underscore(self):
        """Test that a valid username with underscore passes validation."""
        self.validator('test_user')

    def test_valid_username_with_numbers(self):
        """Test that a valid username with numbers passes validation."""
        self.validator('testuser123')

    def test_valid_unicode_username(self):
        """Test that a valid Unicode username passes validation."""
        self.validator('üser')

    def test_valid_unicode_username_with_chinese_characters(self):
        """Test that a valid username with Chinese characters passes validation."""
        self.validator('用户')

    def test_valid_unicode_username_with_emoji(self):
        """Test that a valid username with emoji passes validation."""
        self.validator('user😀')

    def test_username_with_trailing_newline(self):
        """Test that a username with trailing newline is rejected."""
        with self.assertRaises(ValidationError):
            self.validator('testuser\n')

    def test_username_with_trailing_carriage_return(self):
        """Test that a username with trailing carriage return is rejected."""
        with self.assertRaises(ValidationError):
            self.validator('testuser\r')

    def test_username_with_trailing_newline_and_carriage_return(self):
        """Test that a username with trailing CRLF is rejected."""
        with self.assertRaises(ValidationError):
            self.validator('testuser\r\n')

    def test_username_with_multiple_trailing_newlines(self):
        """Test that a username with multiple trailing newlines is rejected."""
        with self.assertRaises(ValidationError):
            self.validator('testuser\n\n')

    def test_username_with_leading_newline(self):
        """Test that a username with leading newline is rejected."""
        with self.assertRaises(ValidationError):
            self.validator('\ntestuser')

    def test_username_with_embedded_newline(self):
        """Test that a username with embedded newline is rejected."""
        with self.assertRaises(ValidationError):
            self.validator('test\nuser')

    def test_unicode_username_with_trailing_newline(self):
        """Test that a Unicode username with trailing newline is rejected."""
        with self.assertRaises(ValidationError):
            self.validator('üser\n')

    def test_unicode_username_with_embedded_newline(self):
        """Test that a Unicode username with embedded newline is rejected."""
        with self.assertRaises(ValidationError):
            self.validator('ü\nser')

    def test_username_with_trailing_space(self):
        """Test that a username with trailing space is rejected."""
        with self.assertRaises(ValidationError):
            self.validator('testuser ')

    def test_username_with_leading_space(self):
        """Test that a username with leading space is rejected."""
        with self.assertRaises(ValidationError):
            self.validator(' testuser')

    def test_username_with_embedded_space(self):
        """Test that a username with embedded space is rejected."""
        with self.assertRaises(ValidationError):
            self.validator('test user')

    def test_username_with_invalid_character(self):
        """Test that a username with invalid characters is rejected."""
        with self.assertRaises(ValidationError):
            self.validator('test#user')

    def test_empty_username(self):
        """Test that an empty username is rejected."""
        with self.assertRaises(ValidationError):
            self.validator('')

    def test_username_with_only_newline(self):
        """Test that a username consisting only of newline is rejected."""
        with self.assertRaises(ValidationError):
            self.validator('\n')
