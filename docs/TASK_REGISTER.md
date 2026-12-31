> **قرارا إلغاء نهائيان — 2026-12-05 (DEC-018 وDEC-019):** أُلغي المشروع التعليمي وERP نهائياً. جميع مهام LUM وERP المفتوحة أو المؤجلة أو الجاهزة أو الجارية أو المقترحة مصنفة Cancelled / Superseded by user decision؛ الحزم المرحلية غير المكتملة S1/LUM وS3/ERP وS5 العابرة للمنتجات ملغاة كذلك؛ المهام المكتملة تبقى أدلة تاريخية فقط. لا مشروع مستقل نشط أو مسار أو مرحلة أو تبعية أو مالك تكامل أو جهة موافقة لأي منهما. لا تعديل أو حذف للمستودعين أو بياناتهما أو سجلاتهما، ولا نقل لأي مهمة إلى CHAT أو CORE أو GOV. كل ظهور لاحق في هذا السجل تاريخي/أرشيفي فقط. المسارات النشطة: CHAT وCORE وGOV. المرجع: DEC-018 وDEC-019 وسجل القرارات.

---

# سجل المهام الموحد

يُستخدم هذا السجل لمنع فقدان العمل أو تكراره أو تنفيذه في المستودع الخطأ. تحديث الحالة يتطلب دليلاً. «Done» لا تعني أن المهمة خُطط لها أو وُثقت فقط.

هذا السجل يتابع الأعمال النشطة للمسارات الثلاثة فقط: CHAT وCORE وGOV. خطة الخمسين/الخمس مراحل تاريخية ومتوقفة؛ لا تُنشأ مهام LUM جديدة ولا تُستأنف أي متابعة للمشروع الملغى.

## مصالحة سجل تدقيق AI Chat App

راجع [مصالحة جولات التدقيق 1–263](AI_CHAT_APP_AUDIT_ROUNDS_001_263_RECONCILIATION.md) لخريطة المصادر والجولات المعروفة والفجوات التاريخية. هذه المصالحة خاصة بـ AI Chat App؛ لا تعني اكتمال كل الجولات أو اعتماد كل Findings كعيوب حالية.

## قاموس الحالات

- **Done:** اكتملت وفق معيار القبول وبالدليل المحدد.
- **Verified:** تم التحقق من النتيجة، وقد يتبقى إجراء اعتماد أو دمج.
- **Ready:** جاهزة للتنفيذ عند بلوغ المرحلة المناسبة واكتمال التبعيات.
- **In Progress:** يجري تنفيذها.
- **Blocked:** لا يمكن المتابعة حتى إزالة عائق محدد.
- **Deferred:** مؤجلة بقرار.
- **Proposed:** اقتراح لم يعتمد كعمل نشط.
- **Review:** تنتظر مراجعة.
- **Rejected:** ألغيت مع سبب مسجل.
- **Superseded:** استُبدلت بقرار أحدث؛ تبقى محفوظة للتاريخ ولا تُنفذ.

