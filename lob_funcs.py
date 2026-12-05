"""مولّد تلقائياً — مكتبة lob لـ APL.

مكتبة lob للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lob، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LOB_FUNCS = {
    "لوب_ابي_ريكويستور_API_ريكويستور": "lob.api_requestor.APIRequestor",
    "لوب_ابي_ريكويستور_API_ريكويستور_بارس_ريسبونس": "lob.api_requestor.APIRequestor.parse_response",
    "لوب_ابي_ريكويستور_API_ريكويستور_ريكويست": "lob.api_requestor.APIRequestor.request",
    "لوب_خطأ_API_خطأ": "lob.error.APIError",
    "لوب_خطأ_API_كونيكتيون_خطأ": "lob.error.APIConnectionError",
    "لوب_خطأ_اوثينتيكاتيون_خطأ": "lob.error.AuthenticationError",
    "لوب_خطأ_لوب_خطأ": "lob.error.LobError",
    "لوب_خطأ_ينفاليد_ريكويست_خطأ": "lob.error.InvalidRequestError",
    "لوب_ريساورك_API_ريساورك": "lob.resource.APIResource",
    "لوب_ريساورك_API_ريساورك_ريتريف": "lob.resource.APIResource.retrieve",
    "لوب_ريساورك_US_اضمم_لوكوب": "lob.resource.USZipLookup",
    "لوب_ريساورك_US_اوتوكومبليتيون": "lob.resource.USAutocompletion",
    "لوب_ريساورك_US_فيريفيكاتيون": "lob.resource.USVerification",
    "لوب_ريساورك_ادريس": "lob.resource.Address",
    "لوب_ريساورك_بانك_اكاونت": "lob.resource.BankAccount",
    "لوب_ريساورك_بوستكارد": "lob.resource.Postcard",
    "لوب_ريساورك_بوستكارد_إنشاء": "lob.resource.Postcard.create",
    "لوب_ريساورك_تشيك": "lob.resource.Check",
    "لوب_ريساورك_تشيك_إنشاء": "lob.resource.Check.create",
    "لوب_ريساورك_ديليتيبل_API_ريساورك": "lob.resource.DeleteableAPIResource",
    "لوب_ريساورك_ديليتيبل_API_ريساورك_احذف": "lob.resource.DeleteableAPIResource.delete",
    "لوب_ريساورك_فيريفيابل_API_ريساورك": "lob.resource.VerifiableAPIResource",
    "لوب_ريساورك_فيريفيابل_API_ريساورك_فيريفي": "lob.resource.VerifiableAPIResource.verify",
    "لوب_ريساورك_كريتيبل_API_ريساورك": "lob.resource.CreateableAPIResource",
    "لوب_ريساورك_كريتيبل_API_ريساورك_إنشاء": "lob.resource.CreateableAPIResource.create",
    "لوب_ريساورك_لوب_فورمات": "lob.resource.lob_format",
    "لوب_ريساورك_لوب_وبجيكت": "lob.resource.LobObject",
    "لوب_ريساورك_لوب_وبجيكت_كونستروكت_فروم": "lob.resource.LobObject.construct_from",
    "لوب_ريساورك_ليتير": "lob.resource.Letter",
    "لوب_ريساورك_ليتير_إنشاء": "lob.resource.Letter.create",
    "لوب_ريساورك_ليستابل_API_ريساورك": "lob.resource.ListableAPIResource",
    "لوب_ريساورك_ليستابل_API_ريساورك_قائمة": "lob.resource.ListableAPIResource.list",
    "لوب_ريساورك_ينتل_فيريفيكاتيون": "lob.resource.IntlVerification",
}

LOB_CONSTS = {
    "لوب_ابي_ريكويستور_فيرسيون": "lob.api_requestor.VERSION",
    "لوب_فيرسيون": "lob.VERSION",
    "لوب_فيرسيون_فيرسيون": "lob.version.VERSION",
}

IMPORT_MODULES = ['lob', 'lob.api_requestor', 'lob.error', 'lob.resource', 'lob.version']
IMPORT_CHECK = r"(?<![\w.])(?:lob)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LOB_HELP = [
    "# lob - مكتبة lob للغة APL",
]

_LOB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lob_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LOB_CONSTS:
        return LOB_CONSTS[word]
    if word in LOB_FUNCS:
        return LOB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LOB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LOB_TOKEN.sub(_lob_replace, text)
