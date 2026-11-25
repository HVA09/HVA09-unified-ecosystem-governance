# سجل المراجعات الأمنية والهندسية — AI Chat App

- **المنتج:** `HVA09/ai-chat-app` فقط. لا يشمل Lumen أو ERP أو AI Core.
- **الغرض:** حفظ نتائج المراجعات المتتابعة في سجل واحد قابل للاستئناف، ومنع إعادة اكتشاف/عرض المشكلة نفسها بأسماء مختلفة.
- **آخر SHA موثق للمراجعة:** `a40c50fce7dd1e531a8cbed5501206418dc66908` (الجولات 252–256 بحسب سجل العمل). يجب التحقق من HEAD الحالي في مستودع المنتج قبل أي مراجعة جديدة.
- **تاريخ إعداد السجل:** 25 نوفمبر 2026.
- **طبيعة الدليل:** مراجعات مصدرية قراءة فقط؛ لا تعني تشغيل اختبارات أو فحص بيئة الإنتاج ما لم يُذكر ذلك صراحة.

## قواعد استعمال السجل

1. لكل مشكلة معرف ثابت؛ إذا ظهرت في جولة أو مجال آخر تُربط بالمعرف نفسه ولا تُسجل كاكتشاف جديد.
2. لا يُعاد فحص ملف/دالة سبق فحصها إلا عند وجود تغيير جديد أو سؤال محدد لم يُحسم.
3. تبدأ كل جولة بالتحقق من SHA الحالي لـ`main`، وتوثق الملفات/المقاطع التي تمت مراجعتها.
4. نتائج المصدر، ونتائج CI، ونتائج التشغيل الحي أدلة مختلفة ولا يجوز استبدال أحدها بالآخر.
5. لا تعديل على `ai-backend/app/routers/files.py` أو `ai-backend/tests/test_files.py`؛ هذان المساران محميان بطلب المستخدم.
6. لا تشغيل لمسار الرفع المتزامن أو أي upload worker/dispatcher/consumer/scheduler/background hook. لا تفعيل reconciler أو cleanup أو expiry reclaim.
7. لا عمليات على قواعد البيانات أو التخزين المستضاف أو الإنتاج، ولا Deployments، ولا دمج PR أو تجاوز حماية الفروع.
8. لا تفعيل index worker قبل تأمين extraction worker. إذا تعذر إثبات توقف parser child فالسلوك المطلوب fail closed دون persistence أو reclaim أو cleanup.
9. لا يُفترض أن `daemon=True` يضمن إنهاء parent/child processes.
10. عند عدم وجود دليل جديد، تسجل الجولة «لا فجوات جديدة مثبتة» بدلاً من إعادة تدوير نتائج قديمة.

## سجل الجولات