## سجل المهام
| CHAT-SEC-001 | AI Chat App/Security | توحيد نتائج المراجعات الأمنية والهندسية للجولات 233–256 ومنع تكرار findings | Done | P1 | `docs/AI_CHAT_APP_SECURITY_ENGINEERING_AUDIT_REGISTER_AR.md`؛ سجل موحد بمعرفات ثابتة وحدود المراجعة؛ التوثيق لا يعني إصلاح الثغرات أو تشغيل الاختبارات |
| ID | المسار | المهمة | الحالة | الأولوية | التبعية/معيار القبول |
|---|---|---|---|---|---|
| GOV-001 | Governance | اعتماد المرجع الرئيسي التاريخي ذي المراحل الخمس | Done — historical only | P0 | اعتماد تاريخي استُبدل نطاقه وخطته بموجب DEC-018 وDEC-019؛ مرجع v1.6 ونسخ v1.7 لا يحددان النطاق أو التنفيذ الحالي. المرجع النشط هو وثيقة النطاق الثلاثي وفهرس الخطة الحاليان. |
| GOV-002 | Governance | جرد وثائق المشاريع وحفظ نسخ مؤرخة قابلة للتتبع | Done | P0 | 171 ملفاً محفوظاً ومطابقاً 171/171 على Git Blob؛ 150 من main و21 من PRs غير المدمجة |
| GOV-003 | Governance | بناء سجل التعارضات وسياسة أولوية المصدر | Done | P0 | `CONFLICTS_AND_RECONCILIATION.md` يبين الاختلافات المفتوحة وحدود الحسم |
| GOV-004 | Governance | مزامنة الفهرس والحالة عند كل دفعة كبيرة أو تغير معماري | Ready | P1 | تحديث Snapshot جديد وSHA ودليل المصدر؛ لا تعديل اللقطات القديمة |
| GOV-005 | Governance | مراجعة نقاشات Issues/PR comments كاملة عند الحاجة إلى قرار تاريخي | Proposed | P2 | حفظ الروابط والملخصات؛ لا تُنسخ التعليقات الشخصية عشوائياً |
| GOV-006 | Governance | اعتماد الميثاق الهندسي المشترك كمرجع واحد مع إبقاء ملاحق المشاريع | Done | P1 | `docs/UNIFIED_ENGINEERING_STANDARDS.md` يضم الأقسام المشتركة المتطابقة؛ الملاحق المحلية محفوظة في كل منتج |
| GOV-007 | Governance | دمج التفاصيل المعمارية الفريدة من نسخة Library v0.11 في المرجع المركزي ومنع ازدواج المصدر | Done | P1 | المحتوى الفريد مدمج في المرجع المركزي؛ نسخة Library v0.11 لقطة تاريخية وليست مصدراً موازياً |
| GOV-008 | Governance | توثيق إلغاء المشروع التعليمي وERP نهائياً ومصالحة النطاق والقرارات | In Progress | P0 | DEC-018 وDEC-019 وDEC-020؛ PR #11 حدّث المرجع الحاكم وسجل القرارات والمهام. القبول بعد مراجعة المالك، إكمال الفهرس/README التابع، وتوثيق كل ظهور تاريخي فقط. لا يُشترط مراقب مستقل أو مراجعة مستقلة؛ تبقى فحوص CI وقواعد حماية GitHub والضوابط الأمنية واجبة ولا يجوز تجاوزها. لا تعديل على مستودعي المشروعين الملغيين |
| GOV-009 | Governance | إعادة تأسيس خطة تنفيذ للمسارات الثلاثة بعد جرد CHAT وCORE وGOV | In Progress | P0 | `ACTIVE_THREE_WORKSTREAM_EXECUTION_PLAN_2026-12-23.md` يوثق خطوط الأساس الحية، حالة CHAT/CORE/GOV، التبعيات وبوابات القبول والتسلسل. لا تحويل آلي إلى 40/30 مهمة ولا نقل مهام LUM أو ERP. تبقى البنود المقيدة/المحظورة كما هي حتى رفع توجيه المالك المحدد؛ لا تشغيل مدفوع أو تجاوز لقواعد الحماية |
| CHAT-001 | AI Chat App/Docs | مصالحة خارطتي A–G وH–T مع main والـPRs/Issues | Done | P1 | PR #717 مدمج عند `17c9868fc17a37a1743c4a49cdb378d93160650c`؛ CI #43952642164 (Backend/Frontend/SDK/Preview Builder/Production Compose) وCodeQL #43952642232 نجحا على HEAD `d5ccb16` |
| CHAT-002 | AI Chat App | تفكيك العمل المتبقي في PR #665 إلى PRs صغيرة | In Progress | P1 | PR #665 ما زال Open/Draft/Unmerged عند HEAD `4792285440511833b66e1045bc235143a5a302a5` (461 commits/70 files)، والمقارنة مع AI Chat main الحالي `26976f74b73b3f3f4ab3dd7001e945ff85d85b78` هي 460 ahead / 93 behind و`mergeable=false`. CI #41247792816 وCodeQL #41247792783 نجحا على exact head التاريخي، لكنهما لا يثبتان التوافق مع main الحالي؛ استخرج التغييرات المفيدة إلى PRs صغيرة محدثة ولا تدمج الكتلة. |
| CHAT-003 | AI Chat App/Docs | حسم PR #671 القديم دون فقد أرشيفه | Done | P2 | PR #671 مغلق دون Merge بتاريخ 16 نوفمبر؛ ملفاه محفوظان في Snapshot المركزي، والسبب Base قديم وحالة تشغيل متقادمة |
| CHAT-004 | AI Chat App/Docs | مصالحة سجل تفكيك PR #665 بعد دمج #714/#715 | Done | P1 | PR #716 مدمج عند `7a3289ca43070bc8fdff925dbe98fcbbbbade3df`؛ CI #43933542371 وCodeQL #43933542202 نجحا على HEAD `beb9d79` |
| CHAT-005 | AI Chat App/UX | معالجة واجهة المحادثة وبقايا استقرار Issue #683 | In Progress | P0 | PR #687 مدمج ويعالج pseudo-tool-call وسلامة retry؛ تبقى sidebar/actions/composer/mobile/RTL وسبب provider failures وقبولها اليدوي؛ لا تكرر #664/#676 |
| CHAT-006 | AI Chat App/SRE | التحقق التشغيلي من QueuePool بعد تحرير الاتصالات | In Progress | P1 | PR #664 مدمج `0fd0f7c`; PR #676 مدمج `35b1d3b`; Issue #674 ما زالت تتطلب Stage telemetry وتحديد مصدر ضغط pool؛ لا تغيّر سعة Render/Supabase عشوائياً |
| CHAT-007 | AI Chat App/Security | تطبيق صلاحية Workspace RBAC على كل عمليات المهام المجدولة | Done | P1 | PR #723 مدمج عند `6645b0502daa6922040ee4c6bb5c281ed59ef366` من head `642edc74e08960ed5bf5c01fcf8313275c496ad0`؛ CI #43977627635 وCodeQL #43977627473 نجحا؛ Issue #718 مغلقة؛ صلاحية `scheduled_tasks.manage` تُطبق على مهام المالك فقط مع إعادة تحقق في العامل الخلفي ومنع استدعاء AI بعد سحب الصلاحية. |
| CHAT-008 | AI Chat App/Security | تقييد خوادم MCP العامة بالمستخدمين المخولين | Done | P1 | PR #721 مدمج عند `59ea8043b51c1abedf80906c999cc4e64fa251d9` من head `45cfab0`؛ CI #43972899224 وCodeQL #43972899294 نجحا؛ Issue #719 مغلقة؛ لا خادم MCP جرى تفعيله أو إعادة ضبطه. |
| CHAT-009 | AI Chat App/Security | إعادة تحقق ACL داخل أدوات ملفات المشاريع للوكيل | Done | P1 | PR #722 مدمج عند `25a9958efd48de06b96157d47d0e6304d1c71878` من head `5ae8595a05dc411901ec0e9a53b4a5670183c624`؛ CI #43974707209 وCodeQL #43974707148 نجحا؛ Issue #720 مغلقة؛ viewer/revocation أثناء upload مغطاة بالاختبارات. |
| CHAT-010 | AI Chat App/Security | حسم تحويل ملفات المشروع إلى ملفات Workspace عند حذف المشروع | Done | P1 | Issue #724 أُغلقت في 2026-11-29 بعد التحقق من سياسة Retain privately على main. التنفيذ المدمج ضمن PR #733 عند `c385bee67a8a3596221a8592621a67bab630be23`؛ اختبار `test_project_delete_keeps_attachments_private_and_out_of_workspace_rag` يثبت بقاء وصول المالك الأصلي ومنع عضو Workspace آخر من listing/download/workspace RAG. CI #45107684760 وCodeQL #45107684742 على merge commit نجحا؛ لا تغييرات إنتاجية أو على بيانات/تخزين حقيقي. |
| ERP-001 | ERP/Docs | مزامنة README وContinuity وGovernance مع main وStage25C | Done — historical only | P1 | PR #13 مدمج، ثم PR #14 التوثيقي مدمج عند `577c105d81bd7b7c926965c0ed7c94379c1cb695`؛ تمت مزامنة README وسجل الاستمرارية مع ERP main الحالي. لم يتغير كود Flask أو SQLite v8 أو إعداد تعدد الشركات. كل الإشارات إلى Stage25C وERP-002 وتهيئة تعدد الشركات في هذه الصف تاريخية فقط؛ لا استكمال أو تفعيل أو متابعة بعد DEC-019.|
| ERP-002 | ERP | [تاريخي — ملغى] تنفيذ Stage25C على نسخة SQLite v8 محلية مستعادة | Cancelled — DEC-019 | P1 | [وصف تاريخي لمهمة أُلغيت نهائياً بموجب DEC-019 بتاريخ 2026-12-05] كان هذا هو نطاق المهمة المقترح قبل الإلغاء؛ يُحفظ الاسم والوصف للتدقيق فقط. لا ينشأ عنه استئناف أو تنفيذ أو استعادة أو نقل أو متابعة. |
| ERP-003 | ERP | [تاريخي — ملغى] تجربة PostgreSQL control plane/ETL على قاعدة disposable | Cancelled — DEC-019 | P1 | [وصف تاريخي لمهمة أُلغيت نهائياً بموجب DEC-019 بتاريخ 2026-12-05] كان هذا هو نطاق المهمة المقترح قبل الإلغاء؛ يُحفظ الاسم والوصف للتدقيق فقط. لا ينشأ عنه استئناف أو تنفيذ أو استعادة أو نقل أو متابعة. |
| ERP-004 | ERP/Security | [تاريخي — ملغى] إبقاء multi-company مغلقاً حتى اكتمال اختبارات العزل | Cancelled — DEC-019 | P0 | [وصف تاريخي لمهمة أُلغيت نهائياً بموجب DEC-019 بتاريخ 2026-12-05] كان هذا هو نطاق المهمة المقترح قبل الإلغاء؛ يُحفظ الاسم والوصف للتدقيق فقط. لا ينشأ عنه استئناف أو تنفيذ أو استعادة أو نقل أو متابعة. |
| ERP-005 | ERP/Security | [تاريخي — ملغى] استكمال عقد سياق الشركة الموقّع في معاملة PostgreSQL المجمّعة واختبارات cleanup/rollback/pool reuse | Cancelled — DEC-019 | P1 | [وصف تاريخي لمهمة أُلغيت نهائياً بموجب DEC-019 بتاريخ 2026-12-05] كان هذا هو نطاق المهمة المقترح قبل الإلغاء؛ يُحفظ الاسم والوصف للتدقيق فقط. لا ينشأ عنه استئناف أو تنفيذ أو استعادة أو نقل أو متابعة. |
| CORE-001 | AI Core | جرد قدرات الذكاء الاصطناعي في المسارات النشطة | In Progress | P1 | تحديث خط الأساس في 2026-12-23: AI Chat App `main` عند `018720d457f7391348d3fa341c01114cce7a11e3`، وA Core `main` عند `cc4ac50df775a036491639f1d42024b333cc785a`. فُحصت على رأس AI Chat App ملفات `projects.py` و`test_project_members.py` و`project_memories.py` و`test_project_memories_access.py` و`security.py` و`validators.py` و`test_projects.py` و`rag.py` و`embeddings.py`. الأدلة المصدرية تؤكد وجود ضوابط عضوية/صلاحيات المشروع، ذاكرة مشروع محكومة بـ`can_read_project` و`can_edit_project`، وفهرسة RAG بمقاطع 1400/تداخل 200 وتجهيز embeddings قبل الاستبدال الذري للفهرس. اختبارات ProjectMember تتضمن جلسات PostgreSQL مستقلة وتزامن mutations؛ لم تُشغّل الاختبارات في هذه المتابعة، ولا يُستنتج نجاح runtime أو CI من وجود ملفات الاختبار. المتبقي: تتبع جميع المستهلكين/المسارات والاختبارات إلى أدلة على `main`، تدقيق ACL عند revoke وRAG retrieval/index lifecycle، وربط كل قدرة بمالك وعقد واختبارات. مواد Lumen/ERP تاريخية/ملغاة ولا تدخل في الجرد أو reuse. لا تعديل على AI Chat App أو A Core؛ هذا تحديث توثيقي في Governance فقط. |
| CHAT-011 | AI Chat App/Security | G2-B: Project-scoped FileAttachment ACL وReader Lease Recovery/Fencing وcleanup race | In Progress — Unvalidated | P0 | التفويض الأساسي في Issue #845؛ الفرع الوحيد `fix/g2b-project-attachment-reader-acl-20261223` عند HEAD `a5b1164a24b0a62ccfa2535f2f38f275291f58a7` (107 ahead / 0 behind main `018720d457f7391348d3fa341c01114cce7a11e3`). ACL/Reader Lease/RAG revalidation موثقة في الأقسام 11–13. تدقيق storage-profile والـpreview lifecycle في الأقسام 14 و16: `PublishedPreview` لا يلتقط profile قبل الرفع؛ `put_bytes/get_bytes/delete_file` تعتمد إعدادات mutable؛ عامل outbox يقوم check-then-use ولا يحذف على backend القديم بعد rotation؛ `serve_preview_artifact` بلا read lease ينسق مع cleanup؛ expiration/supersession يتجاوزان legacy rows بلا `storage_profile_id` بصمت وقد يثبتان الحالة بلا cleanup intent، بخلاف manual/project delete اللذين يفشلان مغلقاً. المطلوب immutable profile-bound adapter للرفع/القراءة/الحذف، preview read lease/fencing، وdurable reconciliation hold للـlegacy rows، مع deterministic concurrency/config-rotation tests. Issue #845 comment 8012251646 هو evidence الأخير. Dependabot #854–#861 و#863 محجوبة بفشل pip-audit بسبب Pillow 13.0.0 / CVE-2026-137940؛ #862 بسبب Ruff 0.17.7 مقابل 0.17.8. لا compile/Ruff/pytest/PostgreSQL/Alembic/CI على exact HEAD؛ migrations 0092/0093 authored وغير مطبقة. لا deployment أو paid runner؛ لا merge قبل validation. PR #832 يبقى Open/Draft/Unmerged وفق توجيه المالك؛ TPM/HSM/KMS خارج النطاق. |
| CHAT-012 | AI Chat App/Security | توحيد PostgreSQL storage-resource guards بين Upload/Reader/Parser Hold/Cleanup | In Progress — Global Lock Proof Pending | P0 | PR #868: https://github.com/HVA09/ai-chat-app/pull/868؛ HEAD الحالي `b11945b3c98508f82e4ef41d2d6784540f2cbaae` على `security/chat012-postgres-storage-resource-guards-20261229`؛ Open/Draft/Unmerged. الرأس السابق `afa88aaa3c346ca48524d23aa00addb5e2e370fd` اجتاز CI `53053393547` وجميع وظائفه الخمس، واجتاز CodeQL `53053393414` (Python وJavaScript/TypeScript). الرأس الحالي `b11945b3c98508f82e4ef41d2d6784540f2cbaae` اجتاز CI `53055729956` (كل الوظائف الخمس) وCodeQL `53055729977` (Python وJavaScript/TypeScript) على HEAD نفسه؛ هذه فحوصات توثيق/بناء ولا تثبت سلامة التزامن. أضيف إلى وثيقة PR #868 تحليل source-level جديد لمسار upload compensation مقابل account deletion: التعويض يقفل UploadLease ثم يطلب User عبر `enqueue_upload_cleanup_intent()`، بينما حذف الحساب الذاتي والإداري يقفل User أولاً ثم يؤدي FK `UploadLease.user_id ON DELETE SET NULL` إلى تحديث صف UploadLease؛ هذه دورة انتظار مرشحة، لم تُعد إنتاجها بعد في PostgreSQL، واختبار جلستين مستقلتين مع SQLSTATE `40P01` ما زال Test Gap. تمت مراجعة migrations مباشرة: `0083_upload_leases.py` ينشئ FK `UploadLease.user_id → users.id ON DELETE SET NULL`، و`0084_upload_cleanup_intents.py` ينشئ FK `UploadCleanupIntent.user_id → users.id ON DELETE SET NULL` و`lease_id → UploadLease.id ON DELETE SET NULL`. نموذج User لا يعرّف ORM relationships لهذين الجدولين، ولذلك يجب رصد إجراءات FK الفعلية في PostgreSQL؛ ترتيب إنشاء الجداول لا يثبت ترتيب تنفيذ triggers. الاختبار المطلوب يجب أن يستخدم مسارات الحذف الفعلية (self-service وadmin)، مع جلسة ثالثة للتحقق من الحالة الذرية بعد rollback، وعدم افتراض الضحية أو ترتيب FK.كما أضيفت حافة finalization: `record_upload_cleanup_attempt()` تحدّث UploadCleanupIntent ثم `mark_upload_lease_cleaned()` تحدّث UploadLease (Intent → Lease)؛ حذف User يطلق FK SET NULL على الجدولين، لكن ترتيب trigger بينهما غير مثبت، لذا هذا توسيع لمخطط الأقفال واختبار FK-order وليس deadlock finding ثانياً. مراجعة callers على main وجدت أن `queue_upload_lease()` و`claim_upload_lease()` و`heartbeat_upload_lease()` و`finalize_upload_lease()` ليس لها production callers؛ تظهر فقط كتعريفات واستخدامات اختبارية. مسار main الفعلي هو direct ingress/compensation، وهذا يؤكد حد تنفيذ worker/parser السابق ولا ينشئ اكتشافاً مكرراً. الترتيب المعتمد: User → Workspace (عند الاقتضاء) → StorageResourceGuard(s; deterministic order) → lifecycle rows؛ لا يوجد برهان كامل لمخطط انتظار عالمي لا دوري يشمل FK/cascade وbulk DML وحدود المعاملات. تظل فجوات stale cleanup worker، Reader Lease renewal، Preview read/publish/cleanup، parser source-open، Assistant link writers، upload admission/compensation/outbox/archive/FK-cascade ضمن نطاق الإثبات الموحد. هذه نتائج source audit وليست سباقات معاد إنتاجها؛ لا اختبار PostgreSQL جديد نُفذ، ولا Runtime أو Migration أو إعداد إنتاجي أو provider behavior تغير. المطلوب: إثبات interleavings على PostgreSQL متعدد الاتصالات المستقلة ورصد `pg_blocking_pids()`, `pg_locks`, وSQLSTATE `40P01`، ثم استكمال global lock/wait-for graph؛ لا guard schema أو migration أو runtime wiring قبل اكتمال البرهان. لا تعاد عملية deleting إلى pending بانتهاء lease فقط؛ unknown provider I/O يبقى quarantined حتى إثبات إنهاء العامل أو conditional/versioned delete. |
| CORE-002 | AI Core | تحديد نموذج وRuntime مفتوح الأوزان ومتطلبات الموارد | Proposed | P2 | يعتمد على CORE-001 ومتطلبات الخصوصية والتكلفة والأجهزة |
| CORE-003 | AI Core/Architecture | تحديد حالات الاستخدام ومتطلبات الوكلاء المتخصصين | Blocked | P1 | **محظورة مؤقتاً — مانع نطاق/متطلبات:** الحالة `Blocked` تعكس توقف المهمة مؤقتاً، ولا تعني إلغاءها أو اكتمالها. لا توجد متطلبات أو معايير قبول نشطة مستقلة مثبتة لهذه المهمة؛ يبقى الحظر قائماً لعدم صدور قرار صريح من مالك المشروع يحدد النطاق والمتطلبات ومعايير القبول. يُرفع الحظر فقط بعد صدور ذلك القرار وتحديث سجل المهمة ومعايير قبولها قبل بدء التنفيذ. لا تُستنتج تخصصات أو عقود أدوات أو اختبارات من `AI_CORE_SPECIALIZED_AGENT_REQUIREMENTS.md` لأنها وثيقة تصميم تاريخية غير نافذة، ولا تُعدّل الحالة إلى Done أو تُنشأ متطلبات بديلة دون ذلك القرار.
| CORE-004 | AI Core/Security | إعداد مصفوفة أدوات وصلاحيات الوكلاء المتخصصين | In Progress | P1 | `AI_CORE_AGENT_TOOL_MATRIX.md` يربط تسع أدوات Built-in فعلية في AI Chat App بالتخصصات ويصف القيود والثقة ونطاقات ACL؛ ما زال ينقص registry enforcement لـ`agent_profile`/`permission_level`/`resource_scope`/`approval`، وأدوات Linux/network/cloud/security غير موجودة في registry الحالي. PR #20 مدمج عند `b54d77d08fade2a3f64cba562e49c91ecb4fff8d`؛ أضاف رفض عناصر capability/model الفارغة ورفض NaN/Infinity في JSON عبر TypeScript/Python، مع نجاح TypeScript وPython Gateway وCodeQL على HEAD `cadf9222d894dfe0b3a3510c1272c997c207bf42`. هذا تحسين لعقد Mock Gateway واختباراته فقط، ولا ينفذ registry enforcement أو مصادقة/توقيع grants ولا يجيز T2/T3 أو MCP أو runtime حقيقياً. لا تفعيل حتى اكتمال تصميم enforcement والاختبارات. |
| CORE-005 | AI Core/Knowledge | جرد وإعادة استخدام RAG والذاكرة ودورة حياة المعرفة | In Progress | P1 | `AI_CORE_CAPABILITY_INVENTORY.md` يوثق chunking 1400/200 و768-dim embeddings وatomic per-file reindex وRAG ACL وUserMemory/ProjectMemory. سياسة خصوصية مرفقات المشروع حُسمت في Issue #724 وأُغلقت؛ التنفيذ المدمج في PR #733 عند `c385bee67a8a3596221a8592621a67bab630be23`، مع اختبار عزل workspace RAG على main. تبقى مراجعة بقية قدرات المعرفة والـRAG والاختبارات على رؤوس main الحالية؛ لا تبنِ vector store أو memory DB موازية. |
| CORE-006 | AI Core/Evaluation | تأسيس Benchmark قابل لإعادة الإنتاج لوكلاء التخصص وRAG والاستشهادات | In Progress | P1 | [مرجع تاريخي غير نافذ: S4-09]؛ inventory راجع candidate PR #665: RAG 20Q/100 docs و37 specialist tasks وcitation-ID checker؛ كلها غير مدمجة على main. CI #41247792816 وCodeQL #41247792783 نجحا على exact PR head `4792285440511833b66e1045bc235143a5a302a5`، لكن الفرع 460 ahead / 93 behind main `26976f74b73b3f3f4ab3dd7001e945ff85d85b78` و`mergeable=false`؛ لذلك لا يثبتان التوافق مع main الحالي. لا live baseline؛ `--validate-only` يتحقق من fixture ولا يحسب أداء retrieval. يلزم PR مستقل محدث، rubric/data review، fresh offline CI/CodeQL، baseline حي بموافقة صريحة، semantic grounding وcritical safety review. |
| CORE-007 | AI Core/Architecture | تصميم عقد Model Gateway وسجل النماذج والمزودين | In Progress | P1 | [مرجع تاريخي غير نافذ: S4-04]؛ `AI_CORE_MODEL_GATEWAY_DESIGN.md` يوثق provider factory الحالية في AI Chat App، model aliases/capabilities، consumer identity/scopes، request/stream contracts، timeouts/fallback، unpriced usage وprivacy tests. لا خدمة أو endpoint منفذ ولا نموذج محدد؛ لا يعتمد pilot على أي حزمة S5 ملغاة أو خطة مؤرشفة؛ يتطلب إغلاق CORE-001 النشط ووجود contract tests. |
| ECO-001 | Unified Ecosystem | وضع عقود API وإصداراتها للمسارات النشطة | In Progress | P1 | العقد النشط الوحيد الجاري تقييمه هو `AIC-DEV-CHAT-001` لـDeveloper API v1؛ عقود LUM وERP تاريخية/ملغاة ولا تمثل واجهة أو تكاملاً مستقبلياً. المتبقي schemas وconsumer/provider negative tests وstaging داخل نطاق AI Chat App فقط. |
| ECO-002 | Unified Ecosystem | تصميم هوية/تفويض مشترك عند الحاجة للمسارات النشطة | In Progress | P2 | أي تصميم مستقبلي يقتصر على AI Chat Developer API؛ لا توجد هوية أو عقود أو صلاحيات مرتبطة بـLumen أو ERP الملغيين. لا SSO أو issuer أو tokens أو keys منفذة؛ يلزم قرار مالك AI Chat App ومراجعة أمنية قبل أي تفعيل. |
| ECO-003 | Unified Ecosystem | توثيق ملكية المنتجات ومصادر الحقيقة وحدود الواجهات | Done | P1 | `docs/PRODUCT_OWNERSHIP_AND_INTERFACE_CATALOG.md` يحدد المستودع والمالك ومصدر البيانات والحدود وعقود التكامل المرشحة؛ لا يعني تنفيذ API أو هوية موحدة |
| ECO-004 | Unified Ecosystem/Privacy | تصميم تصنيف البيانات وتدفقها والاحتفاظ والحذف | In Progress | P1 | `DATA_CLASSIFICATION_AND_RETENTION_DESIGN.md` يراجع بيانات AI Chat App فقط؛ لا تصنيف أو احتفاظ أو مشاركة لبيانات Lumen/ERP الملغيين. لا classification engine أو retention enforcement مطبق؛ يلزم اعتماد مالك AI Chat App فقط. |
| ECO-005 | Unified Ecosystem/Security | تعريف نموذج التفويض RBAC/ABAC ونطاق الموارد داخل AI Chat App | In Progress | P1 | يقتصر أي نموذج نشط على AI Chat Workspace/Project؛ لا أدوار أو موارد أو PEP أو موافقات تخص Lumen أو ERP الملغيين. لا policy engine أو SSO أو global admin role منفذ؛ يلزم اعتماد مالك AI Chat App واختبارات cross-workspace قبل enforcement. |
| INNO-001 | Innovation | المختبرات والمحاكيات وInnovation Studio وأدوات البناء | Deferred | P3 | مؤجل؛ لا يبدأ قبل استقرار CHAT/CORE/GOV وصدور قرار بدء مستقل جديد. لا يرتبط بالمراحل الخمس التاريخية الملغاة |

