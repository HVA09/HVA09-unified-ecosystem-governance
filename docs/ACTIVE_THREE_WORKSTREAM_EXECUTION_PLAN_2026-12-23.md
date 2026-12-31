# خطة التنفيذ النشطة للمسارات الثلاثة — 23 ديسمبر 2026

**الحالة:** خطة تنسيق توثيقية قيد التنفيذ (GOV-009).  
**مرجع الحوكمة:** `main` عند `42a95bc7887a14f09c6e4cc9231935fb64a5b4a7`.  
**النطاق:** AI Chat App (CHAT)، AI Core (CORE)، Unified Ecosystem Governance (GOV) فقط.  
**حدود الإثبات:** هذه الخطة مبنية على حالة GitHub والوثائق وPRs/Issues التي تمت قراءتها في 23 ديسمبر 2026. لا تدّعي تشغيل اختبارات محلية أو فحوص إنتاجية.

## 1. خطوط الأساس المؤكدة

| المسار | المستودع | main المرصود | الحالة |
|---|---|---|---|
| CHAT | `HVA09/ai-chat-app` | `018720d457f7391348d3fa341c01114cce7a11e3` | التطبيق النشط؛ أعمال أمان محددة لا تزال مقيدة بقرارات المالك |
| CORE | `HVA09/a-core` | `cc4ac50df775a036491639f1d42024b333cc785a` | PR #15 مدمج؛ أساس Gateway mock فقط، لا اعتماد إنتاجي |
| GOV | `HVA09/HVA09-unified-ecosystem-governance` | `42a95bc7887a14f09c6e4cc9231935fb64a5b4a7` | PR #21 مدمج؛ GOV-008 وGOV-009 مستمران |

## 2. المسار CHAT — AI Chat App

### الحالة والأدلة
- PR #832 ما زال Open + Draft على HEAD `2815405c4c2c38e3cc9548070ada9dadd96bac97`. تعليمات المالك تقصره على التصميم؛ لا مزامنة أو تنفيذ parser/runtime/workers أو تغييرات release.
- Issue #845 / G2-B مفوضة لتنفيذ محدود بموجب تعليق المالك `7973040383` بتاريخ 2026-12-23. كما أكد المالك في رده بتاريخ 2026-12-23 أن رفع ملف داخل مشروع يتطلب `can_edit_project`، وليس عضوية Workspace وحدها.
- فرع التنفيذ الوحيد: `fix/g2b-project-attachment-reader-acl-20261223`، HEAD `0515b4696a18997af6a73457546141a7f135d0bb`; مقارنة `main` عند `018720d457f7391348d3fa341c01114cce7a11e3`: 84 commits ahead / 0 behind.
- `files.py::upload_file` يفرض `can_edit_project` قبل Storage I/O، ويعيد التحقق بعد Storage I/O تحت Workspace lock قبل تثبيت المرفق. أضيف اختبار رفض viewer قبل الكتابة واختبار downgrade من editor إلى viewer أثناء Storage I/O مع التحقق من cleanup. كما تشمل التغييرات ACL/Reader Lease ومسارات العضوية وRBAC.
- **التحقق لم يُنفذ على HEAD الحالي:** لا `py_compile` أو pytest أو Ruff أو PostgreSQL أو CI. الحالة **In Progress — Unvalidated / Not Merge-Ready**، ولا يوجد PR تنفيذ G2-B أو تفعيل إنتاجي.
- أضيف على الفرع إصلاح محافظ بلا schema migration: `has_active_file_read_leases` و`has_active_user_read_leases` يحتفظان بالسجلات المنتهية كـunresolved ولا يسمحان بالتنظيف حتى release صريح؛ `stream_file_with_lease` و`leased_materialize_file` لا يحرران Lease عند فشل إغلاق القارئ/المصدر؛ و`storage.materialize_file` يحاول unlink للملف المؤقت حتى عند فشل `source.close()`. أضيفت اختبارات لهذه الحالات، مع تنظيف fixture اختبار lease المنتهي في finally؛ لكنها authored فقط ولم تُشغّل. النتيجة التشغيلية المقصودة هي defer غير محدود عند reader مجهول؛ لا توجد آلية reconciliation تلقائية.
- يبقى إثبات lock-order الشامل، تصريف كل نسخ Web/Worker القديمة التي قد تحذف leases منتهية أو تحررها وفق العقد القديم، واختبارات PostgreSQL مستقلة بوابات قبل PR/merge/activation. أي سجل reader منتهي أو مجهول يبقى مانع cleanup حتى يثبت الإنهاء؛ قد يتراكم Outbox/objects، ولا يوجد recovery آلي معتمد حالياً. لا يُستنتج غياب deadlocks أو نجاح التنفيذ من مراجعة المصدر.

### الترتيب
1. إبقاء PR #832 منفصلاً ومقيداً بالتصميم فقط.
2. استكمال مراجعة reindex/image indexing وحفظ نتائج مزودي الذكاء الاصطناعي بعد انتظار external I/O، مع Workspace-serialized ACL revalidation.
3. الحصول على قرار مالك منفصل لتصميم reader unresolved/fencing وإغلاق المصدر؛ لا migrations أو تغييرات schema ضمن التفويض الحالي.
4. تشغيل compile + targeted pytest + Ruff + PostgreSQL independent-session tests على exact HEAD في بيئة مجانية فقط.
5. فتح PR تنفيذ واحد فقط بعد التحقق؛ لا دمج أو تفعيل قبل نجاح CI واستيفاء قواعد الحماية والقبول.

### بوابة القبول
- عقد ACL واضح: project upload يتطلب `can_edit_project`; project download/Reader Lease renewal يتطلب `can_read_project`.
- إثبات fail-closed قبل Storage I/O عند invalid scope أو فقد الصلاحية.
- إثبات cleanup الآمن وعدم تحرير Lease قبل تحقق الإغلاق، مع معالجة TTL/unresolved reader وفق قرار مالك.
- اختبارات PostgreSQL مستقلة تثبت serialization/deadlock behavior على المسارات المتنافسة.
- CI ناجح على SHA المراد دمجه، وحماية GitHub مستوفاة.

## 3. المسار CORE — AI Core