| الجولة | المجال | SHA المرجعي | نطاق التغطية / الملاحظة |
|---:|---|---|---|
| 233 | IDOR/BOLA | غير مثبت في الملخص | صلاحيات الملفات والمشاريع وربط المحادثات؛ راجع الثغرات CHAT-AUTHZ-001 إلى 003 |
| 234 | File Authorization/RAG | غير مثبت في الملخص | تحقق ملكية الملفات وRAG وإعادة التحقق بعد انتظار مزود embedding/vision |
| 235 | Chat Authorization/Prompt Injection | غير مثبت في الملخص | سياق الملفات، مصادر المشاركة، حقن التعليمات، وإعادة التحقق قبل حفظ نتائج vision |
| 236 | AI Provider Security | غير مثبت في الملخص | مفاتيح Gemini في URL، SSRF عبر base URL، حدود المخرجات والاستجابات |
| 237 | Cost Control | غير مثبت في الملخص | حدود الميزانية والحجوزات والتسعير وتسجيل الاستخدام |
| 238 | File Processing | غير مثبت في الملخص | حدود PDF/DOCX/XLSX/CSV والصور والتخزين وRAG |
| 239 | Infrastructure/Deployment | غير مثبت في الملخص | تشغيل Celery/Beat، health/readiness، Redis، migrations والنسخ الاحتياطي |
| 240 | Security Boundaries/Egress | غير مثبت في الملخص | SSRF/MCP/OAuth/مفاتيح التشفير/S3 والاستثناءات |
| 241 | Application Security/API Abuse | غير مثبت في الملخص | Billing/export/rate limits/import/CORS |
| 242 | Data Integrity | غير مثبت في الملخص | Checkout/webhook concurrency وقيود uniqueness |
| 243 | Authentication Lifecycle | غير مثبت في الملخص | دورة الحساب والجلسات وTOTP وOAuth؛ كثير من نتائجها أعيد ظهورها في 256 وليست اكتشافات جديدة |
| 244 | Authorization | غير مثبت في الملخص | RBAC ونطاقات workspace/project؛ الملفات المحمية لا تُعدل |
| 245 | API Keys/Webhooks/Scheduled Tasks | غير مثبت في الملخص | webhooks وDNS rebinding ومهام مؤجلة ومفاتيح API |
| 246 | Privacy | غير مثبت في الملخص | مشاركة المحادثات وWebSocket وتصدير الحساب والإشعارات وسجلات التدقيق |
| 247 | Secrets & Logging | `a40c50fce7dd1e531a8cbed5501206418dc66908` | JWT/TOTP/OAuth/Webhook key lifecycle وتسربات السجلات |
| 248 | Network Security | `a40c50fce7dd1e531a8cbed5501206418dc66908` | Nginx/Compose/Redis/DB/CORS/CSP/proxy trust |
| 249 | Runtime Isolation | `a40c50fce7dd1e531a8cbed5501206418dc66908` | Python execution وPreview Builder وToolRegistry |
| 250 | Storage | `a40c50fce7dd1e531a8cbed5501206418dc66908` | S3 fallback/unbounded reads/key validation/upload leases |
| 251 | Database Security | `a40c50fce7dd1e531a8cbed5501206418dc66908` | RLS/pool/TLS/foreign-key scope constraints |
| 252 | Frontend Security | `a40c50fce7dd1e531a8cbed5501206418dc66908` | source URLs/CSP/share token URL/CORS؛ WebSocket finding linked to AUTH-WS-001 |
| 253 | Supply Chain Security | `a40c50fce7dd1e531a8cbed5501206418dc66908` | lockfiles/dependency pinning/auditing/container provenance |
| 254 | CI/CD Security & Release Governance | `a40c50fce7dd1e531a8cbed5501206418dc66908` | workflow_dispatch trust boundaries, secrets, staging migrations, release immutability |
| 255 | API Gateway/HTTP Protocol Security | `a40c50fce7dd1e531a8cbed5501206418dc66908` | proxy trust, host allowlist, timeouts, fail-open rate limits, CSP |
| 256 | Authentication & Session Security | `a40c50fce7dd1e531a8cbed5501206418dc66908` | إعادة توثيق نتائج 243/246؛ لا تعتبرها اكتشافات مستقلة |

## سجل الثغرات والمخاطر الموحد

الأولوية P1/P2 تعكس تقدير المراجعة المصدرية، وليست CVSS رسمياً. الحالة «مفتوحة/تحتاج تحقق» لا تعني استغلالاً مثبتاً.

### الهوية والمصادقة والجلسات