## قاعدة التنفيذ

لا توجد خطة خمس مراحل نشطة. تُدار الأعمال الحالية وفق سجل المسارات الثلاثة CHAT وCORE وGOV وتبعياتها الفعلية؛ لا تُنشأ مهام LUM جديدة ولا تُستأنف مهام المشروع الملغى، ولا تنتقل أي مهمة إلى Done دون دليل قبول.


قبل بدء مهمة: افحص مستودعها وPRs ذات الصلة، وتأكد أنها لا تُنفذ بالفعل في فرع آخر. بعد العمل حدّث الصف بمعرف Commit/PR، والاختبارات، وما بقي. لا تنقل المهام بين المستودعات؛ إذا لزم تعاون مشترك فأنشئ مهمة تنسيق GOV/ECO مع روابط المهام التابعة.


## لقطات التنسيق التاريخية السابقة لقراري DEC-018 وDEC-019

كل نقاط التنسيق والتقارير المؤرخة أدناه لقطات تاريخية غير نافذة. أي حالة قديمة لمهام LUM أو PRs التابعة استُبدلت بقرار الإلغاء النهائي في 2026-12-05؛ لا يُستأنف أي عمل ولا تُستخدم هذه اللقطات كتعليمات تشغيل.

## نقطة تنسيق موحدة — 17 نوفمبر 2026

