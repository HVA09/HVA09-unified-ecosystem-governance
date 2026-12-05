# لقطة الحالة الحية للمسارات الأربعة — 26 نوفمبر 2026

- **الغرض:** تسجيل رؤوس GitHub الحية التي تم جلبها أثناء إعادة ترتيب خطة النظام الموحد.
- **النطاق:** AI Chat App وERP وAI Core وUnified Ecosystem فقط.
- **حدود الإثبات:** SHA يثبت رأس الفرع وقت الجلب فقط؛ لا يثبت جودة المنتج أو اكتمال المهام أو نجاح الاختبارات.
- **مرجع التنفيذ:** `FOUR_WORKSTREAMS_EXECUTION_ORDER_2026-11-26.md`.
- **مرجع النطاق:** `UNIFIED_SCOPE_4_WORKSTREAMS_2026-11-26.md`.

## 1. رؤوس الفروع الافتراضية المرصودة

| المسار | المستودع | الفرع | SHA المرصود | ما يثبته |
|---|---|---|---|---|
| AI Chat App | `HVA09/ai-chat-app` | `main` | `0ef6148c9d86874c9262cae7930f5cf9b3b52379` | رأس main وقت جلب Git ref |
| ERP | `HVA09/erp-global-pro` | `main` | `eb36b1dbdf5674296c4357df71cdb95c6fb726fb` | رأس main وقت جلب Git ref |
| Unified Ecosystem | `HVA09/HVA09-unified-ecosystem-governance` | `main` | `5434355a52cfd65c82fb616a0b532a7397f77980` | رأس main وقت جلب Git ref |
| AI Core | لا يوجد مستودع تنفيذي مستقل مثبت في هذا الجرد | — | — | مسار معماري/تخطيطي؛ لا يُفترض وجود Runtime أو Repo منفذ |

## 2. حدود النطاق

- لا يظهر Lumen أو التعليم في هذا الجرد أو الخطة التنفيذية.
- لا يُستنتج من غياب مستودع AI Core المستقل ضرورة إنشاء مستودع الآن؛ يسبق ذلك جرد القدرات والعقود ونموذج التهديد.
- مستودعا AI Chat App وERP مستقلان، ولا يعني التنسيق المركزي نقل الكود أو البيانات أو صلاحيات التشغيل بينهما.

## 3. حالة التوثيق والطلبات

- PR #7: سياسة الدفعات عُدلت لإزالة ترتيب Lumen القديم، وتنتظر المراجعة والفحوص على رأسها الحالي.
- PR #8: أُغلق باعتباره لقطة تاريخية متجاوزة؛ لم يُدمج، وفرعه محفوظ. أي دليل داخله يعاد التحقق منه على رؤوس المنتجات الحالية قبل اعتماده.
- PR #9 و#10: نتائج AI Chat App الأمنية والهندسية تحمل معرفات غير متداخلة فيما بينها أو مع المعرفات الموجودة في السجل المركزي وقت الفحص؛ يلزم دمجها تحريرياً بعد مراجعة المصدر والمعايير.
- PR #11: يحمل قرار النطاق الجديد وخطة ترتيب المسارات الأربعة، وما زال Draft وغير مدمج.

## 4. بوابات التنفيذ الحالية

### AI Chat App
- استخدم السجل الأمني والهندسي الخاص بالتطبيق كمصدر مهام، مع الفصل بين main وPRs غير المدمجة.
- لا تفعيل لعمال أو Dispatcher أو Scheduler أو عمليات Cleanup قبل إغلاق بوابات الأمان والتشغيل والاختبارات.
- لا تغييرات على مسار الرفع المتزامن المحمي أو على الإنتاج/قواعد البيانات/التخزين المستضاف ضمن هذا الترتيب.

### ERP
- يلزم إثبات استعادة SQLite v8 من نسخة مستعادة فعلياً، واختبارات PostgreSQL وETL وRLS والعلاقات المركبة.
- يبقى `TENANT_DATA_SCOPING_ENABLED=False` ولا يُفعّل multi-company قبل اجتياز بوابات العزل والاستعادة والترحيل.

### AI Core
- ابدأ بجرد capabilities الفعلية وواجهاتها وصلاحياتها واختباراتها في المنتجات القائمة.
- لا تبنِ Agent Runtime أو RAG أو Memory أو Scheduler مكرراً قبل إثبات الحاجة وحدود إعادة الاستخدام.
- تقييم النماذج المفتوحة يمكن تحضيره دون موارد مدفوعة أو نشر خدمة.

### Unified Ecosystem
- ابدأ بعقود API وهوية الخدمات والتفويض وتصنيف البيانات والمراقبة.
- لا دمج لقواعد البيانات ولا نقطة فشل مركزية؛ يجب أن يبقى كل منتج مستقلاً عند تعطل خدمة مشتركة.

## 5. ما لم يتم في هذا التحقق

