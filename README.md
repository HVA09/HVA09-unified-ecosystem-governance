# حوكمة المنظومة التقنية المتكاملة

هذا المستودع هو المرجع المركزي للنظام الموحد ذي **الأربعة مسارات فقط**: AI Chat App وERP وAI Core وUnified Ecosystem. مشروع Lumen والتعليم خارج النطاق بالكامل ويظلان مستقلين في مستودعهما وخطتهما. لا يحتوي هذا المستودع على كود المنتجات أو قواعد بياناتها، ولا يحل محل وثائق كل منتج.

## ابدأ من هنا

1. [الخطة المنظمة وخط الأساس للمسارات الأربعة](docs/UNIFIED_PLAN_INDEX_AND_BASELINE_4_WORKSTREAMS_2026-11-26.md)
2. [قرار النطاق الحاكم — استبعاد Lumen](docs/UNIFIED_SCOPE_4_WORKSTREAMS_2026-11-26.md)
3. [المرجع الرئيسي للحوكمة](docs/UNIFIED_ECOSYSTEM_MASTER_PLAN.md) — اقرأه مع تحديث النطاق الحاكم أعلاه.
4. [سجل المهام والتبعيات وحالات الإنجاز](docs/TASK_REGISTER.md)
5. [سجل القرارات المعتمدة](docs/DECISION_REGISTER.md)
6. [المعايير الهندسية المشتركة](docs/UNIFIED_ENGINEERING_STANDARDS.md)
7. [التعارضات والمصالحة](docs/CONFLICTS_AND_RECONCILIATION.md)
8. [فهرس الوثائق والنسخ المؤرشفة ومصادرها](docs/SOURCE_DOCUMENT_CATALOG.md)
9. [ملاحظات PRs والنقاشات الهندسية المهمة](docs/EXTERNAL_DISCUSSION_REGISTER.md)
10. [الأرشيف وقواعد النسخ](archive/README.md)
11. [جرد قدرات AI الحالية قبل بناء AI Core](docs/AI_CORE_CAPABILITY_INVENTORY.md)
12. [متطلبات الوكلاء المتخصصين في AI Core](docs/AI_CORE_SPECIALIZED_AGENT_REQUIREMENTS.md)
13. [مصفوفة أدوات وصلاحيات الوكلاء](docs/AI_CORE_AGENT_TOOL_MATRIX.md)
14. [سجل ملكية المنتجات وحدود التكامل](docs/PRODUCT_OWNERSHIP_AND_INTERFACE_CATALOG.md)
15. [كتالوج عقود API بين المنتجات](docs/PRODUCT_API_CONTRACT_CATALOG.md)
16. [تصميم Model Gateway وسجل النماذج](docs/AI_CORE_MODEL_GATEWAY_DESIGN.md)
17. [تصميم هوية الخدمات والتفويض](docs/SERVICE_IDENTITY_AND_DELEGATION_DESIGN.md)
18. [تصميم تصنيف البيانات والاحتفاظ والخصوصية](docs/DATA_CLASSIFICATION_AND_RETENTION_DESIGN.md)
19. [نموذج التفويض الموحد RBAC/ABAC](docs/UNIFIED_AUTHORIZATION_MODEL_DESIGN.md)
20. [سجل المراجعات الأمنية والهندسية لـ AI Chat App](docs/AI_CHAT_APP_SECURITY_ENGINEERING_AUDIT_REGISTER_AR.md)
21. [مصالحة الترقيم والتوثيق 1–256](docs/NUMBERED_SERIES_RECONCILIATION_1_256_AR.md)

> **وثائق تاريخية غير نشطة:** خارطة المراحل الخمس القديمة وخطة الخمسين مهمة محفوظتان للتاريخ فقط، ولا توجهان التنفيذ الحالي. لا تُحوّل الخطة القديمة آلياً إلى 40 مهمة.

## قاعدة مصدر الحقيقة

- كود كل منتج: `main` في مستودعه، بعد التحقق من SHA الحالي.
- العمل غير المدمج: الفرع/PR الخاص به، مع إبقائه منفصلاً عن حالة `main`.
- الاختبارات: CI على نفس Commit المراد اعتماده.
- التشغيل: دليل فعلي مؤرخ من البيئة المستهدفة.
- التكامل بين المنتجات: عقود API موثقة وإصدارات واضحة.
- هذا المستودع: الحوكمة المشتركة والسجلات والفهارس واللقطات الأرشيفية.

## مستودعات المسارات

- [AI Chat App](https://github.com/HVA09/ai-chat-app)
- [ERP Global Pro](https://github.com/HVA09/erp-global-pro)

لا يُدرج مستودع Lumen ضمن النظام الموحد؛ يبقى مستقلاً تماماً.

## قواعد لا تُكسر

لا تدمج المستودعات، ولا تشارك قواعد البيانات، ولا تنقل أسراراً أو بيانات حقيقية إلى الأرشيف. لا تعتبر Snapshot الأرشيف نسخة حية. لا تحذف أو تعدّل الملفات التاريخية لإخفاء تعارض؛ أضف قرار مصالحة موثقاً. راجع سجل المهام قبل إنشاء عمل جديد حتى لا يتكرر أو يتعارض.