- **[لقطة تاريخية ملغاة بموجب DEC-018]** حالة المشروع التعليمي وPRs #154/#165 ورؤوسه وCI المسجلة في 17 نوفمبر؛ جميع المتابعات غير المكتملة أُلغيت في 2026-12-05.
- **AI Chat App:** `main` عند `6645b0502daa6922040ee4c6bb5c281ed59ef366`. PR #725 وIssue #724 مفتوحان؛ CI #43990553917 وCodeQL #43990553931 نجحا على HEAD `f75ceefe790538b96be071c4c86b4e072f25e626`، لكن PR ما زال Draft ويتطلب مراجعة واعتماد مالك المنتج لسياسة Retain privately. PR #665 لا يُدمج ككتلة؛ 460 ahead / 77 behind و`mergeable=false`.
- **ERP:** `main` عند `7bb01d23328a68aae67c659fd6c32b6db033637d`، وCI #43949986840 نجح على هذا الرأس. PR #14 يحدّث SHA وتاريخ CI في README وسجل الاستمرارية فقط؛ بعد تصحيح التاريخ المرجعي، HEAD `0109d01248aa0674af9009820b3ba017c84aa3d4` وCI #44177977660 قيد التنفيذ؛ الـPR Open/Unmerged؛ لا يغيّر Flask/SQLite v8 أو إعداد تعدد الشركات. Stage25C لا يزال Blocked حتى توفر نسخة SQLite v8 فعلية مستعادة، وتبقى `TENANT_DATA_SCOPING_ENABLED=False`.
- **AI Core / Unified Ecosystem:** يستمر العمل في الجرد والعقود والتصميم فقط؛ لا خدمة نموذج أو SSO أو policy engine أو مفاتيح مشتركة منشورة.
- **حدود هذه الدورة:** لم تُشغّل اختبارات محلية أو على قواعد المستخدم، ولم يحدث نشر أو تغيير بيانات أو أسرار أو إعدادات تشغيل. سجلات كل منتج وPRs التابعة تبقى في مستودعاتها؛ هذا الملحق تنسيقي فقط.


## سجل تاريخي لتفويض الدمج الآلي — 17 نوفمبر 2026 (ملغى)

> **تنبيه حاكم:** التفويض الوارد في هذا السجل تاريخي وملغى، ولا يمنح حالياً أي صلاحية دمج تلقائي أو دائم. لا يُستخدم كتعليمات تشغيل أو أساس لاستدعاء الدمج.

وثّق هذا القسم قاعدة تشغيلية تاريخية كانت تقترح دمج طلب السحب تلقائياً عند اكتمال جميع الفحوص على **رأس PR نفسه** بنجاح، وعدم كونه Draft، ووجود قابلية دمج، وعدم وجود قرار منتج/أمن/بيانات أو موافقة بشرية معلقة، مع تمرير `expected_head_sha`. وكانت تمنع الدمج عند فشل/تعليق الفحوص أو التعارض أو غياب الفحوص المطلوبة، وتوضح أن نجاح CI وحده لا يعتمد قرارات المنتج أو المخاطر. **أُلغيت صلاحية هذا التفويض؛ أي دمج حالي يتطلب موافقة صريحة وحديثة من المستخدم بعد مراجعة PR وتعليمات المراقب والتحقق من جميع بوابات القبول والفحوص على الرأس النهائي. لا تنفذ أي عملية دمج استناداً إلى هذا السجل التاريخي.**