| ID | الأولوية | المشكلة | الحالة / النطاق |
|---|---|---|---|
| CHAT-AUTH-001 | P1 | التسجيل العام قد يمنح `admin` عند مطابقة `INITIAL_ADMIN_EMAIL` دون اشتراط تحقق البريد في مسار التسجيل | مفتوحة؛ ظهرت في 243 و256، تكرار لنفس finding |
| CHAT-AUTH-002 | P1 | تعطيل الحساب ثم إعادة تفعيله دون زيادة `token_version` قد يعيد صلاحية Access Token قديم | مفتوحة؛ 243/256 |
| CHAT-AUTH-003 | P1 | إبطال جلسة واحدة لا يبطل Access JWT فوراً لعدم ربطه بـsession ID/JTI؛ قد يبقى صالحاً حتى انتهاء عمره (افتراضياً 30 دقيقة) | مفتوحة؛ 243/256 |
| CHAT-AUTH-004 | P2 | تغيير كلمة المرور لا يزيد `token_version` ولا يلغي الجلسات، بخلاف reset password | مفتوحة؛ 243/256 |
| CHAT-AUTH-005 | P2 | TOTP يسمح بإعادة استخدام الرمز ضمن نافذة `valid_window=1` لعدم حفظ آخر counter مقبول | مفتوحة؛ 243/256 |
| CHAT-AUTH-006 | P2 | فشل TOTP لا يرفع `failed_login_attempts` أو `locked_until` | مفتوحة؛ 243/256 |
| CHAT-AUTH-WS-001 | P1 | WebSocket لا يتحقق من `token_version`/إبطال الجلسة ولا يعيد التحقق أثناء الاتصال بعد المصادقة الأولية | مفتوحة؛ 246 و256، نفس finding |
| CHAT-AUTH-007 | P2 | JWT decode لا يفرض issuer/audience/required claims في المراجعة | تحتاج قرار threat model وتحقق إضافي |
| CHAT-AUTH-008 | P2 | دورة إعادة إعداد TOTP تحتاج تحققاً من إبطال الأسرار/الجلسات السابقة؛ لا يوجد recovery codes بحسب النطاق المفحوص | تحتاج مراجعة محددة لا إعادة تدقيق شامل |
| CHAT-AUTH-009 | P1 | لا يوجد safeguard مثبت لمنع خفض/تعطيل/حذف آخر مدير نشط | نتيجة 243؛ يلزم تحقق من التغييرات اللاحقة قبل اعتبارها حالية |
| CHAT-AUTH-010 | P2 | حذف ربط OAuth محلياً لا يثبت إبطال grant لدى المزود | نتيجة 243/240؛ تتطلب سياسة revoke واضحة |

### التفويض والخصوصية

| ID | الأولوية | المشكلة | الحالة / النطاق |
|---|---|---|---|
| CHAT-AUTHZ-001 | P1 | `files.py` يعتمد عضوية workspace دون فحص project ACL في مسارات ملفات متعددة | مفتوحة؛ الملف محمي ولا يُعدل |
| CHAT-AUTHZ-002 | P1 | إنشاء/استيراد المشاريع يتحقق من عضوية workspace دون `projects.manage` | مفتوحة؛ `projects.py` |
| CHAT-AUTHZ-003 | P1 | بعض workspace routes تعتمد `membership.role` مباشرة بدلاً من helper صلاحيات موحد | مفتوحة؛ راجع 244 |
| CHAT-PRIV-001 | P1 | مشاركة محادثة قد تبقى قابلة للقراءة بعد نقل المحادثة إلى trash بسبب غياب شرط `deleted_at` في `_get_valid_share()` | مفتوحة بحسب 246؛ يلزم تحقق من تغييرات أحدث |
| CHAT-PRIV-002 | P2 | public share serializer يكشف مصادر خاماً تتضمن file_id/filename/snippets | مفتوحة بحسب 246 |
| CHAT-PRIV-003 | P1 | account export يحمّل كامل التصدير في الذاكرة دون حدود كافية | مفتوحة بحسب 241/246 |
| CHAT-PRIV-004 | P2 | AuditLog descriptions قد تحتفظ ببيانات شخصية بعد حذف الحساب | مفتوحة؛ سياسة retention/erasure مطلوبة |
| CHAT-PRIV-005 | P2 | notifications GET غير محدود بما يكفي | مفتوحة بحسب 246 |

### AI، الشبكة، الأدوات، والتكلفة

