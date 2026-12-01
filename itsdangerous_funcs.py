"""مولّد تلقائياً — مكتبة itsdangerous لـ APL.

التوقيع الآمن للبيانات.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية itsdangerous، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ITSDANGEROUS_FUNCS = {
    "توقيع_امن_تيميد_تيميد_سيرياليزير": "itsdangerous.timed.TimedSerializer",
    "توقيع_امن_تيميد_تيميد_سيرياليزير_تكرار_ونسيجنيرس": "itsdangerous.timed.TimedSerializer.iter_unsigners",
    "توقيع_امن_تيميد_تيميد_سيرياليزير_لودس": "itsdangerous.timed.TimedSerializer.loads",
    "توقيع_امن_تيميد_تيميد_سيرياليزير_لودس_ونساف": "itsdangerous.timed.TimedSerializer.loads_unsafe",
    "توقيع_امن_تيميد_تيميستامب_سيجنير": "itsdangerous.timed.TimestampSigner",
    "توقيع_امن_تيميد_تيميستامب_سيجنير_تيميستامب_إلى_تاريخ_ووقت": "itsdangerous.timed.TimestampSigner.timestamp_to_datetime",
    "توقيع_امن_تيميد_تيميستامب_سيجنير_جلب_تيميستامب": "itsdangerous.timed.TimestampSigner.get_timestamp",
    "توقيع_امن_تيميد_تيميستامب_سيجنير_سيجن": "itsdangerous.timed.TimestampSigner.sign",
    "توقيع_امن_تيميد_تيميستامب_سيجنير_فاليدات": "itsdangerous.timed.TimestampSigner.validate",
    "توقيع_امن_تيميد_تيميستامب_سيجنير_ونسيجن": "itsdangerous.timed.TimestampSigner.unsign",
    "توقيع_امن_سيجنير_HMAC_الجوريثم": "itsdangerous.signer.HMACAlgorithm",
    "توقيع_امن_سيجنير_HMAC_الجوريثم_افتراضي_ديجيست_ميثود": "itsdangerous.signer.HMACAlgorithm.default_digest_method",
    "توقيع_امن_سيجنير_HMAC_الجوريثم_جلب_سيجناتور": "itsdangerous.signer.HMACAlgorithm.get_signature",
    "توقيع_امن_سيجنير_سيجنير": "itsdangerous.signer.Signer",
    "توقيع_امن_سيجنير_سيجنير_افتراضي_ديجيست_ميثود": "itsdangerous.signer.Signer.default_digest_method",
    "توقيع_امن_سيجنير_سيجنير_جلب_سيجناتور": "itsdangerous.signer.Signer.get_signature",
    "توقيع_امن_سيجنير_سيجنير_ديريف_مفتاح": "itsdangerous.signer.Signer.derive_key",
    "توقيع_امن_سيجنير_سيجنير_سيجن": "itsdangerous.signer.Signer.sign",
    "توقيع_امن_سيجنير_سيجنير_فاليدات": "itsdangerous.signer.Signer.validate",
    "توقيع_امن_سيجنير_سيجنير_فيريفي_سيجناتور": "itsdangerous.signer.Signer.verify_signature",
    "توقيع_امن_سيجنير_سيجنير_ونسيجن": "itsdangerous.signer.Signer.unsign",
    "توقيع_امن_سيجنير_سيجنينج_الجوريثم": "itsdangerous.signer.SigningAlgorithm",
    "توقيع_امن_سيجنير_سيجنينج_الجوريثم_جلب_سيجناتور": "itsdangerous.signer.SigningAlgorithm.get_signature",
    "توقيع_امن_سيجنير_سيجنينج_الجوريثم_فيريفي_سيجناتور": "itsdangerous.signer.SigningAlgorithm.verify_signature",
    "توقيع_امن_سيجنير_لاشيء_الجوريثم": "itsdangerous.signer.NoneAlgorithm",
    "توقيع_امن_سيجنير_لاشيء_الجوريثم_جلب_سيجناتور": "itsdangerous.signer.NoneAlgorithm.get_signature",
    "توقيع_امن_سيرياليزير_سيرياليزير": "itsdangerous.serializer.Serializer",
    "توقيع_امن_سيرياليزير_سيرياليزير_تكرار_ونسيجنيرس": "itsdangerous.serializer.Serializer.iter_unsigners",
    "توقيع_امن_سيرياليزير_سيرياليزير_حمّل": "itsdangerous.serializer.Serializer.load",
    "توقيع_امن_سيرياليزير_سيرياليزير_حمّل_بيلود": "itsdangerous.serializer.Serializer.load_payload",
    "توقيع_امن_سيرياليزير_سيرياليزير_حمّل_ونساف": "itsdangerous.serializer.Serializer.load_unsafe",
    "توقيع_امن_سيرياليزير_سيرياليزير_دومبس": "itsdangerous.serializer.Serializer.dumps",
    "توقيع_امن_سيرياليزير_سيرياليزير_فرّغ": "itsdangerous.serializer.Serializer.dump",
    "توقيع_امن_سيرياليزير_سيرياليزير_فرّغ_بيلود": "itsdangerous.serializer.Serializer.dump_payload",
    "توقيع_امن_سيرياليزير_سيرياليزير_لودس": "itsdangerous.serializer.Serializer.loads",
    "توقيع_امن_سيرياليزير_سيرياليزير_لودس_ونساف": "itsdangerous.serializer.Serializer.loads_unsafe",
    "توقيع_امن_سيرياليزير_سيرياليزير_ماك_سيجنير": "itsdangerous.serializer.Serializer.make_signer",
    "توقيع_امن_سيرياليزير_هل_نص_سيرياليزير": "itsdangerous.serializer.is_text_serializer",
    "توقيع_امن_ورل_ساف_URL_ساف_تيميد_سيرياليزير": "itsdangerous.url_safe.URLSafeTimedSerializer",
    "توقيع_امن_ورل_ساف_URL_ساف_سيرياليزير": "itsdangerous.url_safe.URLSafeSerializer",
    "توقيع_امن_ورل_ساف_URL_ساف_سيرياليزير_ميكسين": "itsdangerous.url_safe.URLSafeSerializerMixin",
    "توقيع_امن_ورل_ساف_URL_ساف_سيرياليزير_ميكسين_حمّل_بيلود": "itsdangerous.url_safe.URLSafeSerializerMixin.load_payload",
    "توقيع_امن_ورل_ساف_URL_ساف_سيرياليزير_ميكسين_فرّغ_بيلود": "itsdangerous.url_safe.URLSafeSerializerMixin.dump_payload",
    "توقيع_امن_يكسك_باد_بيانات": "itsdangerous.exc.BadData",
    "توقيع_امن_يكسك_باد_بيلود": "itsdangerous.exc.BadPayload",
    "توقيع_امن_يكسك_باد_سيجناتور": "itsdangerous.exc.BadSignature",
    "توقيع_امن_يكسك_باد_هيدير": "itsdangerous.exc.BadHeader",
    "توقيع_امن_يكسك_باد_وقت_سيجناتور": "itsdangerous.exc.BadTimeSignature",
    "توقيع_امن_يكسك_سيجناتور_منتهي": "itsdangerous.exc.SignatureExpired",
    "توقيع_امن_ينكودينج_أساس_64_ديكود": "itsdangerous.encoding.base64_decode",
    "توقيع_امن_ينكودينج_أساس_64_ينكود": "itsdangerous.encoding.base64_encode",
    "توقيع_امن_ينكودينج_بايتات_إلى_صحيح": "itsdangerous.encoding.bytes_to_int",
    "توقيع_امن_ينكودينج_صحيح_إلى_بايتات": "itsdangerous.encoding.int_to_bytes",
    "توقيع_امن_ينكودينج_وانت_بايتات": "itsdangerous.encoding.want_bytes",
}

ITSDANGEROUS_CONSTS = {
}

IMPORT_MODULES = ['itsdangerous', 'itsdangerous.encoding', 'itsdangerous.exc', 'itsdangerous.serializer', 'itsdangerous.signer', 'itsdangerous.timed', 'itsdangerous.url_safe']
IMPORT_CHECK = r"(?<![\w.])(?:itsdangerous)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ITSDANGEROUS_HELP = [
    "# itsdangerous - التوقيع الآمن للبيانات",
]

_ITSDANGEROUS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _itsdangerous_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ITSDANGEROUS_CONSTS:
        return ITSDANGEROUS_CONSTS[word]
    if word in ITSDANGEROUS_FUNCS:
        return ITSDANGEROUS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ITSDANGEROUS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ITSDANGEROUS_TOKEN.sub(_itsdangerous_replace, text)