### دمجات مؤكدة
- ERP Global Pro PR #14 — دمج Squash، commit `577c105d81bd7b7c926965c0ed7c94379c1cb695`; توثيق فقط، لا تغييرات runtime أو قاعدة بيانات.
- Lumen PR #165 — دمج Squash، commit `5774c8575bf62a3894a0eb957b77745181ff71e1`; تحديث checkpoint توثيقي. فحوص PR الأربعة نجحت على head `e88646ab52340c5c65ff0f3a3a9a3818e7838867`.
- AI Chat App PRs #708, #706, #704, #703, #668, #548, #547, #545, #544, #425, #347, #188, #186 — دمج Squash بعد نجاح الفحوص على رؤوسها المحددة. لا تغييرات مباشرة على الإنتاج أو الأسرار.

### موانع الدمج المسجلة
- AI Chat App #707 و#705: فشل فحص frontend.
- AI Chat App #549: فشل frontend في إحدى محاولات الفحص الظاهرة.
- AI Chat App #185 و#164: GitHub رفض الدمج لوجود required status checks متوقعة لم تكتمل.
- AI Chat App #175 و#174 و#171 و#170 و#165: GitHub رفض الدمج بسبب تعارضات.
- AI Chat App #169: فشل backend.
- AI Chat App #725 و#665: Draft؛ #725 يحتاج قرار سياسة الاحتفاظ بملفات المشاريع، و#665 كبير/متباعد.
- [لقطة تاريخية ملغاة بموجب DEC-018] كانت طلبات المشروع التعليمي المفتوحة Draft/متعارضة وبوابات التكامل غير مكتملة؛ لا متابعة أو استئناف.
- Unified Ecosystem governance PR #2: لا توجد Check Runs على رأسه عند التحقق؛ لم يُدمج.

هذه القائمة سجل لهذه الدورة وليست تصريحاً بأن كل PR مفتوح في كل المستودعات قد جرى فحصه. بعد دمج دفعة من PRs، يجب انتظار/فحص CI على main قبل اعتبار سلسلة الدمج مستقرة.


## متابعة تنفيذ واصلاح فحوص PR — 17 نوفمبر 2026 (تحديث لاحق)

### نتائج مؤكدة بعد نقطة التنسيق السابقة
- **[سجل تاريخي ملغى بموجب DEC-018]** PR #165 كان توثيقياً مدمجاً، وPR #154 بقي Draft مع بوابات خارجية غير مكتملة؛ لا ينتج عن هذه اللقطة أي متابعة.
- **ERP PR #14:** تم دمجه فعلياً؛ merge commit `577c105d81bd7b7c926965c0ed7c94379c1cb695`. توثيق فقط.
- **AI Chat App PR #705:** تم دمجه فعلياً بعد نجاح جميع الفحوص الثمانية على HEAD `a73fdd9a400a6e0c8a28bacb56985ebace7fa9ea`; squash commit `2b58121c6dc7894c64fcd2ab9b5aa15cb4a2b42d`.
- **AI Chat App PR #707:** فشل frontend شُخّص من سجل GitHub Actions: Tailwind CSS v4 كان مستخدماً مباشرة كـPostCSS plugin بينما plugin انتقل إلى `@tailwindcss/postcss`. بدلاً من ترقية كبرى غير متوافقة مع إعداد PostCSS الحالي، عُدّل فرع PR إلى Tailwind `^3.4.19` للحفاظ على خط v3 المتوافق مع `postcss.config.js`. إصلاح commit: `363380c2242bd718d1734d709b7f0e6f29a79155`. CI وCodeQL أُطلقا على هذا الرأس وما زالا قيد التنفيذ وقت تسجيل هذه الملاحظة؛ **لم يتم الدمج بعد**.
- **AI Chat App PR #725:** كل الفحوص الثمانية نجحت على HEAD `f75ceefe790538b96be071c4c86b4e072f25e626`، لكنه Draft ويحتاج اعتماد مالك المنتج لسياسة Retain privately؛ لا دمج تلقائي قبل حسم هذا القرار.
- **AI Chat App PR #665:** ما زال Draft وفرعه متباعداً عن main؛ لا دمج كتلي.
- **Unified Ecosystem governance PR #2:** ما زال مفتوحاً ولا توجد Check Runs على الرأس `5cfb838719fba7b38a484d70ac9dcb25ee751b2e` عند التحقق؛ لا دمج.

### قاعدة اصلاح الفشل والتعارض
بموجب تفويض المستخدم المحدّث: عند فشل الفحص أو التعارض، شخّص السبب وأصلحه على فرع PR إن كان التغيير محصوراً ومنخفض المخاطر وقابلاً للتحقق؛ أعد الفحوص على الرأس الجديد؛ ادمج فقط بعد نجاح جميع الفحوص المطلوبة وقابلية الدمج وعدم وجود قرار منتج/بيانات/أمن أو موافقة مطلوبة. لا تُخفِ الفشل بإعادة تشغيل عمياء ولا تتجاوز checks. إذا كان الإصلاح يتطلب ترقية إطار كبرى أو تغييراً واسعاً أو قراراً غير محسوم، اتركه غير مدمج مع توثيق السبب.


## نقطة تنسيق موحدة — 18 نوفمبر 2026

هذه اللقطة تضيف الحالة الفعلية الأحدث فوق السجلات التاريخية السابقة ولا تعيد كتابة نقاط 17 نوفمبر.

- **AI Chat App — main:** تم دمج PR #707 (Tailwind v3.4.19) عند commit `2c5ce95be2df8c73f375fb3816a2adee3ba3d518`. بعد الدمج نجحت وظائف main: CI run #44186508017، CodeQL #44186508141، Publish backend image #44186507931، وProduction smoke #44186508189.
- **AI Chat App — PR #549 (Uvicorn):** أعاد Dependabot إنشاء/تحديث الفرع على main الحالي عبر dynamic run #44187107594 (Success). رأس PR الحالي `da11a33b077b3df2d58508a4ef9e76ef6c7cb298`، والفرع ahead 1 / behind 0. CodeQL #44187283906 نجح، وCI #44187283900 كان In Progress عند تسجيل هذه اللقطة؛ لا دمج قبل اكتماله ونجاحه على الرأس نفسه.
- **AI Chat App — PR #169 (bcrypt 5):** أُغلق دون دمج بعد فشل Backend (273 failed / 81 passed). السبب المؤكد هو عدم توافق bcrypt 5.0.0 مع كشف backend في Passlib 1.7.4؛ يستدعي الكشف اختباراً أطول من 72 بايت ويرفضه bcrypt 5.0.0. بقي قيد main `bcrypt>=4.0,<5` كما هو. لا يُعالج الأمر باقتطاع كلمات مرور المستخدمين؛ أي انتقال يتطلب ترقية/استبدال طبقة hashing واختبارات توافق وترحيل مخصصة.
- **[لقطة تاريخية ملغاة بموجب DEC-018]** كانت حالة المستودع وPR #154 وCI #43779761820 وبوابات Sandbox موثقة هنا؛ أُلغيت جميع الأعمال المفتوحة ولا تُستخدم هذه البيانات لتوجيه أي نشاط.
- **ERP Global Pro:** main عند `577c105d81bd7b7c926965c0ed7c94379c1cb695`. PR #14 مدمج توثيقياً فقط. [لقطة تاريخية قبل DEC-019] كان ERP-002 / Stage25C محجوباً؛ أُلغيت المهمة نهائياً ولا متابعة أو استعادة أو تفعيل.
- **AI Core / Unified Ecosystem:** العمل الحالي جرد وتصميم وعقود فقط. لا نموذج مفتوح الأوزان منشور، ولا SSO أو service identities أو policy engine أو مفاتيح مشتركة في الإنتاج. Governance PR #2 لا يزال مفتوحاً (head `8154aacb6e3c9ac7966e9319166af621d90dd390`)؛ لا توجد Check Runs على رأسه عند آخر تحقق، لذلك لا دمج حتى تُستوفى ضوابط المستودع.

نطاق التحقق: GitHub PR metadata وworkflow runs وقراءة الملفات فقط. لم تُنفذ تغييرات على بيانات تشغيلية أو أسرار أو إعدادات استضافة، ولم تُجرَ تجربة على قواعد بيانات المستخدم المحلية. تبقى بوابات كل منتج وقرارات مالكي البيانات نافذة.


## تحديث تنفيذ ودمج — 18 نوفمبر 2026 (دفعة ثانية)

