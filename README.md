Last updated: 2026-12-05

# مكتبة lob للغة APL

مكتبة lob للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `lob`.

## التثبيت

```
عمار مكتبة تحميل lob
```

أو من داخل مشروعك:

```apl
استورد lob
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `lob`، فلازم تكون متسطبة:

```
pip install lob
```

## الكلمات اللي بتضيفها

**36 عنصراً عربياً** (الدوال: 33، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لوب_ابي_ريكويستور_API_ريكويستور` | `lob.api_requestor.APIRequestor` | دالة |
| `لوب_ابي_ريكويستور_API_ريكويستور_بارس_ريسبونس` | `lob.api_requestor.APIRequestor.parse_response` | دالة |
| `لوب_ابي_ريكويستور_API_ريكويستور_ريكويست` | `lob.api_requestor.APIRequestor.request` | دالة |
| `لوب_خطأ_API_خطأ` | `lob.error.APIError` | دالة |
| `لوب_خطأ_API_كونيكتيون_خطأ` | `lob.error.APIConnectionError` | دالة |
| `لوب_خطأ_اوثينتيكاتيون_خطأ` | `lob.error.AuthenticationError` | دالة |
| `لوب_خطأ_لوب_خطأ` | `lob.error.LobError` | دالة |
| `لوب_خطأ_ينفاليد_ريكويست_خطأ` | `lob.error.InvalidRequestError` | دالة |
| `لوب_ريساورك_API_ريساورك` | `lob.resource.APIResource` | دالة |
| `لوب_ريساورك_API_ريساورك_ريتريف` | `lob.resource.APIResource.retrieve` | دالة |
| `لوب_ريساورك_US_اضمم_لوكوب` | `lob.resource.USZipLookup` | دالة |
| `لوب_ريساورك_US_اوتوكومبليتيون` | `lob.resource.USAutocompletion` | دالة |
| `لوب_ريساورك_US_فيريفيكاتيون` | `lob.resource.USVerification` | دالة |
| `لوب_ريساورك_ادريس` | `lob.resource.Address` | دالة |
| `لوب_ريساورك_بانك_اكاونت` | `lob.resource.BankAccount` | دالة |
| `لوب_ريساورك_بوستكارد` | `lob.resource.Postcard` | دالة |
| `لوب_ريساورك_بوستكارد_إنشاء` | `lob.resource.Postcard.create` | دالة |
| `لوب_ريساورك_تشيك` | `lob.resource.Check` | دالة |
| `لوب_ريساورك_تشيك_إنشاء` | `lob.resource.Check.create` | دالة |
| `لوب_ريساورك_ديليتيبل_API_ريساورك` | `lob.resource.DeleteableAPIResource` | دالة |
| `لوب_ريساورك_ديليتيبل_API_ريساورك_احذف` | `lob.resource.DeleteableAPIResource.delete` | دالة |
| `لوب_ريساورك_فيريفيابل_API_ريساورك` | `lob.resource.VerifiableAPIResource` | دالة |
| `لوب_ريساورك_فيريفيابل_API_ريساورك_فيريفي` | `lob.resource.VerifiableAPIResource.verify` | دالة |
| `لوب_ريساورك_كريتيبل_API_ريساورك` | `lob.resource.CreateableAPIResource` | دالة |
| `لوب_ريساورك_كريتيبل_API_ريساورك_إنشاء` | `lob.resource.CreateableAPIResource.create` | دالة |
| `لوب_ريساورك_لوب_فورمات` | `lob.resource.lob_format` | دالة |
| `لوب_ريساورك_لوب_وبجيكت` | `lob.resource.LobObject` | دالة |
| `لوب_ريساورك_لوب_وبجيكت_كونستروكت_فروم` | `lob.resource.LobObject.construct_from` | دالة |
| `لوب_ريساورك_ليتير` | `lob.resource.Letter` | دالة |
| `لوب_ريساورك_ليتير_إنشاء` | `lob.resource.Letter.create` | دالة |
| `لوب_ريساورك_ليستابل_API_ريساورك` | `lob.resource.ListableAPIResource` | دالة |
| `لوب_ريساورك_ليستابل_API_ريساورك_قائمة` | `lob.resource.ListableAPIResource.list` | دالة |
| `لوب_ريساورك_ينتل_فيريفيكاتيون` | `lob.resource.IntlVerification` | دالة |
| `لوب_ابي_ريكويستور_فيرسيون` | `lob.api_requestor.VERSION` | ثابت |
| `لوب_فيرسيون` | `lob.VERSION` | ثابت |
| `لوب_فيرسيون_فيرسيون` | `lob.version.VERSION` | ثابت |