| ID | الأولوية | المشكلة | الحالة / النطاق |
|---|---|---|---|
| CHAT-AI-001 | P1 | Gemini API key يظهر في query URL لطلبات chat/streaming | مفتوحة بحسب 236؛ embeddings يستخدم header |
| CHAT-AI-002 | P1 | custom AI base URL قد يتيح SSRF إذا أمكن التحكم في الإعداد | مشروطة بصلاحية تغيير الإعداد؛ 236/240 |
| CHAT-AI-003 | P1 | حدود MAX_AI_OUTPUT_TOKENS تبدو غير مطبقة في مسارات تمت مراجعتها | تحتاج إثبات لكل provider/route |
| CHAT-AI-004 | P1 | استجابات مزود AI تُحوّل إلى JSON دون سقف byte واضح في بعض المسارات | مفتوحة بحسب 236 |
| CHAT-NET-001 | P1 | Webhook DNS rebinding؛ PR #751 Draft قد يعالجها لكنه غير معتمد | مفتوحة؛ يلزم تحقق DNS pinning + HTTPX/httpcore + SNI/TLS + IPv4/IPv6/ports وكل مسارات الإرسال |
| CHAT-NET-002 | P1 | MCP egress لا يثبت حظر private IP/metadata/DNS rebinding في جميع الحالات؛ MCP معطل افتراضياً ومقيد إدارياً | مخاطر كامنة، لا توسع الوصول |
| CHAT-NET-003 | P2 | TRUSTED_PROXY_NETWORKS يثق بنطاقات RFC1918 واسعة | مفتوحة؛ يتطلب تضييقاً وفق topology الفعلية |
| CHAT-NET-004 | P2 | CORS يسمح بطرق/Headers wildcard رغم تحديد origins | مفتوحة؛ تقليل الامتياز مطلوب |
| CHAT-NET-005 | P1 | CSP غير ظاهرة في إعدادات main/nginx المفحوصة | مفتوحة بحسب 247/248/252 |
| CHAT-NET-006 | P2 | لا توجد Host allowlist صريحة، وNginx `server_name _` | تحتاج تحقق نشر/edge |
| CHAT-NET-007 | P2 | General rate limiter يفشل مفتوحاً عند Redis outage | مفتوحة بحسب 241/255؛ auth/AI production fail-closed في النطاق المفحوص |
| CHAT-COST-001 | P1 | budget عام قد يمنع مستخدمين غير متسببين من استخدام الخدمة | مفتوحة بحسب 237 |
| CHAT-COST-002 | P1 | لا توجد atomic financial reservation قبل طلب المزود | مفتوحة بحسب 237 |
| CHAT-COST-003 | P1 | تسعير النماذج غير المعروفة/الجزئي قد يفشل مفتوحاً ويقلل التكلفة المحسوبة | مفتوحة بحسب 237 |
| CHAT-COST-004 | P1 | UsageLog لا يغطي كل endpoints ومسارات الاستخدام | مفتوحة بحسب 237 |

### الملفات والتخزين والعزل

| ID | الأولوية | المشكلة | الحالة / النطاق |
|---|---|---|---|
| CHAT-FILE-001 | P1 | PDF reader يهيئ page tree قبل bounded page loop | مفتوحة؛ 238 |
| CHAT-FILE-002 | P1 | DOCX materialization الكامل يحدث قبل truncation | مفتوحة؛ 238 وPR #767 |
| CHAT-FILE-003 | P1 | image RAG يستخدم `read_bytes`/Base64 دون cap كافٍ للحجم/pixels/decompression/frames | مفتوحة؛ 238 |
| CHAT-FILE-004 | P1 | storage `get_bytes`/`materialize_file` دون سقف bytes كافٍ | مفتوحة؛ 238/250 |
| CHAT-FILE-005 | P1 | fallback إلى local storage عند أي S3 error قد يعيد bytes قديمة | مفتوحة؛ 250 |
| CHAT-FILE-006 | P2 | XLSX/CSV تفتقر إلى حدود شاملة للصفوف/الأعمدة/الخلايا/الحقل/الوقت | مفتوحة؛ 238 |
| CHAT-FILE-007 | P1 | `rag.chunk_text` لا يفرض سقفاً كلياً كافياً على النص | مفتوحة؛ 238 |
| CHAT-FILE-008 | P2 | quota upload معرضة لسباق التزامن | مفتوحة؛ 238 |
| CHAT-FILE-009 | P2 | مفاتيح التخزين validation غير متسقة بين put/get/open/delete | مفتوحة؛ 250 |
| CHAT-FILE-010 | P2 | `get_bytes` لا يغلق response body صراحة في بعض مسارات S3، والتنظيف الجزئي للملفات المؤقتة يحتاج ضماناً | مفتوحة؛ 250 |
| CHAT-EXEC-001 | P1 | code execution يعمل بنفس UID ولا يوجد OS sandbox مثبت | مفتوحة؛ 249 |
| CHAT-EXEC-002 | P1 | Preview Builder يشغّل `npm install` خارج Bubblewrap sandbox ودون resource caps كافية | مفتوحة؛ 249 |
| CHAT-EXEC-003 | P2 | NPROC limit في code execution محاولة قد تفشل ويتم تجاهل الفشل | مفتوحة؛ 249 |
| CHAT-EXEC-004 | P2 | بعض output يتم تجميعه في الذاكرة قبل truncation | مفتوحة؛ 249 |