### الحالة والأدلة
- main عند `cc4ac50df775a036491639f1d42024b333cc785a`، ولا توجد PRs مفتوحة في آخر جرد.
- PR #15 مدمج، ويكمل جرد المصدر المثبت على A Chat SHA `68bd6b9e380bb1d963650da29583b00c8ee0e2e6`؛ لكنه لا يثبت اختبار A Chat أو live/model evaluation، ولا يغلق سجل CORE-001 في الحوكمة.
- خارطة AI Core تبقي Phase 0 جزئية وPhase 1 قيد العمل؛ Runtime decision مؤجل، والـGateway الحالي mock-only.
- CORE-004 يفتقد registry enforcement لـ`agent_profile`, `permission_level`, `resource_scope`, و`approval`. أدوات Linux/network/cloud/security ليست ضمن registry الحالي، ولا يُسمح بتفعيل T2/T3 أو توسيع MCP.

### الترتيب
1. الحفاظ على حدود الملكية: A Chat يملك بيانات المنتج وACL وruntime والذاكرة وRAG؛ CORE يملك عقود Gateway القابلة لإعادة الاستخدام.
2. إكمال مصالحة CORE-001 على مستوى سجل الحوكمة: route/service inventory، مراجع الاختبارات، وما تم اختباره فعلياً مقابل ما بقي مجرد مرجع ساكن.
3. لا تغلق CORE-001 قبل اكتمال التغطية المطلوبة أو توثيق استثناءات معتمدة من المالك.
4. إبقاء CORE-002 Proposed حتى وجود workload ومتطلبات تشغيل/خصوصية/تكلفة وأجهزة وقياسات مقارنة قابلة للتكرار وADR معتمد.
5. إبقاء CORE-003 Blocked حتى قرار مالك يحدد حالات الاستخدام ومعايير القبول.
6. تطوير CORE-004 كتصميم/عقد واختبارات سلبية فقط؛ لا صلاحيات أدوات خارجية أو تنفيذ T2/T3 قبل اعتماد enforceable registry والـaudit.

### بوابة القبول
- مصدر محدد لكل capability مع owner وACL boundary.
- فصل صريح بين implemented / test-referenced / executed / production-verified.
- قرارات runtime وspecialists مستقلة ومعتمدة؛ لا استنتاجها من وثائق S4/S5 التاريخية.
- CI على exact HEAD وعدم إدخال أسرار أو خدمات مدفوعة.

## 4. المسار GOV — الحوكمة والتنسيق

### الحالة والأدلة
- PR #21 مدمج في main، وسجل DEC-020 يزيل شرط المراقب المستقل من GOV-008 دون إلغاء CI أو قواعد الحماية أو الضوابط الأمنية.
- GOV-008 ما زال In Progress: يلزم إكمال جرد المراجع الحاكمة، وضمان أن أي ظهور Lumen/ERP خارج الأرشيف موسوم Historical / Cancelled ولا ينشئ عملاً أو تبعية أو موافقة.
- GOV-009 أصبح In Progress بهذه الخطة؛ لا إعادة استخدام خطة الخمسين مهمة أو خطة المسارات الأربعة، ولا إعادة توزيع مهام المشاريع الملغاة.

### الترتيب
1. استكمال GOV-008 بفحص المراجع النشطة والفهارس وREADME؛ إبقاء وثائق الأرشيف التاريخي دون إعادة كتابة التاريخ.
2. الحفاظ على خطة الثلاثة مسارات كمرجع التنسيق الحالي وتحديثها عند تغير SHA أو status أو قرار مالك.
3. إبقاء سجل المهام هو مرجع الحالة، وعدم تحويل Ready/Blocked/Proposed إلى Done دون أدلة القبول.
4. أي تغيير حوكمي جديد يكون PR واحداً غير متداخل، مع CI على exact HEAD.

### بوابة القبول
- اكتمال مصالحة الوثائق الحاكمة والفهارس.
- وضوح قرارات المالك وحدودها وعدم تعارضها مع branch protection.
- روابط صحيحة وفحوص docs CI ناجحة على SHA النهائي.
- تحديث سجل المهام مع أدلة قابلة للتتبع.

## 5. التبعيات المشتركة وموانع الدمج

| العنصر | الحالة المرصودة | أثره |
|---|---|---|
| AI Evaluation PR #3 | CI ناجح على `e0451156ecbf61e788b29bb8c667463bff692e4a`; GitHub يتطلب approval من شخص غير آخر من دفع التغيير | لا دمج قبل استيفاء حماية الفرع |
| Developer Control Plane PR #1 | CI run #50936119943 فشل قبل بدء الخطوات؛ لا runner/job logs قابلة للاستخدام | تشخيص فقط؛ لا إعادة تشغيل مدفوعة |
| Containment Lab PR #2 | Draft، وتوجيه المالك يمنع التنفيذ/التعديل حتى موافقة منفصلة | إبقاءه كما هو |
| AI Chat App PR #832 | Draft، تصميم فقط بموجب توجيه المالك | إبقاءه كما هو |

لا تُعد هذه العناصر تفويضاً لتغيير branch protection أو إعادة تشغيل hosted runners أو تعديل أسرار/إعدادات إنتاجية.

## 6. سياسة التتابع وإدارة PRs

1. PR واحد نشط لكل مشكلة أو مرحلة أمنية؛ لا فروع متوازية تعالج العيب نفسه.
2. افحص تعليقات المالك وتعليمات المستودع وreview threads قبل أي تعديل.
3. حدّث الفرع من main قبل المراجعة النهائية إذا لم يمنع توجيه مالك صريح ذلك.
4. أصلح التعارض فور ظهوره، ثم أعد كل الفحوص على exact HEAD.
5. ادمج فور استيفاء جميع شروط القبول والفحوص والمراجعات وقواعد حماية GitHub؛ لا تجاوز للموافقات المطلوبة.
6. لا تحوّل Draft إلى Ready أو تدمج طلباً أمنياً لمجرد إزالة علامة Draft.
7. لا موارد مدفوعة ولا اختبارات إنتاجية أو مفاتيح TPM/HSM/KMS دون اعتماد ملكية وتشغيل ونطاق صريح.

## 7. تحديث الخطة

يُحدّث هذا المستند عند تغير main SHA أو حالة PR/Issue أو قرار مالك أو نتيجة CI. كل تحديث يذكر وقت الفحص، المرجع الدقيق، وما إذا كانت المعلومة مصدرية أو اختباراً منفذاً أو تحققاً إنتاجياً. لا يُعد هذا المستند بحد ذاته موافقة على التنفيذ أو الدمج.