- لم يتم دمج أي PR.
- لم يتم تشغيل اختبارات محلية أو فحوص على بيئات المنتج.
- لم يتم تغيير كود المنتجات أو قواعد البيانات أو التخزين أو الأسرار أو إعدادات النشر أو حماية الفروع.
- لم يتم تشغيل عمال أو مهام خلفية.
- لم يتم الوصول إلى مستودع Lumen أو تعديله.

هذه اللقطة مرجع زمني، ويجب تحديثها قبل أي تغيير تنفيذي جديد.

## 6. إعادة تحقق AI Chat App — 2026-11-26

### 6.1 رأس main والأدلة

- المستودع: `HVA09/ai-chat-app`، الفرع الافتراضي `main`.
- HEAD المرصود: `0ef6148c9d86874c9262cae7930f5cf9b3b52379`، commit الرسالة `fix(auth): revoke access tokens with their sessions` بتاريخ 2026-11-25.
- التغيير الأخير يربط access JWT بجلسة نشطة ويرفض الرموز التابعة لجلسات مسحوبة؛ diff يضم `ai-backend/app/auth/routes.py` و`security.py` و`dependencies.py` واختبارات المصادقة.
- `README.md` الحالي يصف بنية FastAPI + React تحت `ai-backend/` و`ai-frontend/`. لا تعتمد تقارير المراجعة القديمة التي تفترض شجرة مختلفة دون ربط المسار الحالي.
- فحص Combined Status على HEAD لم يُرجع Status contexts؛ وطلب Workflow Runs لهذا SHA لم يُرجع سجلات. هذا لا يثبت فشل CI، لكنه يعني أن هذه اللقطة لا تحتوي إثبات تشغيل ناجح على HEAD الحالي.

### 6.2 PR #767 — upload processing foundations

- الرابط: https://github.com/HVA09/ai-chat-app/pull/767
- HEAD الفعلي وقت الجلب: `acf369a7565d8803b275db80560c2715cd793638`، وليس SHA الأقدم `e68b266...` المذكور في نص PR.
- الفرع `fix/upload-lease-runtime-integration-20261123` مبني على `a40c50fce7dd1e531a8cbed5501206418dc66908`؛ مقارنة HEAD مع main الحالي تُظهر 117 commit للأمام و7 للخلف وحالة diverged.
- CI run `45790622552` وCodeQL run `45790622652` كلاهما مكتمل وناجح على HEAD الفعلي `acf369a...`.
- PR يغيّر 21 ملفاً، ولا تتضمن قائمة الملفات `ai-backend/app/routers/files.py` أو `ai-backend/tests/test_files.py`؛ مسار الرفع المتزامن المحمي لم يتغير في هذا PR.
- ما يزال PR Draft وغير مدمج. نجاح CI/CodeQL لا يغلق بوابات سلامة العامل أو ملكية الملفات أو التعافي أو الاستقلال عن runtime.
- بوابات مفتوحة موثقة في PR: العامل يستدعي `extract_text` داخل العملية نفسها؛ supervisor المنفصل غير موصول بالعامل؛ heartbeat لا يعمل أثناء التحليل؛ لا يوجد hard maximum job lifetime؛ لا يوجد اكتمال لمصفوفة no-persist/no-reclaim/no-delete؛ index-stage processor غير منفذ؛ اختبارات dispatcher لا تغطي قبول broker ثم rollback/crash؛ يجب التحقق من lease owner وrequest owner؛ يجب اختبار أخطاء parser/DB/heartbeat؛ كما أن حدود traversal لا تثبت hard CPU/RAM sandbox.
- قيود لازمة: لا تشغيل worker/dispatcher/broker/scheduler/reconciler/cleanup، لا reclaim أو حذف اعتماداً على انتهاء lease وحده، ولا production cutover أو hosted DB/storage.

### 6.3 Findings أعيد ربطها بالمصدر الحالي