### البيانات والبنية التحتية وسلسلة التوريد وCI/CD

| ID | الأولوية | المشكلة | الحالة / النطاق |
|---|---|---|---|
| CHAT-DB-001 | P2 | غياب composite/cross-scope FK constraints لبعض علاقات workspace/project/conversation | مفتوحة؛ 251 |
| CHAT-DB-002 | P2 | إعداد TLS لقاعدة البيانات يعتمد على البيئة؛ يلزم إثبات Stage/Prod | يحتاج تحقق تشغيلي غير منفذ |
| CHAT-INFRA-001 | P1 | `render.yaml` يفعّل embedded Celery، وstart script يبدأ worker/Beat/watchdog | ممنوع التفعيل وفق قيود المستخدم؛ لا تشغيل/تغيير |
| CHAT-INFRA-002 | P1 | health endpoint يفحص DB فقط بينما readiness يفحص DB+Redis | مفتوحة؛ 239 |
| CHAT-INFRA-003 | P1 | Redis persistence معطلة و`allkeys-lru` قد يطرد مفاتيح state/counters | مشروطة بنوع البيانات المعتمدة على Redis |
| CHAT-INFRA-004 | P2 | migrations عند startup قد تتزامن بين instances | مفتوحة؛ 239 |
| CHAT-INFRA-005 | P2 | لا دليل كافٍ على اختبار استعادة شامل DB + object storage + Redis | مفتوحة؛ 239 |
| CHAT-SUPPLY-001 | P1 | Frontend لا يثبت lockfile/`npm ci` في النطاق المفحوص | مفتوحة؛ 253 |
| CHAT-SUPPLY-002 | P2 | Backend/Preview Builder/SDK dependencies غير مثبتة بالكامل مع hashes/lock | مفتوحة؛ 253 |
| CHAT-SUPPLY-003 | P2 | تدقيق الثغرات لا يغطي كل مكونات frontend/preview-builder/SDKs | مفتوحة؛ 253 |
| CHAT-SUPPLY-004 | P2 | بعض Docker tags متحركة، وغياب `.dockerignore` في نطاقات مفحوصة | مفتوحة؛ 253 |
| CHAT-SUPPLY-005 | P2 | نشر image لا يظهر SBOM/provenance/attestation | مفتوحة؛ 253 |
| CHAT-CICD-001 | P1 | `workflow_dispatch` لبعض workflows الحساسة غير مقيد بفرع main/بيئة محمية | مفتوحة؛ 254؛ يتطلب إعادة تحقق على workflow HEAD |
| CHAT-CICD-002 | P1 | workflow backup يتيح مسار تشغيل يدوي قد يصل لأسرار DB/S3 دون بوابة واضحة | مفتوحة؛ 254؛ لا تشغله |
| CHAT-CICD-003 | P2 | migrations staging لا يظهر لها environment approval في YAML المفحوص | تحتاج تحقق من GitHub environment settings |
| CHAT-CICD-004 | P2 | release v1.0.0 غير immutable في وقت المراجعة | يحتاج تحقق من release الحالي |
| CHAT-LOG-001 | P1 | JWT secret validation يكتفي بكونه غير فارغ/placeholder دون entropy/length قويين | مفتوحة؛ 247 |
| CHAT-LOG-002 | P1 | Webhook Fernet key مشتق من JWT secret؛ rotation قد يكسر فك الأسرار القديمة | مفتوحة؛ 247 |
| CHAT-LOG-003 | P1 | TOTP/OAuth encryption key rotation دون versioning/migration مثبتة | مفتوحة/مشروطة؛ 247 |
| CHAT-LOG-004 | P2 | `last_error=str(exc)` قد يكشف URL/query أو بيانات داخلية | مفتوحة؛ 245/247 |
| CHAT-LOG-005 | P2 | لا توجد طبقة redaction مركزية مثبتة للسجلات | مفتوحة؛ 247 |