---

## 8. تحديث تنفيذي لاحق — G2-B / Issue #845 (23 ديسمبر 2026)

**هذا التحديث يستبدل وصف «لا يوجد تفويض للتنفيذ» في القسم 2 فقط؛ ولا يغيّر حدود PR #832 أو قرارات المالك الستة أو شروط التفعيل.**

### قرار المالك ونطاقه
- تعليق المالك في AI Chat App Issue #845، رقم `7973040383`، رفع صراحةً الحظر السابق عن أول مسار تنفيذ محدود: Project-scoped binary FileAttachment authorization وReader Lease lifecycle.
- يشمل التفويض: فرض `can_read_project` على التنزيل وكل heartbeat للمرفقات ذات `project_id`؛ إبقاء سياسات Workspace-only وPrivate مستقلة؛ رفض النطاق غير المتسق قبل Storage I/O؛ إيقاف البث عند أول heartbeat يفشل بعد سحب الصلاحية؛ وتغطية Workspace-role downgrade وcleanup/acquire/renew باختبارات PostgreSQL مستقلة وحتمية.
- التفويض لا يسمح بنشر إنتاجي أو تفعيل التغيير أو migrations/schema changes أو الأسرار أو مفاتيح TPM/HSM/KMS أو تشغيل بيانات العملاء أو hosted runners مدفوعة. أي migration أو تغيير في قرارات المالك الستة يتطلب قراراً منفصلاً.
- PR #832 يبقى Open + Draft + Unmerged وفق توجيهاته المستقلة؛ لا مزامنة أو تنفيذ parser/runtime/workers ضمن G2-B.

### الحالة الحية في وقت التحديث
- AI Chat App `main`: `018720d457f7391348d3fa341c01114cce7a11e3`.
- فرع التنفيذ الوحيد: `fix/g2b-project-attachment-reader-acl-20261223`.
- HEAD المرصود: `5cea1b9941a736e8cfe18d11a1a01509841990f8`; المقارنة: 35 commits ahead / 0 behind.
- لا يوجد PR تنفيذ G2-B مفتوح حتى هذا التحديث، ولا يوجد فرع ثانٍ متداخل.
- أُضيفت حواجز ACL وReader Lease ومسارات Workspace/RBAC، واختبارات authored لتراجع صلاحية المشروع، وتزامن heartbeat/revocation، ورفض admission بعد `deletion_pending`. هذه تغييرات على الفرع وليست دليلاً على اجتيازها.
- **التحقق لم يُنفذ:** لا `py_compile` أو pytest أو Ruff أو PostgreSQL execution أو CI على HEAD الحالي. لذلك الحالة **In Progress — Unvalidated / Not Merge-Ready** وليست Verified أو Done.
- أُجري تدقيق مصدري إضافي لمسار delete/outbox: حذف الملف يسجل outbox intent ويضع `deletion_pending` في معاملة واحدة تحت User → Workspace → FileAttachment، ثم يرسل wake-up بعد commit؛ admission يرفض أي ملف ليس `available`؛ العامل يفحص active leases قبل storage deletion. بقي اختبار مستقل مطلوب لمسار «يوجد active lease بالفعل» وإثبات أن cleanup يؤجل ولا يستدعي storage حتى release/expiry.
- يبقى إثبات lock-order الشامل، جرد/تصريف نسخ Web/Worker القديمة، وتشغيل الاختبارات على بيئة PostgreSQL مجانية بوابات سابقة لأي PR/merge/activation. لا تُستنتج سلامة deadlock أو نجاح التنفيذ من قراءة المصدر.

### الإجراء التالي
استكمال الاختبارات الحتمية الناقصة ومراجعة كل مسارات project delete/retention/account delete/assistant snapshot restore/upload/index، ثم تشغيل compile + targeted pytest + Ruff على exact HEAD في بيئة مجانية. بعد نجاح ذلك فقط يُفتح PR واحد، وتُعاد فحوصه على exact SHA؛ لا دمج أو تفعيل قبل استيفاء قواعد الحماية والقبول.


## 9. قرار المالك اللاحق — اعتماد Migration لـReader Lease Recovery + Fencing (23 ديسمبر 2026)

**قرار المالك:** وافق المالك صراحةً في المحادثة بتاريخ 2026-12-23 على توسيع التفويض ليشمل تصميم وتنفيذ Migration لنظام Reader Lease Recovery/Fencing على فرع G2-B نفسه، دون نشر أو تفعيل إنتاجي. يوثق AI Chat App Issue #845 comment `8010192027` هذا القرار والتصميم.

### التغيير المصرح به على الفرع الوحيد
- الفرع: `fix/g2b-project-attachment-reader-acl-20261223`.
- HEAD: `0515b4696a18997af6a73457546141a7f135d0bb`; مقارنة `main` `018720d457f7391348d3fa341c01114cce7a11e3`: 84 commits ahead / 0 behind.
- Migration authored فقط: `0092_reader_lease_recovery_fencing`، parent `0091_posthog_analytics_consent`. لم تُطبق على أي قاعدة بيانات.
- حقول الحالة: `active | unresolved | released`، heartbeat/unresolved/close evidence، reader instance identity يتجدد بعد PID change لتغطية Celery prefork، fencing token متزايد لكل attachment، وجدول counters بلا FK ليبقى الجيل بعد حذف metadata، وفهرس reader-instance/status لدعم inventory والاسترداد.
- كل leases الموجودة قبل migration تُحوّل إلى `unresolved` مع سبب `legacy_lease_requires_termination_attestation`; كما يبقى server default هو `unresolved` حتى لا تنشئ النسخ القديمة leases قابلة للتنظيف عند إغفال حقل status. لا يُستنتج توقف القارئ من TTL.
- القراء المتزامنون على الملف نفسه يشتركون في epoch واحد، والـleases الجديدة ترث epoch الحالي. طلب حذف الملف يرفع epoch في المعاملة نفسها التي تثبت `deletion_pending` وoutbox intent؛ لذلك تفشل heartbeats لكل قارئ من epoch سابق بعد commit. release/unresolved transitions تتحقق من token الخاص بسجل lease نفسه حتى يستطيع القارئ fenced تسجيل إغلاقه دون تجديد الصلاحية. انتهاء heartbeat يحول السجل إلى unresolved ولا يحذفه. cleanup يظل محظوراً عند وجود active/unresolved.
- إغلاق stream/materialization لا يحرر lease إلا مع close evidence؛ فشل الإغلاق أو بقاء heartbeat worker حياً ينقل السجل إلى unresolved.
- أضيف internal `record_verified_reader_termination` لتسجيل مرجع attestation خارجي واسم المسؤول ووقت التحقق. ليس HTTP endpoint، ولا يجوز استدعاؤه إلا بعد تحقق مستقل من supervisor/container termination. لا يوجد حالياً supervisor adapter أو reconciliation آلي متصل.
- downgrade يرفض التنفيذ ما دامت سجلات lease موجودة، لتجنب فقد دليل lifecycle.

