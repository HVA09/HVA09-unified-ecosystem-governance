# حوكمة المنظومة التقنية المتكاملة

هذا المستودع هو المرجع المركزي لحوكمة ثلاثة مسارات نشطة فقط:

- **AI Chat App** — التطبيق ومنصة الوكلاء ومساحة العمل والأدوات.
- **AI Core** — النواة المشتركة للنماذج والوكلاء المتخصصين.
- **Unified Ecosystem** — الحوكمة والتنسيق للمسارين النشطين.

**Lumen/المشروع التعليمي وERP ملغيان نهائياً** بموجب DEC-018 وDEC-019 بتاريخ 5 ديسمبر 2026. لا يمثل أي منهما مشروعاً أو مساراً أو مرحلة أو تبعية نشطة، ولا تنشأ عنهما أعمال مستقبلية. تُحفظ مستودعاتهما وملفاتهما وسجلاتهما كما هي لأغراض التاريخ والتدقيق فقط؛ ولا يتضمن هذا القرار حذفها أو تعديلها.

المرجع الحالي للنطاق: [النطاق النشط — ثلاثة مسارات فقط](docs/UNIFIED_SCOPE_3_WORKSTREAMS_2026-12-05.md). هذا التحديث توثيقي داخل مستودع الحوكمة ولا يغير كود المنتجات أو قواعد بياناتها أو بيئاتها.

## ابدأ من هنا — المراجع الحاكمة

- [النطاق النشط — ثلاثة مسارات فقط](docs/UNIFIED_SCOPE_3_WORKSTREAMS_2026-12-05.md)
- [المرجع الرئيسي للمنظومة](docs/UNIFIED_ECOSYSTEM_MASTER_PLAN.md)
- [سجل المهام والتبعيات وحالات الإنجاز](docs/TASK_REGISTER.md)
- [خطة التنفيذ النشطة للمسارات الثلاثة — 23 ديسمبر 2026](docs/ACTIVE_THREE_WORKSTREAM_EXECUTION_PLAN_2026-12-23.md)
- [سجل القرارات المعتمدة](docs/DECISION_REGISTER.md)
- [فهرس الوثائق والنسخ المؤرشفة ومصادرها](docs/SOURCE_DOCUMENT_CATALOG.md)
- [التعارضات المكتشفة وكيفية التعامل معها](docs/CONFLICTS_AND_RECONCILIATION.md)
- [المعايير الهندسية المشتركة](docs/UNIFIED_ENGINEERING_STANDARDS.md)
- [نموذج التشغيل والحوكمة](docs/DEVELOPMENT_OPERATING_MODEL_AR.md)
- [سجل PRs والنقاشات الهندسية المهمة](docs/EXTERNAL_DISCUSSION_REGISTER.md)
- [شرح الأرشيف وقواعد النسخ](archive/README.md)
- [سجل المراجعات الأمنية والهندسية لـ AI Chat App — الجولات 233–256](docs/AI_CHAT_APP_SECURITY_ENGINEERING_AUDIT_REGISTER_AR.md)
- [مصالحة الترقيم والتوثيق 1–256 — الحالة والفجوات](docs/NUMBERED_SERIES_RECONCILIATION_1_256_AR.md)

## مراجعات AI Chat App — وثائق مراجعة وخطط غير تنفيذية

الروابط التالية تشير إلى وثائق في فرع PR #831، وهو **Draft وغير مدمج**. محتواها مراجعات ساكنة أو مواصفات وخطط لإعادة التحقق؛ لا تثبت إصلاحاً منفذاً أو احتواءً إنتاجياً، ولا تمنح إذناً لتفعيل worker أو runtime:

- [مراجعة مسبار cgroup-v2](https://github.com/HVA09/ai-chat-app/blob/integration/upload-hold-rebuild-clean-20261203/docs/security/cgroup-v2-probe-review.md)
- [مراجعة حدود upload وreader lease الحالية](https://github.com/HVA09/ai-chat-app/blob/integration/upload-hold-rebuild-clean-20261203/docs/security/current-upload-reader-lease-boundary-review.md)
- [مواصفة دورة حياة durable parser hold — تصميم غير نشط](https://github.com/HVA09/ai-chat-app/blob/integration/upload-hold-rebuild-clean-20261203/docs/security/durable-parser-hold-lifecycle-spec.md)
- [بروتوكول PoC للمراقب المستقل وcgroup-v2](https://github.com/HVA09/ai-chat-app/blob/integration/upload-hold-rebuild-clean-20261203/docs/security/independent-observer-cgroup-v2-poc-protocol.md)
- [خطة إعادة بناء upload containment](https://github.com/HVA09/ai-chat-app/blob/integration/upload-hold-rebuild-clean-20261203/docs/security/upload-containment-rebuild-plan.md)
- [PR #831 — التوثيق والمراجعة (Draft)](https://github.com/HVA09/ai-chat-app/pull/831)
- [Issue #768 — البرنامج الأمني](https://github.com/HVA09/ai-chat-app/issues/768)

## المسارات والمستودعات النشطة

- [AI Chat App](https://github.com/HVA09/ai-chat-app)
- [AI Core](https://github.com/HVA09/a-core)
- [Unified Ecosystem Governance](https://github.com/HVA09/HVA09-unified-ecosystem-governance)

## مراجع تاريخية وأرشيفية — غير نافذة

الوثائق والروابط التالية محفوظة للتدقيق التاريخي فقط. لا تمثل خططاً أو متطلبات أو مراحل أو تبعيات قابلة للتنفيذ، ولا تعيد فتح Lumen أو ERP أو أي مرحلة ملغاة.

- **خارطة المراحل الخمس وخطة الـ50 مهمة — أرشيف تاريخي غير نافذ:**
  - [خارطة الطريق القديمة — خمس مراحل](docs/UNIFIED_ROADMAP_5_STAGES.md)
  - [خطة التنفيذ القديمة — 50 مهمة](docs/UNIFIED_50_TASK_EXECUTION_PLAN.md)
  - [لقطة النطاق القديم ذي أربعة مسارات — مرجع تاريخي](docs/UNIFIED_SCOPE_4_WORKSTREAMS_2026-11-26.md)
  - [خطة الدفعة القديمة ذات 15 مهمة — مستبدلة](docs/UNIFIED_BATCH_EXECUTION_PLAN.md)
- **مراجع S4/S5 — تصاميم ومتطلبات تاريخية غير نافذة:**
  - [متطلبات الوكلاء المتخصصين في AI Core — S4-02، أرشيف](docs/AI_CORE_SPECIALIZED_AGENT_REQUIREMENTS.md)
  - [مصفوفة أدوات وصلاحيات الوكلاء — S4-06، أرشيف](docs/AI_CORE_AGENT_TOOL_MATRIX.md)
  - [تصميم Model Gateway — S4-04، أرشيف](docs/AI_CORE_MODEL_GATEWAY_DESIGN.md)
  - [كتالوج عقود API بين المنتجات — S5-02، أرشيف](docs/PRODUCT_API_CONTRACT_CATALOG.md)
  - [تصميم هوية الخدمات والتفويض — S5-03، أرشيف](docs/SERVICE_IDENTITY_AND_DELEGATION_DESIGN.md)
  - [نموذج التفويض الموحد — S5-04، أرشيف](docs/UNIFIED_AUTHORIZATION_MODEL_DESIGN.md)
  - [تصميم تصنيف البيانات والاحتفاظ والخصوصية — S5-05، أرشيف](docs/DATA_CLASSIFICATION_AND_RETENTION_DESIGN.md)
- **سجلات Lumen وERP — تاريخية/ملغاة فقط:**
  - [مذكرة قرار ملكية الأسئلة والدروس في Lumen — تاريخي](docs/LUMEN_CONTENT_OWNERSHIP_DECISION_BRIEF.md)
  - [نقاط تدقيق الصلاحيات في Lumen — الجولات 1–7، تاريخية](docs/LUMEN_AUTHORIZATION_AUDIT_CHECKPOINT_20261117.md)
  - [نقطة تدقيق الصلاحيات الثانية في Lumen — تاريخية](docs/LUMEN_AUTHORIZATION_AUDIT_CHECKPOINT_2_20261117.md)
  - [نقطة تدقيق الصلاحيات الثالثة في Lumen — تاريخية](docs/LUMEN_AUTHORIZATION_AUDIT_CHECKPOINT_3_20261117.md)
  - [نقطة تدقيق الصلاحيات الرابعة في Lumen — تاريخية](docs/LUMEN_AUTHORIZATION_AUDIT_CHECKPOINT_4_20261117.md)
  - [نقطة تدقيق الصلاحيات الخامسة في Lumen — تاريخية](docs/LUMEN_AUTHORIZATION_AUDIT_CHECKPOINT_5_20261117.md)
  - [نقطة تدقيق الصلاحيات السادسة في Lumen — تاريخية](docs/LUMEN_AUTHORIZATION_AUDIT_CHECKPOINT_6_20261117.md)
  - [نقطة تدقيق الصلاحيات السابعة في Lumen — تاريخية](docs/LUMEN_AUTHORIZATION_AUDIT_CHECKPOINT_7_20261117.md)
  - [مستودع Lumen — سجل تاريخي فقط](https://github.com/HVA09/lumen-learning-platform)
  - [مستودع ERP Global Pro — سجل تاريخي فقط](https://github.com/HVA09/erp-global-pro)

## قاعدة مصدر الحقيقة

- كود كل مسار نشط: `main` في مستودعه، بعد التحقق من SHA الحالي.
- العمل غير المدمج: فرعه/PR الخاص به؛ لا يُعامل على أنه دخل `main`.
- الاختبارات: نتائج CI على نفس Commit المراد اعتماده.
- التشغيل: دليل فعلي مؤرخ من البيئة المستهدفة.
- التكاملات: عقود موثقة ومصرح بها للمسارات النشطة فقط.
- هذا المستودع: الحوكمة المشتركة والسجلات والفهارس واللقطات الأرشيفية.

## قواعد لا تُكسر

لا تدمج المستودعات، ولا تشارك قواعد البيانات، ولا تنقل أسراراً أو بيانات حقيقية إلى الأرشيف. لا تعتبر Snapshot الأرشيف نسخة حية. لا تحذف أو تعدّل الملفات التاريخية لإخفاء تعارض؛ أضف قرار مصالحة موثقاً. راجع سجل المهام والنطاق النشط قبل إنشاء عمل جديد حتى لا يتكرر أو يتعارض.

**آخر مراجعة لهذا الفهرس:** 8 ديسمبر 2026 — تحديث README وروابطه وتصنيف النطاق فقط؛ لا يعني إعادة فحص جميع مصادر المنتجات أو تنفيذ إصلاحات فيها.