1. **Project ACL على مسارات الملفات — مؤكدة كفجوة سياسة/تفويض تحتاج إصلاحاً منفصلاً.** في `ai-backend/app/routers/files.py` على main الحالي، `_get_accessible_project()` يتحقق من وجود المشروع وعضوية مساحة العمل فقط ولا يستدعي `can_read_project()` أو `can_edit_project()`. كما أن `_get_accessible_file()` يتحقق من عضوية مساحة العمل للملفات المرتبطة بمشروع دون التحقق من عضوية المشروع. تستخدم هذه الدوال في listing/download وبعض مسارات الرفع/التعديل. يلزم تحديد سياسة Viewer/Editor/Manager/Owner لكل endpoint وإضافة اختبارات سلبية وإيجابية. **لا تعدّل** `ai-backend/app/routers/files.py` أو `ai-backend/tests/test_files.py` ضمن القيود الحالية؛ سجّل الإصلاح كحاجة مستقلة ولا تلمس المسار المحمي.
2. **Public share بعد soft delete — الإصلاح العام للقراءة موجود جزئياً على main.** `shared_conversations.py::_get_valid_share()` يربط Conversation ويشترط `Conversation.deleted_at.is_(None)`، ما يمنع جلب المشاركة العامة للمحادثة المحذوفة منطقياً. لكن `_get_owned_conversation()` المستخدم في إنشاء/إدارة المشاركة لا يفرض الشرط نفسه؛ يلزم فحص سلوك إنشاء/إدارة المشاركة للمحادثات في Trash واختباره. لا تصنف finding القديمة كعيب عام ما دامت قراءة الرابط العام محمية.
3. **إفصاح مصادر المشاركة — ما زال يحتاج قرار سياسة واختباراً.** `_serialize_shared_conversation()` يمرر `message.sources` كما هي إلى `SharedMessageOut`. يجب تحديد موافقة المستخدم وحدود كشف snippets وfile IDs وبيانات المصدر، ثم اختبار payload العام. لم يُثبت في هذه القراءة أن الإفصاح غير مقصود؛ يصنف كقرار خصوصية/عقد API مطلوب.
4. **تذاكر التوصيات #779 و#781 — ليست إثبات تنفيذ.** تحتوي backlog أمنياً واعتمادياً واسعاً وتطلب إعادة التحقق. لا تُغلق بنودها دون مسار/دالة واختبار/دليل على SHA محدد.
5. **PR #665 — ما زال مفتوحاً Draft وmergeable=false وقت الجلب.** لا تعتبر إضافات embeddings/memory مدمجة أو جزءاً من main. يجب الحفاظ عليه منفصلاً وعدم ربطه بمسار AI Core حتى يراجع ويعاد تقييمه على main حديث.

### 6.4 PRs المفتوحة ذات الصلة المرصودة

| PR | الموضوع | الحالة وقت الجلب | ملاحظة |
|---|---|---|---|
| #784 | Security audit action plan | Draft، مفتوح، mergeable=true | CI #6892 وCodeQL #2551 ناجحان على HEAD `f8429ad...`; توثيق فقط |
| #783 | Arabic engineering audit plan | مفتوح، Ready for review، mergeable=true | توثيق فقط؛ لا دمج قبل مراجعة التكرار والنطاق |
| #782 | Review action plan | Draft، مفتوح، mergeable=true | توثيق فقط |
| #780 | Stability/security task register | Draft، مفتوح، mergeable=true | توثيق فقط |
| #767 | Upload processing foundations | Draft، مفتوح، mergeable=true | تنفيذ حساس متعدد الطبقات؛ البوابات أعلاه مفتوحة |
| #762 | Safe upload lease protocol | Draft، مفتوح | توثيق تصميم مرتبط بمسار الرفع |
| #758 | File reader leases | Draft، مفتوح | stacked على #757؛ لا يدمج منفرداً |
| #757 | Transactional file deletion | Draft، مفتوح | stacked على #756 |
| #756 | Storage profiles | Draft، مفتوح | stacked على #740؛ لا يصنف مكتمل النطاق |
| #751 | Webhook DNS pinning | Draft، مفتوح | stacked على #747؛ يحتاج مراجعة التبعيات والفحوص على الرأس النهائي |
| #747/#743 | Webhook delivery/recovery | Draft، مفتوح | سلسلة مترابطة؛ لا تدمج خارج ترتيب التبعيات |
| #740/#739 وما قبلهما | Cleanup leases/retention | Draft، مفتوح | سلسلة stacked تتطلب ترتيب دمج ومراجعة مستقلة |
| #665 | Embeddings and conversation memory | Draft، مفتوح، mergeable=false | لا يعد جزءاً من main |

### 6.5 قرارات الجرد التالية

- لا تفتح مراجعة عامة مكررة لـPR #767؛ ركّز على إغلاق البوابات المحددة أعلاه بعد rebase/مقارنة على main الحالي.
- لا تدمج سلاسل storage/webhook لمجرد أن بعض CI التاريخي ناجح؛ تحقق من HEAD الحالي لكل PR، قاعدة التبعيات، المراجعة المستقلة، والفحوص الدقيقة.
- اجمع وثائق PRs #780 و#782 و#783 و#784 تحريرياً قبل اعتماد مصدر backlog واحد؛ لا تنقلها كلها إلى قائمة تنفيذ نشطة ولا تكرر findings بمعرفات جديدة.
- أولوية التحقق التالية: Project ACL ومسارات مشاركة المصادر، ثم worker/supervisor/lease وstorage stack، ثم webhooks/agent execution، ثم الاعتمادية والواجهة.
- القيود التشغيلية المحفوظة مستمرة: لا اختبارات محلية أو runtime، لا إنتاج/DB/hosted storage/secrets، لا تعديل ملفات الرفع المحمية، ولا تشغيل خدمات خلفية.