### حدود التشغيل والبوابات
- القرار لا يسمح بتطبيق Migration في production، deployment، release activation، paid runners، أو استخدام customer data.
- قبل أي rollout لاحق: تصريف كل Web/Worker قديم يمكنه حذف expired leases أو renewal/release وفق العقد القديم، وتوثيق إثبات termination.
- يلزم تحديد وربط مصدر attestation موثوق قبل أتمتة stale-reader recovery.
- لا تزال compile, Ruff, targeted pytest, migration upgrade/downgrade validation, PostgreSQL independent-session race tests وCI غير منفذة على exact HEAD. الحالة **In Progress — Unvalidated / Not Merge-Ready**.
- لا يوجد implementation PR لـG2-B؛ لا يُفتح حتى توفر بيئة تحقق مجانية وتشغيل جميع بوابات القبول. PR #832 وTPM/HSM/KMS يبقيان ضمن hold منفصل.


---

## 10. تحديث متابعة G2-B — post-provider ACL serialization (24 ديسمبر 2026)

**مصدر الحالة:** GitHub AI Chat App branch/file reads + compare + Issue #845 comment 8010521054. هذا تحديث مصدري/توثيقي؛ ليس نتيجة تشغيل اختبارات.

- AI Chat App main: 018720d457f7391348d3fa341c01114cce7a11e3.
- فرع G2-B الوحيد: fix/g2b-project-attachment-reader-acl-20261223.
- HEAD الحالي: 37ba3a2b76914d5358447a37ea7b8803935368af؛ المقارنة: 87 commits ahead / 0 behind.
- لا يوجد PR تنفيذ G2-B مفتوح. PR #832 مستقل ويبقى Open + Draft + Unmerged وفق قرار المالك.

### تحديثات المصدر على الفرع
- image_rag.index_image_file: بعد عودة Vision يحفظ وصف الصورة، ويجري embeddings خارج معاملة DB؛ بعد provider I/O يعيد قفل Workspace ثم FileAttachment، ويحدّث scope/ACL قبل حفظ chunks. هذا يغلق فجوة persistence بعد انتظار embeddings على مستوى المصدر، مع اختبار authored يحاكي revoke أثناء embeddings ويثبت أن persist لا يُستدعى.
- files.py::reindex_file_for_rag: يقرأ workspace lock target دون قفل attachment، ثم يأخذ Workspace lock قبل FileAttachment row lock، ويعيد فحص ACL وحالة الملف وبصمة المصدر قبل حفظ المقاطع.
- هذه التغييرات source-confirmed من GitHub، لكن لم تُنفذ الاختبارات بعد؛ لا يُدّعى إثبات deadlock freedom أو concurrency behavior.

### الحالة والبوابات
- CHAT-011 يبقى In Progress — Unvalidated / Not Merge-Ready.
- لا compile أو Ruff أو pytest أو PostgreSQL independent-session run أو migration validation أو CI على HEAD الحالي.
- Migration 0092_reader_lease_recovery_fencing authored فقط وغير مطبقة.
- لا deployment أو production migration أو تشغيل بيانات عملاء أو paid runner.
- البوابات المتبقية: تشغيل compile/Ruff/targeted pytest على exact HEAD في بيئة مجانية؛ اختبارات PostgreSQL مستقلة تثبت Workspace → FileAttachment serialization وrevoke-vs-renew/index persistence وcleanup/acquire races؛ إثبات drain/termination لكل Web/Worker قديم؛ وتحديد مصدر supervisor attestation موثوق قبل recovery automation.
- لا تفتح PR تنفيذي ولا تدمج قبل استيفاء التحقق وقواعد حماية GitHub. لا تغيّر PR #832 أو نطاق TPM/HSM/KMS.


## 11. متابعة G2-B — privatization heartbeat guard (24 ديسمبر 2026)

- AI Chat App branch `fix/g2b-project-attachment-reader-acl-20261223` أصبح عند HEAD `3ecab6f01d2535564a07e33eb24663d39fe8d38f`، أي 89 ahead / 0 behind `main` (`018720d457f7391348d3fa341c01114cce7a11e3`).
- تدقيق project retention كشف أن `privatize_project_attachments` ينقل ملفات المشروع إلى private uploader-only scope (`workspace_id=NULL`, `project_id=NULL`). كان heartbeat reader-bound يسمح بتجديد lease بعد هذا الانتقال دون إثبات أن القارئ هو uploader.
- عُدّل `renew_file_read_lease` ليفرض uploader identity عند private scope قبل التجديد؛ بقيت سياسة workspace-only منفصلة. أضيف اختبار تكاملي يستعمل `privatize_project_attachments` الحقيقي ويؤكد رفض heartbeat للعضو السابق.
- اختبار regression authored فقط وغير منفذ. لا compile/Ruff/pytest/PostgreSQL/Alembic/CI على exact HEAD؛ الحالة تبقى In Progress — Unvalidated / Not Merge-Ready.
- Finding مفتوح غير منفذ: `projects.py::delete_project` ينفذ حذف preview artifact objects خارجياً قبل Workspace lock وقبل DB commit، ولا يستخدم durable preview-cleanup outbox. لا تنقل I/O الخارجي تحت DB lock؛ يلزم تصميم intent/outbox idempotent منفصل قبل الإصلاح.
- Migration 0092 authored فقط وغير مطبقة. لا PR تنفيذ G2-B ولا deployment أو paid runner. Issue #845 comment 8010682822 يسجل التفصيل.


