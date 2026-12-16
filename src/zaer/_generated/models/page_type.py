from enum import StrEnum

class PageType(StrEnum):
    CART = "cart"
    CHECKOUT = "checkout"
    CONTENT = "content"
    ERROR = "error"
    FORM = "form"
    HELP = "help"
    HOME = "home"
    LISTING = "listing"
    LOGIN = "login"
    OTHER = "other"
    PRODUCT = "product"
    SEARCH_RESULTS = "search_results"
    SIGN_UP = "sign_up"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "PageType":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
