"""مولّد تلقائياً — مكتبة paypalhttp لـ APL.

مكتبة paypalhttp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية paypalhttp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PAYPALHTTP_FUNCS = {
    "بيبالهتب_تيستوتيلس_تيسثارنيس_تيست_هارنيس": "paypalhttp.testutils.testharness.TestHarness",
    "بيبالهتب_تيستوتيلس_تيسثارنيس_تيست_هارنيس_ستوب_ريكويست_ويث_ريسبونس": "paypalhttp.testutils.testharness.TestHarness.stub_request_with_response",
    "بيبالهتب_تيستوتيلس_تيسثارنيس_تيست_هارنيس_ستوب_ريكويست_ويث_يمبتي_ريبونس": "paypalhttp.testutils.testharness.TestHarness.stub_request_with_empty_reponse",
    "بيبالهتب_تيستوتيلس_تيسثارنيس_تيست_هارنيس_ينفيرونمينت": "paypalhttp.testutils.testharness.TestHarness.environment",
    "بيبالهتب_سيرياليزيرس_جسون_سيرياليزير_جسون": "paypalhttp.serializers.json_serializer.Json",
    "بيبالهتب_سيرياليزيرس_جسون_سيرياليزير_جسون_ديكود": "paypalhttp.serializers.json_serializer.Json.decode",
    "بيبالهتب_سيرياليزيرس_جسون_سيرياليزير_جسون_كونتينت_نوع": "paypalhttp.serializers.json_serializer.Json.content_type",
    "بيبالهتب_سيرياليزيرس_جسون_سيرياليزير_جسون_ينكود": "paypalhttp.serializers.json_serializer.Json.encode",
    "بيبالهتب_سيرياليزيرس_فورم_جزء_فورم_جزء": "paypalhttp.serializers.form_part.FormPart",
    "بيبالهتب_سيرياليزيرس_فورم_ينكوديد_سيرياليزير_فورم_ينكوديد": "paypalhttp.serializers.form_encoded_serializer.FormEncoded",
    "بيبالهتب_سيرياليزيرس_فورم_ينكوديد_سيرياليزير_فورم_ينكوديد_ديكود": "paypalhttp.serializers.form_encoded_serializer.FormEncoded.decode",
    "بيبالهتب_سيرياليزيرس_فورم_ينكوديد_سيرياليزير_فورم_ينكوديد_كونتينت_نوع": "paypalhttp.serializers.form_encoded_serializer.FormEncoded.content_type",
    "بيبالهتب_سيرياليزيرس_فورم_ينكوديد_سيرياليزير_فورم_ينكوديد_ينكود": "paypalhttp.serializers.form_encoded_serializer.FormEncoded.encode",
    "بيبالهتب_سيرياليزيرس_مولتيبارت_سيرياليزير_فورم_جزء_ريكويست": "paypalhttp.serializers.multipart_serializer.FormPartRequest",
    "بيبالهتب_سيرياليزيرس_مولتيبارت_سيرياليزير_مولتيبارت": "paypalhttp.serializers.multipart_serializer.Multipart",
    "بيبالهتب_سيرياليزيرس_مولتيبارت_سيرياليزير_مولتيبارت_أضف_فورم_جزء": "paypalhttp.serializers.multipart_serializer.Multipart.add_form_part",
    "بيبالهتب_سيرياليزيرس_مولتيبارت_سيرياليزير_مولتيبارت_أضف_فورم_فيلد": "paypalhttp.serializers.multipart_serializer.Multipart.add_form_field",
    "بيبالهتب_سيرياليزيرس_مولتيبارت_سيرياليزير_مولتيبارت_أضف_ملف_جزء": "paypalhttp.serializers.multipart_serializer.Multipart.add_file_part",
    "بيبالهتب_سيرياليزيرس_مولتيبارت_سيرياليزير_مولتيبارت_ديكود": "paypalhttp.serializers.multipart_serializer.Multipart.decode",
    "بيبالهتب_سيرياليزيرس_مولتيبارت_سيرياليزير_مولتيبارت_فورمات_هيديرس": "paypalhttp.serializers.multipart_serializer.Multipart.format_headers",
    "بيبالهتب_سيرياليزيرس_مولتيبارت_سيرياليزير_مولتيبارت_كونتينت_نوع": "paypalhttp.serializers.multipart_serializer.Multipart.content_type",
    "بيبالهتب_سيرياليزيرس_مولتيبارت_سيرياليزير_مولتيبارت_ميم_نوع_فور_فيلينام": "paypalhttp.serializers.multipart_serializer.Multipart.mime_type_for_filename",
    "بيبالهتب_سيرياليزيرس_مولتيبارت_سيرياليزير_مولتيبارت_ينكود": "paypalhttp.serializers.multipart_serializer.Multipart.encode",
    "بيبالهتب_سيرياليزيرس_نص_سيرياليزير_نص": "paypalhttp.serializers.text_serializer.Text",
    "بيبالهتب_سيرياليزيرس_نص_سيرياليزير_نص_ديكود": "paypalhttp.serializers.text_serializer.Text.decode",
    "بيبالهتب_سيرياليزيرس_نص_سيرياليزير_نص_كونتينت_نوع": "paypalhttp.serializers.text_serializer.Text.content_type",
    "بيبالهتب_سيرياليزيرس_نص_سيرياليزير_نص_ينكود": "paypalhttp.serializers.text_serializer.Text.encode",
    "بيبالهتب_ملف_ملف": "paypalhttp.file.File",
    "بيبالهتب_ملف_ملف_أغلق": "paypalhttp.file.File.close",
    "بيبالهتب_ملف_ملف_افتح": "paypalhttp.file.File.open",
    "بيبالهتب_ملف_ملف_اقرأ": "paypalhttp.file.File.read",
    "بيبالهتب_ملف_ملف_فرومهاندل": "paypalhttp.file.File.fromhandle",
    "بيبالهتب_هتب_خطأ_هتب_خطأ": "paypalhttp.http_error.HttpError",
    "بيبالهتب_هتب_ريسبونس_سيتاتر_ميكسيد": "paypalhttp.http_response.setattr_mixed",
    "بيبالهتب_هتب_ريسبونس_كونستروكت_وبجيكت": "paypalhttp.http_response.construct_object",
    "بيبالهتب_هتب_ريسبونس_نتيجة": "paypalhttp.http_response.Result",
    "بيبالهتب_هتب_ريسبونس_نتيجة_قاموس": "paypalhttp.http_response.Result.dict",
    "بيبالهتب_هتب_ريسبونس_هتب_ريسبونس": "paypalhttp.http_response.HttpResponse",
    "بيبالهتب_هتب_كلينت_هتب_كلينت": "paypalhttp.http_client.HttpClient",
    "بيبالهتب_هتب_كلينت_هتب_كلينت_أضف_ينجيكتور": "paypalhttp.http_client.HttpClient.add_injector",
    "بيبالهتب_هتب_كلينت_هتب_كلينت_بارس_ريسبونس": "paypalhttp.http_client.HttpClient.parse_response",
    "بيبالهتب_هتب_كلينت_هتب_كلينت_جلب_مهلة": "paypalhttp.http_client.HttpClient.get_timeout",
    "بيبالهتب_هتب_كلينت_هتب_كلينت_جلب_وسير_اجينت": "paypalhttp.http_client.HttpClient.get_user_agent",
    "بيبالهتب_هتب_كلينت_هتب_كلينت_طبّق_هيديرس": "paypalhttp.http_client.HttpClient.map_headers",
    "بيبالهتب_هتب_كلينت_هتب_كلينت_فورمات_هيديرس": "paypalhttp.http_client.HttpClient.format_headers",
    "بيبالهتب_هتب_كلينت_هتب_كلينت_يكسيكوت": "paypalhttp.http_client.HttpClient.execute",
    "بيبالهتب_ينفيرونمينت_ينفيرونمينت": "paypalhttp.environment.Environment",
    "بيبالهتب_ينكودير_ينكودير": "paypalhttp.encoder.Encoder",
    "بيبالهتب_ينكودير_ينكودير_ديسيرياليز_ريسبونس": "paypalhttp.encoder.Encoder.deserialize_response",
    "بيبالهتب_ينكودير_ينكودير_سوبورتيد_ينكودينجس": "paypalhttp.encoder.Encoder.supported_encodings",
    "بيبالهتب_ينكودير_ينكودير_سيرياليز_ريكويست": "paypalhttp.encoder.Encoder.serialize_request",
}

PAYPALHTTP_CONSTS = {
    "بيبالهتب_سيرياليزيرس_مولتيبارت_سيرياليزير_CRLF": "paypalhttp.serializers.multipart_serializer.CRLF",
}

IMPORT_MODULES = ['paypalhttp', 'paypalhttp.encoder', 'paypalhttp.environment', 'paypalhttp.file', 'paypalhttp.http_client', 'paypalhttp.http_error', 'paypalhttp.http_response', 'paypalhttp.serializers.form_encoded_serializer', 'paypalhttp.serializers.form_part', 'paypalhttp.serializers.json_serializer', 'paypalhttp.serializers.multipart_serializer', 'paypalhttp.serializers.text_serializer', 'paypalhttp.testutils.testharness']
IMPORT_CHECK = r"(?<![\w.])(?:paypalhttp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PAYPALHTTP_HELP = [
    "# paypalhttp - مكتبة paypalhttp للغة APL",
]

_PAYPALHTTP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _paypalhttp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PAYPALHTTP_CONSTS:
        return PAYPALHTTP_CONSTS[word]
    if word in PAYPALHTTP_FUNCS:
        return PAYPALHTTP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PAYPALHTTP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PAYPALHTTP_TOKEN.sub(_paypalhttp_replace, text)