## 12. متابعة G2-B — transactional preview cleanup + storage provenance (24 ديسمبر 2026)

- AI Chat App G2-B branch `fix/g2b-project-attachment-reader-acl-20261223` وصل إلى HEAD `dbde3550266613d5f988cb6217e4c6de2edfcd84`، 99 ahead / 0 behind `main` (`018720d457f7391348d3fa341c01114cce7a11e3`).
- `projects.py::delete_project` لم يعد ينفذ Object Storage I/O قبل Workspace lock. بعد إعادة التفويض وقفل Workspace، يقفل preview metadata rows ويضيف `delete_file` outbox intent لكل manifest object ضمن نفس معاملة حذف المشروع؛ commit يسبق best-effort dispatch. عامل outbox الحالي يوفر idempotent delete، storage-profile check، retries/backoff وlease-token fencing.
- manifest paths يعاد التحقق منها عبر `_safe_zip_path`، وfallback paths تبقى تحت `UPLOAD_DIR` باستخدام helper الموجود.
- أضيف `ProjectPreviewArtifact.storage_profile_id` ومهاجرة `0093_preview_artifact_storage_provenance` (nullable FK إلى `storage_profiles`). `register_preview_artifact` يسجل backend identity عند النشر؛ cleanup يستخدم provenance المحفوظ ولا يخمن من إعدادات اليوم.
- legacy preview rows بلا storage provenance تفشل مغلقة: حذف المشروع يعيد 503 ولا يحذف المشروع؛ أضيف regression test لهذا السلوك. وأضيف اختبار outbox يؤكد وجود intent لكل object بعد حذف المشروع. الاختبارات authored فقط وغير منفذة.
- الحالة CHAT-011: In Progress — Unvalidated / Not Merge-Ready. لا compile/Ruff/pytest/PostgreSQL/Alembic upgrade/downgrade/CI على exact HEAD. Migration 0092 و0093 authored فقط وغير مطبقتين. لا deployment أو paid runner.
- يلزم قبل الدمج: خطة reconcile للـlegacy preview rows بلا storage profile؛ تشغيل اختبارات التطبيق وPostgreSQL المستقلة؛ التحقق من migration chain على قاعدة اختبار؛ drain/termination للنسخ القديمة ومصدر supervisor attestation. لا PR تنفيذ G2-B حتى استكمال التحقق.
- Issue #845 comment 8010794047 يسجل implementation status والتفاصيل.


## 13. متابعة G2-B — توحيد دورة حياة تنظيف المعاينات (24 ديسمبر 2026)

- AI Chat App G2-B branch `fix/g2b-project-attachment-reader-acl-20261223` وصل إلى HEAD `a5b1164a24b0a62ccfa2535f2f38f275291f58a7`، 107 ahead / 0 behind `main` (`018720d457f7391348d3fa341c01114cce7a11e3`).
- تم توحيد المسارات الثلاثة المتبقية لتنظيف المعاينات عبر `StorageCleanupOutbox`: supersession عند نشر معاينة جديدة، expiration عند قراءة قائمة المعاينات، والحذف اليدوي. انتقال حالة metadata وكتابة intents أصبحا ضمن transaction واحدة؛ dispatch يأتي بعد commit.
- أزيل helper الحذف المتزامن القديم من registry لمنع إعادة استخدام مسار Object Storage I/O المباشر. كما أصبح الحذف اليدوي يقفل Workspace ويعيد تحميل المشروع والعضوية ويعيد التفويض قبل قفل artifact row، لمنع سباق تغيير العضوية.
- السجلات القديمة بلا `storage_profile_id` لا يجري تخمين backend لها. تدقيق المصدر اللاحق كشف أن مسار expiration/supersession يتجاوز هذه السجلات بصمت، بينما الحذف اليدوي وحذف المشروع يفشلان مغلقاً؛ لذا قد تنتقل الحالة إلى expired/superseded بلا cleanup intent. انظر القسم 16.
- عامل polling `process_storage_cleanup_outbox` مضاف إلى Celery Beat فقط عند `STORAGE_CLEANUP_OUTBOX_ENABLED=true`. dispatch الفوري best-effort؛ polling fallback يتطلب ضبط المتغير في Beat وتشغيل worker. لم يتم تفعيل إعداد إنتاجي أو تغيير deployment.
- أضيفت/حُدثت اختبارات regression لتغطية supersession وexpiration والحذف اليدوي وحذف المشروع، لكنها authored فقط وغير منفذة.
- CHAT-011 يبقى In Progress — Unvalidated / Not Merge-Ready. لا compile/Ruff/pytest/PostgreSQL/Alembic validation/CI على exact HEAD؛ migrations 0092/0093 authored وغير مطبقة. لا production deployment أو paid runner.
- بوابات إضافية: تسوية legacy preview rows، تفعيل/مراقبة outbox في بيئة اختبار/تشغيل معتمدة، اختبارات concurrency مستقلة، واختبار ترحيلات قاعدة البيانات. Issue #845 comment 8010937072 يسجل التغيير.


## 14. تدقيق storage-profile binding وDependabot blockers (24 ديسمبر 2026، توقيت ليبيا UTC+02:00؛ 23 ديسمبر 2026 UTC)