- **AI Chat App PR #549 (Uvicorn):** تم تحديث الفرع القديم بواسطة Dependabot بعد أن كان متأخراً 180 commit؛ أصبح HEAD `da11a33b077b3df2d58508a4ef9e76ef6c7cb298` مبنياً على main، ahead 1 / behind 0. نجحت جميع متطلبات الفحص السبعة على هذا الرأس (CI: backend/frontend/sdk/preview-builder/production-compose، CodeQL: Python وJavaScript/TypeScript)، ثم دُمج Squash عند `26976f74b73b3f3f4ab3dd7001e945ff85d85b78`. PR #549 مغلق merged.
- **AI Chat App main بعد PR #549:** جميع الفحوص المطلوبة نجحت على الرأس `26976f74b73b3f3f4ab3dd7001e945ff85d85b78`: CI run #44188534560 (5/5)، CodeQL #44188534626 (2/2)، Publish backend image #44188534621، Production smoke #44188534605. لا يشير سجل هذه الخطوة إلى تغيير إعدادات الاستضافة أو الأسرار.
- **AI Chat App PR #164:** فرع docker/build-push-action v7.4.0 تمت مزامنته إلى main، HEAD `411c814783ebcf3080b1dfaa04eec80221249044`. CodeQL نجح؛ CI بقي backend فيه قيد التنفيذ وقت هذا التحديث. التغيير workflow واحد فقط. لا دمج قبل اكتمال CI على نفس الرأس والتحقق من نشر صورة backend بعد الدمج.
- **AI Chat App PR #165:** فرع qrcode 8.2 تمت مزامنته إلى main، HEAD `e98134eb84f3048038f6a0a71bfd2593efa80984`. CodeQL نجح؛ CI backend قيد التنفيذ وقت هذا التحديث. التغيير سطر اعتماد واحد في requirements. لا دمج قبل اكتمال CI.
- **AI Chat App PR #185:** فرع docker/metadata-action 6.2.0 تمت مزامنته إلى main، HEAD `a923872eafcfd88c7ff1a3136f4382855978314f`. CodeQL نجح؛ CI backend قيد التنفيذ وقت هذا التحديث. التغيير workflow واحد فقط. لا دمج قبل اكتمال CI والتحقق من نشر صورة backend بعد الدمج.
- **AI Chat App PR #175 (redis-py 8.1):** تمت مزامنة الفرع إلى main، HEAD `c180cfc53aa7f1136351c613d41ed113f3ef865e`. الفحوص كانت قيد التنفيذ وقت هذا التحديث. لا دمج تلقائي حتى لو نجحت CI دون مراجعة runtime: التطبيق يستخدم Redis لتدوير refresh tokens والرموز أحادية الاستخدام وتحديد المعدل، ويستخدم Redis كذلك لـCelery broker/result backend. ترقية redis-py 8.x تغير defaults للبروتوكول وsocket timeout/retry؛ يلزم اختبار provider الفعلي وCelery/critical token flows أو تقييد الإعدادات صراحةً مع regression tests. تم توثيق الملاحظة في PR.
- **AI Chat App PRs #170/#171/#174:** أُرسلت طلبات `@dependabot rebase`، لكن رؤوس الفروع لم تتغير إلى main وقت التحديث، لذا بقيت stale وغير مؤهلة للدمج أو الاستناد إلى فحوصها التاريخية.
- **AI Chat App PR #169 (bcrypt 5):** مغلق دون دمج مع توثيق سبب Passlib 1.7.4/bcrypt 5.0.0؛ يظل قيد main `bcrypt>=4.0,<5`.
- **[لقطة تاريخية ملغاة بموجب DEC-018]** كانت حالة main وCI #44183606189 وPR #154 كما وردت بتاريخ 18 نوفمبر؛ لا إعادة مزامنة أو Sandbox أو متابعة.
- **ERP:** main `577c105d81bd7b7c926965c0ed7c94379c1cb695`; ERP backend quality #44183566278 نجح. [لقطة تاريخية قبل DEC-019] كان ERP-002 Stage25C محجوباً حتى اختبار نسخة SQLite؛ أُلغيت المهمة نهائياً.
- **Governance PR #2:** HEAD `98b506d9783f0cdcab6e9fb6feb4425cd62df6f4`, docs-only. Branch main غير محمي ولا يطلب status checks، لكن لم توجد أي workflow runs على رأس PR؛ لم يُدمج في هذه الدورة حتى لا نساوي غياب CI بالنجاح. يلزم إضافة/تشغيل تحقق docs مناسب أو مراجعة مستقلة قبل قرار الدمج.

نطاق هذه اللقطة: GitHub metadata وActions runs وقراءة الملفات، وتحديث هذا السجل فقط. لا اختبارات على قاعدة المستخدم المحلية ولا تغييرات runtime أو إنتاجية منفذة يدوياً.


## مصالحة مستودع الحوكمة — 18 نوفمبر 2026

- PR #2 القديم ما زال مفتوحاً وغير مدمج، Head الفعلي `6fb59e44694d39972b8cff4edb9896fbe0b93c3e`، ويقارن مع main عند `6866775b251aa0e69dfaf85c9aa7cb1331cbd04a` بنتيجة 203 ahead / 0 behind و24 ملفاً. لا يُدمج ككتلة.
- أُنشئ الفرع `docs/reconciled-50-task-roadmap-20261118` من main الحالي، ونُقلت إليه الملفات الـ24 ذات الفروق المفيدة فقط، مع تحديث المرجع الرئيسي إلى v2.7، وخطة الخمسين إلى v1.4، وإضافة DEC-016 لتحديد حجم دفعة التنفيذ.
- تحقق يدوي من خطة الخمسين: 50 معرفاً فريداً، 10 لكل مرحلة S1–S5؛ صفوف crosswalk المكررة مراجع ربط وليست مهاماً إضافية.
- رؤوس المنتجات المستخدمة في نقطة المطابقة: Lumen `5774c8575bf62a3894a0eb957b77745181ff71e1`، AI Chat App `26976f74b73b3f3f4ab3dd7001e945ff85d85b78`، ERP `577c105d81bd7b7c926965c0ed7c94379c1cb695`.
- PR #4 لنموذج التشغيل تلقى ثلاث ملاحظات Codex P2: تعارض تفسير دفعة 15/50، عدم استئناف In Progress، ومرجع الخطة. عُدّل النموذج لتوضيح أن 15 مهمة تاريخية مستبدلة، وأن خطة 50 هي المرجع، والسماح باستئناف In Progress بعد مراجعة المتبقي؛ طُلبت مراجعة Codex جديدة. لا يُدمج PR #4 قبل نتيجة المراجعة الجديدة ومراجعة الفحوص.
- لا تغييرات على كود المنتجات أو قواعد البيانات أو الأسرار أو إعدادات الإنتاج.


## تصحيح نقطة الحوكمة الحية — 18 نوفمبر 2026

هذه النقطة أحدث من إشارات PR #2 الواردة في تحديثات 17/18 نوفمبر أعلاه، وتستبدل SHA القديمة المذكورة فيها:

- Governance main: `6866775b251aa0e69dfaf85c9aa7cb1331cbd04a`.
- Governance PR #2: Head الفعلي `6fb59e44694d39972b8cff4edb9896fbe0b93c3e`، مقارنة 203 ahead / 0 behind، 24 ملفاً. لا توجد workflow runs أو combined status على هذا الرأس؛ لم يُدمج.
- Governance PR #4: Head الحالي بعد معالجة ملاحظات Codex `e300bc04f5f5f0495f993faef702a23fb0fdb2d4`. طُلبت مراجعة Codex جديدة وهي قيد التنفيذ عند آخر فحص؛ لا دمج حتى اكتمالها ومراجعة الفحوص.
- فرع المصالحة الجديد `docs/reconciled-50-task-roadmap-20261118` بُني مباشرة من main، ونُقلت إليه الملفات الـ24 ذات الفروق المفيدة من PR #2. يتضمن المرجع الرئيسي v2.7، وخطة الخمسين v1.4، وDEC-016، ونقطة المطابقة الحية لرؤوس المنتجات الثلاثة.
- التحقق البنيوي للخطة: 50 معرفاً فريداً، 10 لكل مرحلة S1–S5. صفوف crosswalk المكررة ليست مهاماً إضافية.
- لا تغييرات على كود المنتجات أو قواعد البيانات أو الأسرار أو إعدادات الإنتاج.


## وسم متطلبات التنفيذ
عند تحديث أي سجل مهمة، أضف بوابة الموارد إن وجدت: `READY-NOW` أو `DEFER-COMPUTER` أو `DEFER-PAID` أو `DEFER-BOTH`. دوّن المورد المطلوب وخطوات التحضير المجاني وأدلة القبول وخطوة الاستئناف. لا تغيّر الحالة إلى Blocked لمجرد عدم توفر كمبيوتر أو اشتراك؛ ولا تسجل Done قبل إتمام التحقق الفعلي. لا شراء أو اشتراك أو استهلاك رصيد دون طلب صريح. راجع `docs/DEFERRED_EXECUTION_POLICY.md`.


