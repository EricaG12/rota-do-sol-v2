"""Validações compartilhadas de cadastro e perfil pessoal."""

import re
import unicodedata


TERMS_VERSION = '2026-11-11-minuta-v2'

JS_SPACE = (
    '\u0009\u000a\u000b\u000c\u000d\u0020'
    '\u00a0\u1680\u2000\u2001\u2002\u2003'
    '\u2004\u2005\u2006\u2007\u2008\u2009'
    '\u200a\u2028\u2029\u202f\u205f\u3000\ufeff'
)

EMAIL = re.compile(
    r"^[a-z0-9!#$%&'*+/=?^_`{|}~-]+"
    r"(?:\.[a-z0-9!#$%&'*+/=?^_`{|}~-]+)*"
    r"@[a-z0-9](?:[a-z0-9-]*[a-z0-9])?"
    r"(?:\.[a-z0-9](?:[a-z0-9-]*[a-z0-9])?)+$"
)


def trim(text):
    return text.strip(JS_SPACE)


def length(text):
    return len(text.encode('utf-16-le', 'surrogatepass')) // 2


def validate_profile_fields(data):
    """Valida os campos compartilhados pelo cadastro e perfil."""

    errors = {}

    if not isinstance(data, dict):
        return {'general': 'Confira os dados informados.'}, {}

    name = (
        re.sub(
            ' +',
            ' ',
            trim(unicodedata.normalize('NFC', data['full_name']))
        )
        if isinstance(data.get('full_name'), str)
        else ''
    )

    username = (
        trim(data['username']).lower()
        if isinstance(data.get('username'), str)
        else ''
    )

    email = (
        trim(data['email']).lower()
        if isinstance(data.get('email'), str)
        else ''
    )

    if not 2 <= length(name) <= 120 or re.search(
        '[\x00-\x1f\x7f]', name
    ):
        errors['full_name'] = (
            'Informe seu nome completo (2 a 120 caracteres).'
        )

    if not re.fullmatch('[a-z0-9_]{3,32}', username):
        errors['username'] = (
            'Use 3 a 32 letras sem acentos, números ou sublinhado.'
        )

    if (
        length(email) > 254
        or not EMAIL.fullmatch(email)
        or length(email.split('@')[0]) > 64
    ):
        errors['email'] = 'Informe um e-mail válido.'

    # PostgreSQL não aceita surrogates isolados em campos textuais.
    if any(
        any(0xd800 <= ord(c) <= 0xdfff for c in value)
        for value in (name, username, email)
    ):
        errors['general'] = 'Confira os dados informados.'

    return errors, {
        'full_name': name,
        'username': username,
        'email': email,
    }


def validate_registration(data):
    """Valida os dados necessários para criar uma conta."""

    errors = {}

    if not isinstance(data, dict):
        return {'general': 'Confira os dados informados.'}, {}

    allowed = {
        'full_name',
        'username',
        'email',
        'password',
        'confirm_password',
        'accept_terms',
        'terms_version',
    }

    if set(data) - allowed:
        errors['general'] = 'Confira os dados informados.'

    profile_errors, profile = validate_profile_fields(data)

    errors.update(profile_errors)

    password = (
        data.get('password')
        if isinstance(data.get('password'), str)
        else ''
    )

    if not 15 <= length(password) <= 128:
        errors['password'] = 'Use uma senha de 15 a 128 caracteres.'

    if (
        not isinstance(data.get('confirm_password'), str)
        or data['confirm_password'] != password
    ):
        errors['confirm_password'] = 'As senhas não coincidem.'

    if data.get('accept_terms') is not True:
        errors['accept_terms'] = (
            'Você precisa aceitar os Termos de Uso.'
        )

    if data.get('terms_version') != TERMS_VERSION:
        errors['accept_terms'] = (
            'Leia e aceite a versão atual dos Termos de Uso.'
        )

    return errors, {
        **profile,
        'password': password,
    }