- أُعيد فحص مصدر G2-B مباشرة على HEAD `a5b1164a24b0a62ccfa2535f2f38f275291f58a7` في 24 ديسمبر بتوقيت ليبيا (UTC+02:00؛ 23 ديسمبر UTC)، بعد وقت إنشاء commit التوثيق `cf76e716f2236e54eecc3fbdcc9414e89afcb7ee`؛ الفرع ما زال 107 ahead / 0 behind `main` عند `018720d457f7391348d3fa341c01114cce7a11e3`.
- `PublishedPreview` لا يحتوي `storage_profile_id`، و`publish_preview_artifact` يستدعي `put_bytes` لكل ملف. `put_bytes/get_bytes/delete_file` تحل backend/bucket من إعدادات العملية الحالية بدلاً من adapter ثابت مربوط إلى profile محدد.
- `register_preview_artifact` يستدعي `get_or_create_active_storage_profile` بعد اكتمال الرفع؛ بالتالي profile المسجل ليس دليلاً مضموناً على backend الذي استقبل كل write.
- `serve_preview_artifact` يقرأ metadata ثم يستدعي `read_preview_file` دون تمرير profile ID؛ `get_bytes` يقرأ من backend النشط حالياً. بعد storage config rotation قد تصبح المعاينة غير قابلة للقراءة أو يجري توجيه القراءة إلى backend مختلف.
- cleanup outbox يحفظ `storage_profile_id`، والعامل يرفض التنفيذ إذا اختلف عن active profile ثم يستدعي `delete_file` بإعدادات البيئة الحالية. هذا fail-closed ضد حذف object من bucket خاطئ، لكنه لا ينفذ cleanup على backend القديم بعد rotation، وقد تبقى intents معلقة/تفشل.
- التصحيح المطلوب: immutable profile-bound adapter؛ capture/persist profile قبل أول write؛ تمرير الهوية عبر PublishedPreview وregistry؛ resolve profile ذاته للقراءة والحذف باستخدام credential reference معتمد دون تخزين الأسرار في DB؛ وفشل مغلق مع reconciliation واضح عند غياب profile أو credential. اختبارات مطلوبة لتدوير الإعدادات بين publish/read/delete ولـACL revoke أثناء upload مع durable compensation. لا DB locks عبر Object Storage I/O.
- تم توثيق findings في Issue #845 comment 8011917291. لا source changes أو migrations أو runtime changes في هذه الجولة.

## 15. Dependabot security/CI blockers (24 ديسمبر 2026، توقيت ليبيا UTC+02:00؛ 23 ديسمبر 2026 UTC)

- PRs #854–#861 و#863 تفشل في `pip-audit` بسبب `pillow 13.0.0` و`CVE-2026-137940` / `GHSA-rr9w-vmjp-9cg9`، عبر `qrcode[pil]>=8.2` المستخدم لتوليد PNG QR في مسار 2FA. لا يوجد fixed PyPI release منشور وفق GHSA/OSV وقت الفحص؛ upstream fix commit موجود، لكنه لا يثبت نشر حزمة ثابتة. لا تخفض أو تتجاوز audit.
- لم يُعثر على استدعاء `ImageMath` في التطبيق، لكن Pillow لازالت تبعية مثبتة؛ هذا يقلل دليل قابلية الوصول المحدد ولا يزيل الثغرة من dependency audit. إزالة `[pil]` تتطلب تغيير عقد QR من PNG إلى SVG وتحديث الواجهة والاختبارات؛ لم ينفذ هذا التغيير.
- Issue #864 تتبع التحقق والمعالجة.
- PR #862 يفشل لأن workflow يثبت/يتوقع Ruff `0.17.7` بينما Dependabot branch يرفع `requirements-dev.txt` إلى `0.17.8`. هذا mismatch في assertion وليس Ruff lint failure. يلزم توحيد version source أو التراجع المقصود عن bump؛ لا bypass.
- لم تُشغل hosted CI إضافية ولم يتم دمج أي من #854–#863. تبقى جميعها مفتوحة حتى اكتمال الشروط.


## 16. تدقيق نهائي لمسار حذف المعاينات وتزامن القراءة (24 ديسمبر 2026، توقيت ليبيا UTC+02:00؛ 23 ديسمبر 2026 UTC)

- أعيد تتبع `project_preview_artifact_registry.py` و`storage_cleanup_outbox.py` و`tasks.py` و`projects.py` على G2-B HEAD `a5b1164a24b0a62ccfa2535f2f38f275291f58a7`.
- **حذف غير مربوط فعلياً بملف التخزين المحفوظ:** عامل outbox يقارن `storage_profile_id` مع الملف النشط، ثم يستدعي `delete_file()` التي تعيد قراءة إعدادات S3/client/bucket العامة وقت الحذف. لذلك لا يمثل check-then-use ربطاً ثابتاً؛ قد يتغير الإعداد بين المقارنة والحذف. عند اختلاف profile قد يعيد العامل المحاولة حتى الفشل النهائي، بدلاً من تنفيذ الحذف على backend الأصلي. مسار user-prefix cleanup يحتاج أيضاً profile binding.
- **سباق قراءة المعاينة مع التنظيف:** `serve_preview_artifact()` يتحقق من metadata الفعالة وmanifest ثم يستدعي `read_preview_file()` دون preview-reader lease أو تنسيق مشترك مع cleanup. يمكن أن يزيل عامل التنظيف object بعد التحقق وقبل/أثناء القراءة. FileAttachment reader leases لا تحمي PreviewArtifact.
- **فجوة legacy مثبتة:** `_enqueue_preview_cleanup()` يتجاوز السجل بلا `storage_profile_id` باستخدام `continue`; expiration/supersession يمكن أن يثبتا انتقال الحالة دون cleanup intent أو durable reconciliation hold. في المقابل، الحذف اليدوي وحذف المشروع يفشلان مغلقاً عند غياب provenance.
- **المعالجة المطلوبة كوحدة واحدة:** profile-bound immutable storage adapter لعمليات put/get/delete؛ capture للملف قبل أول write وحفظه في `PublishedPreview` وmetadata؛ resolve profile/credential reference الأصلي لكل read/delete دون تخزين الأسرار؛ preview-artifact read lease/fencing أو بروتوكول تنسيق مكافئ مع cleanup؛ وحالة reconciliation/hold دائمة للسجلات القديمة بلا provenance. لا DB locks أثناء object-store I/O.
- اختبارات حتمية مطلوبة: تبديل active config بين compare/delete، read متزامن مع expiry/supersession، legacy row في expiration وsupersession/manual/project deletion، وفشل credentials أو profile resolution. Issue #845 comment 8012251646 يحتوي evidence والتصميم المطلوب.
- لا تغييرات في كود المنتج أو migrations أو إعدادات runtime في هذه الجولة. CHAT-011 يبقى In Progress — Unvalidated / Not Merge-Ready؛ لا اختبارات أو CI أو Alembic على exact HEAD، ولا deployment أو paid runner.


## 14. متابعة G2-B — storage provenance and operation-scoped binding audit (25 ديسمبر 2026)

**مصدر الحالة:** فحص مباشر لفرع AI Chat App وملفات المصدر ومقارنة GitHub وIssue #845. هذا تحديث توثيقي ومراجعة مصدر فقط؛ لا يمثل اختباراً أو تحققاً تشغيلياً.