### Webhooks والمهام والحذف والتكامل

| ID | الأولوية | المشكلة | الحالة / النطاق |
|---|---|---|---|
| CHAT-WEBHOOK-001 | P1 | webhook in-flight لا يعيد التحقق من endpoint active قبل/بعد الإرسال الخارجي | مفتوحة؛ 245 |
| CHAT-WEBHOOK-002 | P2 | تدوير secret أثناء in-flight delivery يحتاج versioning/semantics واضحة | مفتوحة؛ 245 |
| CHAT-WEBHOOK-003 | P2 | uniqueness تمنع duplicate rows لكنها لا تثبت atomic claim لتسليم واحد | مفتوحة؛ 245 |
| CHAT-TASK-001 | P1 | scheduled task لا يعيد التحقق من user/account/permission بعد انتظار AI provider | مفتوحة؛ 245 |
| CHAT-TASK-002 | P2 | fallback للتنفيذ المباشر داخل HTTP request عند فشل Celery | مفتوحة؛ 245؛ لا تفعيل Celery |
| CHAT-AGENT-001 | P1 | Agent job endpoints لا تعيد فحص workspace membership بعد إزالة العضو في GET/pause/resume/cancel | مفتوحة |
| CHAT-AGENT-002 | P1 | worker لا يعيد فحص العضوية النشطة قبل حفظ النتيجة بعد provider wait | مفتوحة |
| CHAT-AGENT-003 | P1 | agent execution يفتقر إلى atomic claim/running rejection/row lock ضد redelivery | مفتوحة |
| CHAT-AGENT-004 | P2 | pause/cancel/resume race قد يسمح لعامل قديم بالكتابة بعد التغيير | مفتوحة |
| CHAT-AGENT-005 | P2 | commit job ثم `.delay()` قد يترك job queued دون dispatch عند crash؛ لا dispatcher وفق القيود | مفتوحة/مقيدة |
| CHAT-AGENT-006 | P2 | UsageLog لا يرتبط بـagent_job_id/attempt_id ولا يسجل كل استهلاك المحاولات الجزئية | مفتوحة |
| CHAT-DELETE-001 | P1 | حذف الحساب قد يتسابق مع admin delete/active agent tasks؛ admin path لا يستخدم القفل نفسه | مفتوحة؛ 250 وما سبق |
| CHAT-DELETE-002 | P1 | حذف S3 objects قبل DB commit قد يترك metadata دون object إذا فشل commit | مفتوحة؛ 250 |
| CHAT-DELETE-003 | P2 | حذف المستخدم قد يحذف UsageLog، والنسخ الاحتياطية قد تعيد بيانات محذوفة | قرار retention/erasure مطلوب |
| CHAT-DELETE-004 | P2 | AuditLog description قد تحتفظ بالبريد/PII بعد تعيين user_id إلى NULL | مفتوحة؛ تربط CHAT-PRIV-004 |
| CHAT-BILL-001 | P1 | checkout لا يحجز payment session محلياً قبل provider call؛ تزامن الطلبات قد ينشئ أكثر من session | مفتوحة؛ 242 |
| CHAT-BILL-002 | P1 | webhook subscription read-create race | مفتوحة؛ 242 |
| CHAT-BILL-003 | P1 | billing webhook لا يثبت freshness/order guard كافياً | مفتوحة؛ 241 |
| CHAT-BILL-004 | P1 | billing webhook raw body يحتاج سقف حجم مستقل | مفتوحة؛ 241 |

## ضوابط جيدة موثقة في النطاق المفحوص

