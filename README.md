# مكتبة itsdangerous للغة APL

التوقيع الآمن للبيانات. كلمات عربية للغة APL تلف حزمة Python الحقيقية `itsdangerous`.

## التثبيت

```
عمار مكتبة تحميل itsdangerous
```

أو من داخل مشروعك:

```apl
استورد itsdangerous
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `itsdangerous`، فلازم تكون متسطبة:

```
pip install itsdangerous
```

## الكلمات اللي بتضيفها

**54 عنصراً عربياً** (الدوال: 54، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `توقيع_امن_تيميد_تيميد_سيرياليزير` | `itsdangerous.timed.TimedSerializer` | دالة |
| `توقيع_امن_تيميد_تيميد_سيرياليزير_تكرار_ونسيجنيرس` | `itsdangerous.timed.TimedSerializer.iter_unsigners` | دالة |
| `توقيع_امن_تيميد_تيميد_سيرياليزير_لودس` | `itsdangerous.timed.TimedSerializer.loads` | دالة |
| `توقيع_امن_تيميد_تيميد_سيرياليزير_لودس_ونساف` | `itsdangerous.timed.TimedSerializer.loads_unsafe` | دالة |
| `توقيع_امن_تيميد_تيميستامب_سيجنير` | `itsdangerous.timed.TimestampSigner` | دالة |
| `توقيع_امن_تيميد_تيميستامب_سيجنير_تيميستامب_إلى_تاريخ_ووقت` | `itsdangerous.timed.TimestampSigner.timestamp_to_datetime` | دالة |
| `توقيع_امن_تيميد_تيميستامب_سيجنير_جلب_تيميستامب` | `itsdangerous.timed.TimestampSigner.get_timestamp` | دالة |
| `توقيع_امن_تيميد_تيميستامب_سيجنير_سيجن` | `itsdangerous.timed.TimestampSigner.sign` | دالة |
| `توقيع_امن_تيميد_تيميستامب_سيجنير_فاليدات` | `itsdangerous.timed.TimestampSigner.validate` | دالة |
| `توقيع_امن_تيميد_تيميستامب_سيجنير_ونسيجن` | `itsdangerous.timed.TimestampSigner.unsign` | دالة |
| `توقيع_امن_سيجنير_HMAC_الجوريثم` | `itsdangerous.signer.HMACAlgorithm` | دالة |
| `توقيع_امن_سيجنير_HMAC_الجوريثم_افتراضي_ديجيست_ميثود` | `itsdangerous.signer.HMACAlgorithm.default_digest_method` | دالة |
| `توقيع_امن_سيجنير_HMAC_الجوريثم_جلب_سيجناتور` | `itsdangerous.signer.HMACAlgorithm.get_signature` | دالة |
| `توقيع_امن_سيجنير_سيجنير` | `itsdangerous.signer.Signer` | دالة |
| `توقيع_امن_سيجنير_سيجنير_افتراضي_ديجيست_ميثود` | `itsdangerous.signer.Signer.default_digest_method` | دالة |
| `توقيع_امن_سيجنير_سيجنير_جلب_سيجناتور` | `itsdangerous.signer.Signer.get_signature` | دالة |
| `توقيع_امن_سيجنير_سيجنير_ديريف_مفتاح` | `itsdangerous.signer.Signer.derive_key` | دالة |
| `توقيع_امن_سيجنير_سيجنير_سيجن` | `itsdangerous.signer.Signer.sign` | دالة |
| `توقيع_امن_سيجنير_سيجنير_فاليدات` | `itsdangerous.signer.Signer.validate` | دالة |
| `توقيع_امن_سيجنير_سيجنير_فيريفي_سيجناتور` | `itsdangerous.signer.Signer.verify_signature` | دالة |
| `توقيع_امن_سيجنير_سيجنير_ونسيجن` | `itsdangerous.signer.Signer.unsign` | دالة |
| `توقيع_امن_سيجنير_سيجنينج_الجوريثم` | `itsdangerous.signer.SigningAlgorithm` | دالة |
| `توقيع_امن_سيجنير_سيجنينج_الجوريثم_جلب_سيجناتور` | `itsdangerous.signer.SigningAlgorithm.get_signature` | دالة |
| `توقيع_امن_سيجنير_سيجنينج_الجوريثم_فيريفي_سيجناتور` | `itsdangerous.signer.SigningAlgorithm.verify_signature` | دالة |
| `توقيع_امن_سيجنير_لاشيء_الجوريثم` | `itsdangerous.signer.NoneAlgorithm` | دالة |
| `توقيع_امن_سيجنير_لاشيء_الجوريثم_جلب_سيجناتور` | `itsdangerous.signer.NoneAlgorithm.get_signature` | دالة |
| `توقيع_امن_سيرياليزير_سيرياليزير` | `itsdangerous.serializer.Serializer` | دالة |
| `توقيع_امن_سيرياليزير_سيرياليزير_تكرار_ونسيجنيرس` | `itsdangerous.serializer.Serializer.iter_unsigners` | دالة |
| `توقيع_امن_سيرياليزير_سيرياليزير_حمّل` | `itsdangerous.serializer.Serializer.load` | دالة |
| `توقيع_امن_سيرياليزير_سيرياليزير_حمّل_بيلود` | `itsdangerous.serializer.Serializer.load_payload` | دالة |
| `توقيع_امن_سيرياليزير_سيرياليزير_حمّل_ونساف` | `itsdangerous.serializer.Serializer.load_unsafe` | دالة |
| `توقيع_امن_سيرياليزير_سيرياليزير_دومبس` | `itsdangerous.serializer.Serializer.dumps` | دالة |
| `توقيع_امن_سيرياليزير_سيرياليزير_فرّغ` | `itsdangerous.serializer.Serializer.dump` | دالة |
| `توقيع_امن_سيرياليزير_سيرياليزير_فرّغ_بيلود` | `itsdangerous.serializer.Serializer.dump_payload` | دالة |
| `توقيع_امن_سيرياليزير_سيرياليزير_لودس` | `itsdangerous.serializer.Serializer.loads` | دالة |
| `توقيع_امن_سيرياليزير_سيرياليزير_لودس_ونساف` | `itsdangerous.serializer.Serializer.loads_unsafe` | دالة |
| `توقيع_امن_سيرياليزير_سيرياليزير_ماك_سيجنير` | `itsdangerous.serializer.Serializer.make_signer` | دالة |
| `توقيع_امن_سيرياليزير_هل_نص_سيرياليزير` | `itsdangerous.serializer.is_text_serializer` | دالة |
| `توقيع_امن_ورل_ساف_URL_ساف_تيميد_سيرياليزير` | `itsdangerous.url_safe.URLSafeTimedSerializer` | دالة |
| `توقيع_امن_ورل_ساف_URL_ساف_سيرياليزير` | `itsdangerous.url_safe.URLSafeSerializer` | دالة |
| `توقيع_امن_ورل_ساف_URL_ساف_سيرياليزير_ميكسين` | `itsdangerous.url_safe.URLSafeSerializerMixin` | دالة |
| `توقيع_امن_ورل_ساف_URL_ساف_سيرياليزير_ميكسين_حمّل_بيلود` | `itsdangerous.url_safe.URLSafeSerializerMixin.load_payload` | دالة |
| `توقيع_امن_ورل_ساف_URL_ساف_سيرياليزير_ميكسين_فرّغ_بيلود` | `itsdangerous.url_safe.URLSafeSerializerMixin.dump_payload` | دالة |
| `توقيع_امن_يكسك_باد_بيانات` | `itsdangerous.exc.BadData` | دالة |
| `توقيع_امن_يكسك_باد_بيلود` | `itsdangerous.exc.BadPayload` | دالة |
| `توقيع_امن_يكسك_باد_سيجناتور` | `itsdangerous.exc.BadSignature` | دالة |
| `توقيع_امن_يكسك_باد_هيدير` | `itsdangerous.exc.BadHeader` | دالة |
| `توقيع_امن_يكسك_باد_وقت_سيجناتور` | `itsdangerous.exc.BadTimeSignature` | دالة |
| `توقيع_امن_يكسك_سيجناتور_منتهي` | `itsdangerous.exc.SignatureExpired` | دالة |
| `توقيع_امن_ينكودينج_أساس_64_ديكود` | `itsdangerous.encoding.base64_decode` | دالة |
| `توقيع_امن_ينكودينج_أساس_64_ينكود` | `itsdangerous.encoding.base64_encode` | دالة |
| `توقيع_امن_ينكودينج_بايتات_إلى_صحيح` | `itsdangerous.encoding.bytes_to_int` | دالة |
| `توقيع_امن_ينكودينج_صحيح_إلى_بايتات` | `itsdangerous.encoding.int_to_bytes` | دالة |
| `توقيع_امن_ينكودينج_وانت_بايتات` | `itsdangerous.encoding.want_bytes` | دالة |