- AI Chat App `main` عند `018720d457f7391348d3fa341c01114cce7a11e3`؛ فرع G2-B `fix/g2b-project-attachment-reader-acl-20261223` عند `a5b1164a24b0a62ccfa2535f2f38f275291f58a7`، 107 ahead / 0 behind.
- أُعيد تأكيد أن `active_storage_profile_identity()` يستخدم credential reference ثابتاً لا يحدد نسخة الاعتماد الفعلية؛ لذلك لا يثبت هوية العميل/الاعتماد بعد rotation.
- `enqueue_user_storage_cleanup()` لا يلتقط `storage_profile_id`؛ و`delete_user_prefix` في العامل يستخدم `delete_user_objects()` وإعدادات `UPLOAD_DIR` الحالية دون ربط العملية بالملف الشخصي الأصلي.
- مسار `delete_file` يقارن profile ID الحالي ثم يستدعي دالة حذف عامة تعيد حل الإعدادات والعميل؛ يبقى check-then-use قائماً.
- عمليات `put_bytes()` و`get_bytes()` و`delete_file()` و`delete_user_objects()` تحل إعدادات التخزين العامة عند التنفيذ. لذلك لا يكفي حفظ profile ID في سجل metadata دون adapter/عميل operation-scoped ثابت.
- المعاينات تحتاج publication intent قبل I/O، وإيصالات لكل object، وتعويضاً durable عند فشل الرفع الجزئي أو registry؛ كما يلزم read lease/fencing أو تنسيق مكافئ، وإعادة فحص ACL تحت workspace serialization قبل التفعيل.
- الأدلة التفصيلية موثقة في AI Chat App Issue #845 comments: `8015030515`, `8015039923`, `8015127457`.
- **المعالجة المطلوبة قبل merge:** تصميم adapter غير قابل للتبديل أثناء العملية، provenance دقيق للـlocal root وremote endpoint/bucket ونسخة الاعتماد دون تخزين الأسرار، fail-closed للـlegacy rows، reconciliation صريح، واختبارات deterministic لـS3/local rotation وcredential rotation وwrong-target prevention وpartial publication وauthorization revoke during publication.
- **الحالة:** CHAT-011 / G2-B — In Progress / Unvalidated / Not Merge-Ready. لا اختبارات محلية أو PostgreSQL أو Alembic أو CI على exact HEAD، ولا تطبيق migrations 0092/0093، ولا نشر أو تفعيل إنتاجي. لا hosted/paid CI في هذه الجولة.
- **الخطوة التالية:** فحص كل call sites لإنشاء cleanup intents وحدود المعاملات، ثم وضع تصميم/patch محدود متكامل على فرع G2-B نفسه فقط بعد إثبات واجهات التخزين وسلامة التوافق؛ لا إنشاء فرع مكرر ولا فتح PR قبل التحقق المجاني من exact HEAD.

- Additional trace on 25 Dec found that both self-service `DELETE /users/me` and admin `DELETE /admin/users/{user_id}` use the same profile-less account-prefix cleanup helper. In `routers/files.py`, `put_file()` executes before `get_or_create_active_storage_profile()`, so FileAttachment provenance is captured after the object write. Upload compensation likewise uses a separate cleanup intent and global delete path rather than the writer's exact adapter. AI Chat App Issue #845 comment `8048804503` records the call-site evidence and required correction. These findings expand the operation-scoped adapter requirement to uploads and upload-compensation intents, not only preview artifacts and outbox cleanup.


## 15. Cross-repository follow-up snapshot — 25 December 2026

This snapshot records live GitHub state checked on 25 Dec 2026. It does not supersede the detailed owner constraints in the relevant PRs/issues.

### AI Chat App — G2-B storage provenance
- Branch `fix/g2b-project-attachment-reader-acl-20261223`: HEAD `a5b1164a24b0a62ccfa2535f2f38f275291f58a7`; main `018720d457f7391348d3fa341c01114cce7a11e3`; comparison 107 ahead / 0 behind.
- Issue #845 comments `8049990742` and `8050011211` document preview publication gaps and the missing immutable credential-generation resolver.
- The current `StorageProfile` schema lacks a credential-generation field/provider contract; cleanup outbox profile reference is nullable; account-prefix enqueue leaves it unset; worker resolves the current environment/root at execution time.
- The current migration creates profile metadata but does not safely reconcile historical attachment/outbox rows. Do not backfill old rows to the current profile by assumption.
- Disposition: In Progress / Unvalidated / Not Merge-Ready. No code, migrations, CI, storage data, or production changes made in this snapshot.

### AI Evaluation — PR #3
- PR #3 remains Open + Ready + Unmerged; branch `security/trusted-backup-digest` is 18 ahead / 0 behind at `e0451156ecbf61e788b29bb8c667463bff692e4a`.
- Exact-head GitHub Actions CI run #51192259476 is completed successfully.
- Current submitted review is COMMENTED, not APPROVED. PR acceptance criteria still require approval from someone other than the last pusher and owner acceptance.
- Disposition: do not bypass repository protection; keep open until the required approval is available.

### Unified Developer Control Plane — PR #1
- PR #1 remains Open + Ready + Unmerged; branch `feat/local-control-plane-foundation` is 16 ahead / 0 behind at `53272da2754ab78d467dfbb7835a0b93bd306069`.
- Exact-head workflow run #50936119943 is completed with failure; both jobs had zero steps, runner_id 0 and no retrievable logs. Root cause remains unknown; do not attribute it to billing or code without evidence.
- Disposition: no merge until usable CI evidence and required review evidence are available. No paid retry initiated.

### Containment Lab — PR #2
- Remains Open + Draft + Unmerged at `f5ae9df36b35b5c2b0e9a6f704310ab8024bd8c9`.
- Preserve owner instruction: no workflow/test edits, no self-hosted runner, no execution, no paid CI, no runtime/production wiring absent separate explicit approval.

### AI Core
- No open PRs observed in `HVA09/a-core` at this snapshot. No code change initiated.

### Operating disposition
- Continue one active PR per workstream/phase; do not create duplicate security branches.
- Merge only after exact-head required checks and repository rules are satisfied. The owner's preference to avoid unnecessary independent review does not waive a required GitHub approval or a recorded owner gate.
- No hosted/paid CI, migration application, secrets changes, or production operations were initiated in this snapshot.