- Refresh token مربوط بـ`UserSession`، مع rotation واستهلاك JTI ذري عبر Redis في المسارات المفحوصة.
- Refresh tokens المنتهية/المبطلة مرفوضة، وlogout يستهلك refresh JTI ويبطل سجل الجلسة.
- `revoke-all` يزيد `token_version`.
- Cookies تستخدم HttpOnly/Secure؛ وSameSite مضبوط حسب البيئة.
- CSRF Origin validation موجود لطلبات cookie-authenticated state-changing.
- OAuth PKCE S256 وstate hash مع TTL/one-time semantics في المسارات المفحوصة.
- API keys عشوائية، تحفظ كـSHA-256 hash، وتظهر مرة واحدة، مع owner/expiry/revoke/active checks.
- Webhook signatures تستخدم HMAC-SHA256 مع timestamp وevent ID في النطاق المفحوص.
- ToolRegistry يستخدم allowlist/schema/limits، وMCP معطل افتراضياً ومقيد إدارياً.
- بعض مسارات RAG تعيد فحص الملكية والصلاحية بعد انتظار مزود embedding.
- Upload leases/Cleanup Intents تستخدم idempotency/CAS/fencing في التصميم المفحوص؛ هذا لا يبرر تشغيل worker.

## PRs ذات الصلة — ليست موافقات دمج

- **#743:** يضيف Celery Beat schedule دوري كل 60 ثانية ومهمة recovery؛ يتعارض مع قيد عدم تشغيل scheduler/background job. لا يعتمد بصيغته الحالية.
- **#747:** يحتفظ بقفل/معاملة DB أثناء HTTP calls؛ يلزم معالجة ضغط pool قبل أي قبول.
- **#751:** DNS pinning proposal؛ Draft. يلزم إثبات توافق HTTPX/httpcore/SNI/TLS والمنافذ وIPv4/IPv6 وكل مسارات الإرسال.
- **#767:** أسس upload processing غير نشطة؛ لا تفعيل worker. تبقى حدود PDF/DOCX/CSV والذاكرة/CPU/storage موضع معالجة.
- لا PR من هذه المجموعة مدمج أو مصرح بتفعيله بموجب هذا السجل.

## ضوابط المراجعة القادمة ومنع التكرار

- ابدأ بفحص SHA الحالي لـ`HVA09/ai-chat-app`، وقارنه بالـSHA المرجعي أعلاه.
- افحص فقط الملفات/الدوال التي تغيرت منذ SHA المرجعي أو المسارات غير المدرجة في سجل التغطية.
- أضف عموداً/ملحقاً لكل جولة جديدة يذكر: SHA، الملفات الجديدة، الأسئلة الجديدة، findings IDs التي تغيرت حالتها، والاختبارات التي ثبت تشغيلها فعلاً.
- لا تنشئ finding جديداً إذا كان السبب الجذري نفسه؛ أضف ظهوراً/تأثيراً إضافياً إلى ID الأصلي.
- أي إصلاح يحتاج تعديل الملفات المحمية أو تشغيل workers أو DB/storage أو Production يبقى مؤجلاً ويوثق كقرار/بوابة.
- لا تعلن إغلاق finding إلا مع commit SHA يتضمن الإصلاح ودليل CI على SHA نفسه، ومع دليل تشغيل عند الحاجة.

## حدود هذا السجل

- هذا المستند يجمع الملاحظات المسجلة في جولات 233–256؛ لا يدعي إعادة فتح كل ملف أو إعادة تنفيذ الاختبارات.
- بعض الجولات الأقدم لا يتوفر لها SHA في سجل المحادثة الحالي؛ لذلك وُسمت «غير مثبت في الملخص» بدلاً من اختلاق SHA.
- مستويات الأولوية تقديرية وليست CVSS، وبعض النتائج مشروطة بالإعدادات أو البيئة أو صلاحيات المهاجم.
- يجب الرجوع إلى مستودع المنتج وPR/CI الأصلي للتحقق من الحالة الحالية قبل اتخاذ قرار إصلاح أو إطلاق.
- لا يحتوي المستند على أسرار أو بيانات مستخدمين أو بيانات إنتاج.