## تطبيق أولي لبوابات الموارد على السجل
- **[لقطة تاريخية قبل DEC-019 — لا تمثل الحالة الحالية] ERP-002:** كان مصنفاً `Ready — DEFER-COMPUTER`؛ أُلغي نهائياً بتاريخ 2026-12-05، ولا تحضير أو استعادة أو تنفيذ لاحق.
- **LUM-011 — Cancelled / Superseded by user decision (DEC-018):** أُوقفت مهمة الاستعادة نهائياً بتاريخ 2026-12-05؛ لا تحضير أو تنفيذ أو استئناف.
- **CHAT-005:** يستمر إصلاح UX عن بعد؛ القبول اليدوي على الهاتف الفعلي هو DEFER-COMPUTER.
- **LUM-003 — Cancelled / Superseded by user decision (DEC-018):** أُلغيت اختبارات Moodle/Canvas Sandbox وجميع متطلباتها المستقبلية بتاريخ 2026-12-05.


## تحديث المطابقة الحية — 18 نوفمبر 2026

- [لقطة تاريخية ملغاة بموجب DEC-018] رأس المشروع التعليمي `5774c8575bf62a3894a0eb957b77745181ff71e1` وحالة PRs المؤرخة في 18 نوفمبر؛ لا نشاط لاحق.
- AI Chat App `main`: `26976f74b73b3f3f4ab3dd7001e945ff85d85b78`؛ PR #665 ما زال Draft وغير قابل للدمج (460 ahead / 93 behind)، ولا يدمج ككتلة.
- [لقطة تاريخية قبل DEC-019] رأس ERP وPR #14 وERP-002 محفوظة للتدقيق؛ لا متابعة بعد الإلغاء.
- تحديث حالات السجل أعلاه يعكس هذه الرؤوس؛ تبقى المقاطع المؤرخة الأقدم تاريخاً ولا تُستخدم بوصفها الحالة الحية.


## نقطة تحقق حية — 18 نوفمبر 2026

- **AI Chat App:** `main` عند `26976f74b73b3f3f4ab3dd7001e945ff85d85b78`. PR #725 على HEAD `f75ceefe790538b96be071c4c86b4e072f25e626`؛ CI #43990553917 اكتمل بنجاح وCodeQL #43990553931 نجح 2/2. يبقى Draft/Unmerged وينتظر مراجعة واعتماد مالك المنتج لسياسة Retain privately. PR #665 على HEAD `4792285440511833b66e1045bc235143a5a302a5`، ومقارنته مع main الحالي: 460 ahead / 93 behind؛ لا يدمج ككتلة.
- [لقطة تاريخية ملغاة بموجب DEC-018] كانت حالة main وCI وPR #154 وبوابات التكامل كما في 18 نوفمبر؛ أُلغيت مهام LUM المفتوحة نهائياً.
- **ERP:** `main` عند `577c105d81bd7b7c926965c0ed7c94379c1cb695`؛ CI 4/4. [لقطة تاريخية قبل DEC-019] كان ERP-002 وS3-02 جاهزين للتحضير؛ أُلغيت المهمة والمرحلة ولا متابعة.
- **ملاحظة تاريخية:** نقطة التنسيق المؤرخة 17 نوفمبر أعلاه محفوظة كسجل تاريخي، ولا تُستخدم بدلاً من SHAs هذا التحقق الحي.


## سجلات المشروع التعليمي الملغى — تاريخية فقط (DEC-018)

السجلات التالية محفوظة لمنع فقدان التاريخ فقط. لا تمثل مشروعاً مستقلاً قائماً أو مهام نشطة أو مسؤوليات أو تبعيات مستقبلية. لا تُدار أو تُنفذ من هذا المستودع، ولا يُرجع إلى مستودع المشروع أو خطته لتنفيذ أعمال جديدة. جميع المهام غير المكتملة أُلغيت بقرار المستخدم بتاريخ 2026-12-05؛ المهام المكتملة أدلة تاريخية فقط.

