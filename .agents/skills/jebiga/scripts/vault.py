"""Запрос секрета только в локальном терминале. В профиле остаётся ссылка."""

import getpass
import re
import sys
import warnings


def backend():
    import keyring
    store = keyring.get_keyring()
    if type(store).__module__ not in ("keyring.backends.macOS", "keyring.backends.Windows",
                                     "keyring.backends.SecretService", "keyring.backends.kwallet"):
        raise ValueError("Нет системного хранилища.")
    return store


def read(provider, user):
    try:
        key = backend().get_password("JEBIGA." + provider, user)
        if key:
            return key
    except Exception:
        pass
    raise ValueError("Проверьте доступ к системному хранилищу.")


def prompt(provider, user):
    if not sys.stdin.isatty() or not sys.stderr.isatty():
        raise ValueError("Для ввода ключа нужен локальный терминал.")
    service = "JEBIGA." + provider
    with warnings.catch_warnings():
        warnings.simplefilter("error", getpass.GetPassWarning)
        try:
            value = getpass.getpass(f"{provider} · ключ API (Enter — пропустить) ")
        except (getpass.GetPassWarning, EOFError):
            raise ValueError("Нет защищённого ввода.") from None
    if not value:
        return None
    if not re.fullmatch(r"[!-~]+", value):
        raise ValueError("Проверьте формат ключа.")
    if sys.platform == "darwin":
        import ctypes
        security = ctypes.CDLL("/System/Library/Frameworks/Security.framework/Security")
        result = security.SecKeychainAddGenericPassword(None, len(service), service.encode(),
                                                      len(user), user.encode(), len(value), value.encode(), None)
        if result:
            raise ValueError("Запись не добавлена. Проверьте Связку ключей. Существующую запись программа сохраняет.")
        return "keychain:" + user
    try:
        store = backend()
        if not store.get_password(service, user):
            store.set_password(service, user, value)
            return "vault:" + user
    except Exception:
        pass
    raise ValueError("Проверьте системное хранилище keyring или задайте переменную окружения поставщика.")