## 16. AI Chat App PR #832 — durable parser-hold/storage guard coordination (29 December 2026)

**Live evidence checked:** GitHub PR metadata, exact-head workflow runs, source reads from AI Chat App `main` and PR #832 HEAD.

- PR: https://github.com/HVA09/ai-chat-app/pull/832 — Open, Draft, Unmerged; branch `security/durable-parser-hold-foundation-20261204`; HEAD `47abd121a65e67057a7e3ccddb0d0caad855cea4`; 69 commits ahead / 0 behind per current PR metadata. The branch has not changed since the prior recorded evidence.
- Exact-head CI run #52213908006 and CodeQL run #52213907849 are completed successfully. These results apply only to the exact HEAD above; they do not validate later changes because none have yet been pushed.
- Owner-approved architecture is recorded in PR comments #8170041548 and #8170042995: durable PostgreSQL resource-guard rows, canonical hierarchical user-prefix/object keys, monotonic generation, states open/deleting/blocked, race-safe insert-on-conflict followed by SELECT FOR UPDATE, deterministic multi-key locking, and fail-closed handling of stale workers. A database fencing token does not fence an already-running external delete; lease expiry alone must never reopen a deleting guard.
- Source inventory identified the required integration points: upload admission and lease transitions; file-reader admission/stream lifecycle; durable parser-hold create/activate/finalize/source-open; file and account-prefix cleanup enqueue/barrier; and cleanup outbox claim/retry/completion. Existing User → Workspace serialization must be preserved, with guard acquisition after those locks and before lifecycle rows.
- Current cleanup has a check-then-delete window: reader/upload/compensation checks occur in a barrier session that closes before external storage deletion. Outbox lease-token fencing protects database completion writes but does not stop a stale worker from continuing external I/O.
- **Implementation status:** source audit and architecture refinement only. No shared guard model/table, service API, migration, runtime wiring, or concurrency tests have been committed. No tests are claimed as executed. PR #832 remains Open + Draft + Unmerged.
- **Acceptance gates:** implement all admission and cleanup paths cohesively on PR #832; verify full Alembic revision graph; test independent PostgreSQL sessions for upload-vs-prefix cleanup, reader/hold-vs-file cleanup, source-open-vs-cleanup, worker crash/reclaim, multiple workers, lock ordering, and stale-worker fencing. External delete recovery requires backend-enforced conditional/versioned deletion or a durable blocked/reconciliation state.
- No production migration, deployment, release activation, customer data, production credentials, or paid CI was used. Do not merge until exact-head CI/CodeQL and all repository acceptance rules pass.
- This is a separate task (CHAT-012), not the older G2-B / CHAT-011 branch. Do not combine their branch histories or duplicate their work.


## 10. تحديث تحقق حي — 31 ديسمبر 2026

هذا القسم يضيف حالة GitHub الحية إلى خطة 23 ديسمبر دون إعادة كتابة السجل التاريخي أو الادعاء بأن الوثائق تثبت التشغيل.

### CHAT — CHAT-012
- AI Chat App `main` كما ظهر في `base_sha` لطلبات #832 و#868: `5f39daa248275c3cad19778c3c7f47f8447a652e`.
- PR #832 HEAD `66804cc3e9e9228d5184a569fa3a2e005db4dec1`: Open + Draft + Unmerged. CI `52879305756` وCodeQL `52879305692` نتيجتهما `action_required` ولا توجد Jobs؛ نجاح SHA أقدم لا يثبت هذا الرأس.
- PR #868 HEAD `50746325c0a018b84d2f1f36d6a534c1c0a4828f`: Open + Draft + Unmerged. CI `52879286353` وCodeQL `52879286332` نتيجتهما `action_required` ولا توجد Jobs؛ نجاح SHA أقدم لا يثبت هذا الرأس.
- إعادة فحص المصدر على main أثبتت استمرار مسارين غير آمنين: reclaim لعملية outbox من `running` بعد 15 دقيقة دون إثبات انتهاء provider I/O، وتجديد Workspace-only Reader Lease دون إعادة التحقق من عضوية Workspace. أضيفت أدلة المصدر ومتطلبات الإصلاح إلى PR #868؛ لم يُنفذ إصلاح runtime أو migration أو اختبار سباق فعلي في هذه المتابعة.
- تدقيق Preview إضافي: قراءة artifact بلا reader lease؛ نشر artifact بلا durable admission قبل provider I/O وبلا ACL recheck بعده قبل التسجيل؛ expiry يتخطى cleanup intent للصفوف legacy ذات `storage_profile_id=NULL` مع إبقاء الصف `expired`. تم تصحيح السجل: publisher الحالي يلتقط `storage_profile_id` وoperation-scoped binding فعلياً؛ هذا الجزء ليس فجوة حالية. التفاصيل في PR #868 comments `8241396176` و`8241400771`.
- تبقى بوابة التنفيذ هي إثبات ترتيب User → Workspace → StorageResourceGuard(s) → lifecycle rows على جميع المسارات، ثم اختبارات PostgreSQL متعددة الاتصالات المستقلة. لا تفعل parser أو workers أو storage guards جزئياً، ولا تعتبر `action_required` نجاحاً.

### CORE — CORE-004 / Mock Gateway
- A Core PR #20 مدمج عند `b54d77d08fade2a3f64cba562e49c91ecb4fff8d` من HEAD `cadf9222d894dfe0b3a3510c1272c997c207bf42`.
- وظائف TypeScript Mock Gateway وPython Gateway Parity وCodeQL اكتملت بنجاح على الرأس نفسه؛ جميع خطوات الوظائف التي فُحصت ناجحة.
- التغيير يرفض عناصر capability/model الفارغة ويمنع JSON constants غير القياسية NaN/Infinity في كلا التنفيذين. يظل CORE Gateway mock-only؛ لم تنفذ مصادقة خدمة أو توقيع grant أو registry enforcement أو تكامل مزود أو تفعيل runtime.
- CORE-004 تبقى In Progress حتى فرض `agent_profile` و`permission_level` و`resource_scope` و`approval` في registry مع اختبارات سلبية. لا T2/T3 أو MCP.

### GOV
- لا توجد PRs أو Issues مفتوحة في مستودع الحوكمة وقت الفحص؛ هذا التحديث نفسه يُدار عبر PR واحد غير متداخل وتظل قواعد main وCI واجبة.