| ID | المسار | المهمة | الحالة التاريخية | الأولوية | ملاحظة/مرجع تاريخي |
|---|---|---|---|---|---|
| LUM-001 | Lumen | مراجعة واستقرار الوظائف التعليمية الأساسية | Done — historical only | P0 | مراجعة المسارات الأساسية للمتعلم والمعلم والإدارة لم تجد عيباً مؤكداً في النطاق المفحوص؛ CI #43967362902 نجح في Backend وFrontend/build وBrowser E2E وFull Git history secret scan. Browser E2E استخدم 390×844 وlocale عربي، واختبار `useDirection.test.jsx` يثبت RTL/LTR. لا يعني ذلك قبول جهاز فعلي أو نشر إنتاجي. السجل مكتمل تاريخياً؛ لا أعمال متابعة بعد DEC-018.|
| LUM-002 | Lumen/LTI | [تاريخي — ملغى] مصالحة ربط AGS بالمورد الأصلي والتحقق من سلسلة PRs #16–#23 | Cancelled — DEC-018 | P1 | PR #177 كان مفتوحاً + Draft وغير مدمج على فرع `feat/lti-ags-integration-main-20261120`، وكان مبنياً على Lumen main `7240b77f706adc6706b14b0163809e244d46a965` ورأسه `0712886a281f1914830a7b5db71140e296d6ffd7` (33 commits/19 files، +3377/-11). CI #44838928552 نجح 4/4: Backend وFrontend/build وBrowser E2E وFull Git history secret scan. اجتاز إصلاح timeout (`AGS_DELIVERY_HTTP_TIMEOUT_SECONDS=40`) وإصلاح active-lease path الاختبارات؛ ولم يكن PR #154 القديم مقترحاً للدمج wholesale. **كانت بوابات القبول المقترحة وقتها** تتضمن مراجعة أمنية مستقلة، والتحقق من duplicate external score POST تحت stale worker/lease expiry، ومراجعة OAuth/assertion/scope/audience وSSRF/pinned endpoint/redirects وauth concurrency وretry state machine وstudent-only guard. وكانت مواصفة 1EdTech AGS §3.4.9 تفرض timestamp متزايداً وعدم تحديث نتيجة أحدث بدرجة أقدم؛ ورُصدت مخالفة تطبيقية منشورة من Anthology، لذلك لم يكن الاعتماد على المواصفة وحدها كافياً. وكان اختبار ترتيب/تكرار POST في Moodle/Canvas Sandbox جزءاً من معيار القبول المقترح. لم يتم الوصول إلى production DB أو migrations أو deployments أو secrets أو LMS خارجي، ولم تُرسل درجات حقيقية. مراجعة المصدر التاريخية على HEAD وثّقت student-only role guard في بداية `submit_assignment` قبل DB lookup/write؛ وسياق resource/deployment/subject من جلسة LTI الموثقة؛ ورفض resolver للعناوين المحلية وغير العامة وفحص DNS وتثبيت الاتصال على IP مع Host/SNI الأصليين وعدم اتباع redirects. كما وثّقت أن Scanner يغلق DB session قبل enqueue وأن Celery worker يستخدم SessionLocal مستقلة، وأن dispatcher ينفذ commit/rollback داخلياً ويحتاج session مخصصة يملكها العامل. وأظهرت الاختبارات التاريخية منع POST إضافي أثناء active lease، مع احتمال POST مزدوج بعد stale-worker expiry ومنع العامل القديم من اعتماد حالة قاعدة البيانات. كما وثّقت مراجعة exchange-code واستهلاك الرمز تحت row lock والتحقق من الصلاحية/الانتهاء وtoken_version وحالة المستخدم، وإنشاء browser session وحصر LTI context بها؛ وكانت إعادة المحاولة اليدوية محصورة بـadmin والأحداث dead وتُرفض عند ظهور grade version أحدث. وكان تسجيل assignment mapping يتطلب discovery موثقاً ويمنع التكرار، وواجهة grade-events لا تكشف subject أو scores أو lineitem URL أو OAuth data. **أُلغيت المهمة نهائياً بموجب DEC-018 بتاريخ 2026-12-05؛ كل التفاصيل السابقة أدلة تاريخية فقط، ولا تتطلب مراجعة أو اختباراً أو LMS Sandbox أو معالجة أو موافقة أو متابعة أو استئناف أو نقلاً.**|
| LUM-003 | Lumen/LTI | [تاريخي — ملغى] اختبار Moodle ثم Canvas Sandbox | Cancelled — DEC-018 | P1 | كان معيار القبول المقترح وقتها استخدام بيئة Sandbox مستقلة عبر HTTPS وحسابات اختبار وتوثيق النتائج لكل منصة. أُلغيت المهمة نهائياً بتاريخ 2026-12-05 بموجب DEC-018؛ لا يتطلب هذا المعيار اختباراً أو متابعة أو نقلاً.|
| LUM-004 | Lumen/Docs | [تاريخي — ملغى] مصالحة وثائق PR #6 المعمارية مع وثائق main الحالية وتحديد النقاط الفريدة فقط | Cancelled — DEC-018 | P2 | كان التصور التاريخي إبقاء PR #6 في Draft ومقارنة ملفاته الخمسة مع main، ثم اقتراح تحديث صغير داخل Lumen إذا بقي محتوى صالح غير موثق. أُلغيت المهمة نهائياً بتاريخ 2026-12-05 بموجب DEC-018؛ لا مراجعة أو اقتراح أو تعديل أو متابعة لاحقة.|
| LUM-005 | Lumen/Docs | مزامنة الحالة وتوضيح نقطة الاستئناف التاريخية | Done — historical only | P1 | PR #157 مدمج عند `9d766cc30525c706bd867d9736b15f74dc2acac7`؛ CI #43949038511 نجح 4/4. التحديث الأحدث PR #165 مدمج عند `5774c8575bf62a3894a0eb957b77745181ff71e1`، ويحدّث `CONTINUITY.md` و`PROJECT_STATUS.md` و`PR_STACK_TRIAGE.md`؛ CI #44154286229 نجح 4/4 على رأس PR قبل الدمج، وCI main #44183606189 نجح على الرأس المدمج. السجل مكتمل تاريخياً؛ لا أعمال متابعة بعد DEC-018.|
| LUM-006 | Lumen/Security | تهيئة أول مدير بأمان عبر مسار تشغيل واحد محمي | Done — historical only | P1 | PR #158 مدمج، ثم PR #161 أزال CLI القديم `backend/app/create_admin.py` وصحح README. Lumen main الحالي `5774c8575bf62a3894a0eb957b77745181ff71e1` يتضمن #162/#163/#164 اللاحقة؛ لم يُشغّل أمر ترقية مدير على حساب حقيقي أو قاعدة إنتاج. السجل مكتمل تاريخياً؛ لا أعمال متابعة بعد DEC-018.|
| LUM-007 | Lumen/Security | [تاريخي — ملغى] استكمال قبول عزل مختبر Python وحدود التنفيذ والموارد | Cancelled — DEC-018 | P1 | PR #146 مدمج؛ مراجعة 17 نوفمبر أكدت Pyodide داخل iframe بأصل opaque وCSP enforced ومنع DOM/storage/API، مع حد 20,000 حرف و8 ثوانٍ وإلغاء. لا يوجد حد ذاكرة صلب ولا قبول على الجهاز/المتصفح المستهدف؛ كانت Issue #134 مفتوحة وقت المراجعة، ولم يكن التنفيذ يوصف بأنه OS sandbox. أُلغيت المهمة نهائياً بتاريخ 2026-12-05 بموجب DEC-018؛ لا ينشأ عن حالة Issue التاريخية أي اختبار أو معالجة أو متابعة أو نقل.|
| LUM-008 | Lumen/Authorization | قصر تسجيل عضوية الفصل على حسابات الطالب فقط | Done — historical only | P1 | PR #162 مدمج في Lumen main عند `18928282deff93ca9680d30d937ad72675f04cfa` عبر Squash. CI #44018148362 نجح 4/4: Backend وFrontend/build وBrowser E2E وFull Git history secret scan. يرفض `/classes/join` teacher/admin بـ403 قبل rate-limit reservation أو enrollment؛ regression test يثبت رفضهما ونجاح الطالب. لا schema/migration أو بيانات أو إعدادات تشغيل تغيرت. السجل مكتمل تاريخياً؛ لا أعمال متابعة بعد DEC-018.|
| LUM-009 | Lumen/Assignments/Security | قصر تسليم الواجب على حساب الطالب | Done — historical only | P1 | PR #163 مدمج عبر Squash عند `a386ead55935edd9cfe2c51f109ab894629985cb`. CI #44019697516 نجح 4/4: Backend tests وFrontend tests/build وBrowser E2E وFull Git history secret scan. يحظر `/assignments/{id}/submit` teacher/admin قبل lookup/creation، مع اختبارات 403 بلا side effects ونجاح الطالب المسجل. لا schema/migration أو بيانات أو إعدادات تشغيل تغيرت. السجل مكتمل تاريخياً؛ لا أعمال متابعة بعد DEC-018.|
| LUM-010 | Lumen/Authorization | [تاريخي — ملغى] استكمال تدقيق RBAC والجلسات ونطاق ملكية الموارد عبر واجهات API وUI | Cancelled — DEC-018 | P1 | سجل تدقيق تاريخي لرأس Lumen `5774c8575bf62a3894a0eb957b77745181ff71e1` ومراجعات checkpoints 1–7؛ لا يمثل شهادة أمنية كاملة ولا يثبت إغلاق كل المسائل. أُلغيت المهمة وS1-02 نهائياً بتاريخ 2026-12-05 بموجب DEC-018؛ لا قرار مالك مطلوب، ولا اختبارات أو جرد أو remediation أو متابعة لاحقة، ولا استئناف أو نقل للمهمة.|
| LUM-011 | Lumen/Recovery | [تاريخي — ملغى] استكمال النسخ الاحتياطي والاستعادة المتسقة لقاعدة البيانات وملفات المستخدمين | Cancelled — DEC-018 | P1 | وثّق Checkpoint 7 أن `backend/docker-compose.yml` يثبت uploads في volume مستقل، بينما كانت آليات backup/Restic/restore وقت المراجعة تشمل PostgreSQL فقط؛ وكان من الممكن أن تعيد استعادة DB بيانات FileAttachment دون الملفات الفعلية. **كانت المتطلبات المقترحة وقتها** تصميم backup مشفر للـuploads وإجراء combined restore drill مع فحص metadata/file integrity، ورفض symlink في restore وتقييم تشفير النسخ المحلية. كانت المراجعة مصدرية فقط، ولم تُشغّل اختبارات أو restore فعلي. المرجع التاريخي: `docs/LUMEN_AUTHORIZATION_AUDIT_CHECKPOINT_7_20261117.md`. **أُلغيت المهمة نهائياً بموجب DEC-018 بتاريخ 2026-12-05؛ لا يتطلب أي عنصر من هذه المتطلبات تصميماً أو اختباراً أو restore أو معالجة أو متابعة أو استئنافاً أو نقلاً.**|


CHAT-012 source-audit refresh (2026-12-30): PR #868 head `f0f2d958da395e1f5e498756a01af8f47336f235` records two additional confirmed control-flow findings: direct upload body staging precedes User-row admission/UploadLease creation, and cleanup outbox stale-running reclaim after 15 minutes fences database state but not already-running provider I/O. These are source-audit findings, not reproduced runtime races. No runtime guard implementation, PostgreSQL concurrency proof, or production change is claimed. Exact-head workflow results must be recorded only after GitHub reports them.


CHAT-012 exact-head validation (2026-12-30): On AI Chat App PR #868 HEAD `f0f2d958da395e1f5e498756a01af8f47336f235`, GitHub Actions CI run `52639753282` completed successfully (preview-builder, backend, SDK, production-compose, frontend); CodeQL run `52639752955` completed successfully (JavaScript/TypeScript and Python). This validates the documentation-only PR head and repository CI suite; it does not implement or prove PostgreSQL resource guards, global lock ordering, or provider-I/O serialization. PR #868 remains Draft/Unmerged pending implementation and independent-session concurrency evidence.


CHAT-012 exact-head validation refresh (2026-12-30): AI Chat App PR #868 HEAD `3d877a541747cccf53ce25b160f6159a383dd043` is Open/Draft/Unmerged. Exact-head CI run `52660869650` completed successfully across all five jobs (backend, frontend, SDK, preview-builder, production-compose); CodeQL run `52660869675` completed successfully for Python and JavaScript/TypeScript. This validates the documentation-only PR contents. It does not prove the global lock order, implement PostgreSQL resource guards, establish guard-level concurrency behavior, or serialize provider I/O. PR #868 remains Draft/Unmerged; PR #832 remains Open/Draft/Unmerged at `99d2d132478794d089f141c5a45a903150f5c902`. No runtime implementation, migration, deployment, or production change is claimed.

CHAT-012 exact-head validation refresh (2026-12-30): AI Chat App PR #868 HEAD `89d9ada4f13e43b9132893c240c8b97d24be2040` remains Open/Draft/Unmerged. Exact-head CI run `52666636351` completed successfully across all five jobs (backend, preview-builder, SDK, frontend, production-compose); CodeQL run `52666636352` completed successfully for Python and JavaScript/TypeScript. The CI backend job passed Ruff, pip-audit, compileall, Alembic upgrade/schema/downgrade-reupgrade checks, and backend tests against PostgreSQL 16. This validates the documentation-only PR head and existing workflows; it does not implement or prove PostgreSQL resource guards, global lock ordering, guard admission/deletion-barrier interleavings, or provider-I/O serialization. The source/test audit added on this head records the parser source-open boundary: source opening currently occurs within the SQLAlchemy transaction holding User → UploadLease → DurableParserHold locks; the existing concurrency test module covers four hold lifecycle interleavings but has no source-open-versus-delete interleaving. Required protocol evidence remains outstanding. PR #832 remains separate and Draft. No runtime implementation, migration, deployment, production change, or manually triggered paid workflow is claimed.