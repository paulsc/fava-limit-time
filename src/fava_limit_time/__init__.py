from functools import wraps

from fava.ext import FavaExtensionBase


class DefaultTime(FavaExtensionBase):
    """Apply a time filter when none is given."""

    def after_load_file(self):
        original = self.ledger.get_filtered
        if getattr(original, "default_time", False):
            return

        @wraps(original)
        def get_filtered(account=None, filter=None, time=None):
            if time == "all":
                time = None
            else:
                time = time or "year"
            return original(account=account, filter=filter, time=time)

        get_filtered.default_time = True
        get_filtered.cache_clear = original.cache_clear
        self.ledger.get_filtered = get_filtered
