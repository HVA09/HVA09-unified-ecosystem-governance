# خطة قياس تكلفة AI وهوامش الربح (COGS)

- تاريخ: 2026-12-25
- مستودع التطبيق المرجعي: [HVA09/ai-chat-app](https://github.com/HVA09/ai-chat-app)
- SHA المرجعي للتطبيق: `aa8c16471894a83de3b2cc123413b4208e374907`
- النوع: تصميم قياس تجاري ومراجعة مصدرية؛ لا يتضمن تغييراً في كود التطبيق أو إعدادات الأسعار.
- الحالة: مقترح قياس، لا تُستخدم أرقامه لتسعير عميل قبل إدخال بيانات فعلية.

## 1. ما هو متاح في المصدر

### سجل الاستخدام

نموذج `ai-backend/app/models/usage_log.py` يسجل:
- user_id وworkspace_id وapi_key_id
- endpoint وprovider وmodel
- latency_ms
- input_tokens وoutput_tokens
- created_at

ولا يحتوي النموذج الحالي على:
- تكلفة محسوبة محفوظة لكل طلب.
- نسخة/معرف سجل الأسعار الذي استُخدم عند الحساب.
- عملة/رسوم مزود الفوترة الفعلية أو معرف فاتورة المزود.
- تفاصيل تكلفة embeddings أو reranking أو أدوات/بحث خارجي أو التخزين أو البريد.
- تكلفة دعم العميل أو الاستضافة المخصصة المنسوبة للمستأجر.

### حساب التكلفة

الخدمة `ai-backend/app/services/ai_cost.py` تقرأ `AI_PRICING_JSON` وتحسب التكلفة من عدد الرموز وأسعار لكل مليون token. عند عدم وجود provider/model rate ترجع `None` بدلاً من افتراض سعر.

ملاحظة سلامة مالية مهمة للمراجعة الهندسية:
- حقول السعر المفقودة داخل rate object تتحول حالياً إلى 0 عبر `value.get(..., 0)`.
- التحويل إلى float وحده لا يثبت أن السعر محدود finite أو غير سالب.
- لذلك يجب عدم تفسير نتيجة صفرية كدليل على أن الطلب مجاني؛ يلزم التحقق من اكتمال الأسعار وصحتها، وإظهار حالة UNKNOWN عندما تكون غير مكتملة.
- لا تغير هذه الخطة سلوك التطبيق؛ توصي باختبارات تحقق قبل الاعتماد التجاري.

### الاستخدام الحالي في Billing

مسار `GET /billing/usage` يعرض نافذة 24 ساعة وعدد الطلبات والرموز. هذا ملخص استخدام، وليس تقرير تكلفة أو هامش ربح. لا يجوز استخدامه وحده لحساب سعر الاشتراك.

## 2. تعريف وحدة القياس

الوحدة التجارية الأساسية هي **العميل/المستأجر لكل شهر فوترة**، مع القدرة على التفصيل إلى workspace وAPI key وprovider وmodel واليوم.

لكل عميل يجب حساب:

`AI COGS = model input + model output + embeddings + reranking + tool/search charges + provider-specific surcharges`

ثم:

`Service COGS = AI COGS + storage + egress + database/cache/compute allocation + email + payment fees + support allocation`

`Gross Profit = Net Revenue - Service COGS`

`Gross Margin % = Gross Profit / Net Revenue × 100`

افصل الضرائب والخصومات والمرتجعات عن صافي الإيراد وفق المعالجة المحاسبية والقانونية المعتمدة. لا تخلط إيرادات بيع القالب لمرة واحدة مع MRR/ARR.

## 3. سجل الأسعار الموثوق

ينبغي أن يكون لكل سعر:
- provider وmodel canonical ID.
- input_per_million وoutput_per_million.
- currency (USD في النسخة الأولى).
- effective_from وeffective_to.
- source_url أو فاتورة/إشعار رسمي محفوظ.
- captured_at وreviewed_by.
- price_version immutable ID.
- تمييز cached input / batch / realtime / image/audio pricing عندما تختلف.
- حالة active / expired / pending verification.

قواعد:
1. لا سعر افتراضي لموديل مجهول.
2. لا rate ناقص يتحول إلى 0.
3. لا أسعار NaN أو Infinity أو سالبة.
4. عند غياب السعر، التكلفة UNKNOWN ويُستبعد السجل من هامش الربح المؤكد مع إظهاره في نسبة التغطية.
5. لا تُعاد كتابة price version تاريخية؛ أضف إصداراً جديداً مع effective date.
6. لا تستخدم أسعاراً منشورة من الذاكرة؛ خزّن المصدر وتاريخ التحقق.

## 4. حقول القياس المقترحة

لا تُضاف هذه الحقول إلى قاعدة البيانات قبل تصميم migration ومراجعة تأثير الخصوصية والحجم:

| الحقل | الغرض |
|---|---|
| request_id / idempotency_key | منع ازدواج احتساب الطلب |
| tenant_id / workspace_id | توزيع التكلفة على العميل |
| provider / model | تحديد مزود الخدمة |
| input_tokens / output_tokens | قياس token usage |
| cached_input_tokens | فصل تكلفة cached input عند دعمها |
| embedding_units / tool_units | تكاليف غير chat completion |
| price_version_id | إعادة إنتاج الحساب التاريخي |
| input_cost_usd / output_cost_usd | تكلفة تقديرية محفوظة |
| cost_status | known / unknown / reconciled |
| provider_invoice_reference | مطابقة الفاتورة دون تخزين أسرار |
| occurred_at / rated_at | زمن الطلب وزمن تسعيره |

لا تخزن prompts أو مخرجات المستخدم بغرض المحاسبة. استخدم معرفات غير حساسة وتجميعات مع صلاحيات محدودة وسياسة احتفاظ.

## 5. المطابقة مع الفواتير الفعلية

شهرياً ولكل provider:
1. استخرج UsageLog المجمّع حسب provider/model/day.
2. احسب التكلفة التقديرية باستخدام price_version الساري وقت الطلب.
3. استورد إجمالي الفاتورة أو usage export الرسمي للمزود.
4. قارن التقدير بالفاتورة حسب العملة والفترة ونوع الاستخدام.
5. فسّر فروقات cached tokens، minimum charges، retries، failed requests، taxes، credits، rounding.
6. سجل variance ونسبة التغطية ومن اعتمد التسوية.
7. لا تعتمد هامش الربح إذا كانت تغطية بيانات التكلفة ناقصة أو variance غير مفسر.

`Reconciliation variance % = (Estimated COGS - Provider billed COGS) / Provider billed COGS × 100`

عند صفر billed COGS، اعرض variance كغير قابل للحساب ولا تقسم على صفر.

## 6. نموذج جدول شهري

| البند | الكمية | التكلفة USD | مصدر الإثبات |
|---|---:|---:|---|
| AI input tokens | TBD | TBD | Usage export + price version |
| AI output tokens | TBD | TBD | Usage export + price version |
| Embeddings / reranking | TBD | TBD | Provider invoice |
| Tool / web search | TBD | TBD | Provider invoice |
| Object storage | TBD GB-month | TBD | Storage invoice/metrics |
| Egress | TBD GB | TBD | Cloud invoice |
| Compute / database / cache | allocation TBD | TBD | Cloud invoice + allocation policy |
| Email | TBD messages | TBD | Email provider invoice |
| Payment processing | TBD transactions | TBD | Payment settlement |
| Support allocation | TBD hours | TBD | Time tracking |
| **Total Service COGS** | — | **TBD** | Reconciled evidence |
| Net subscription revenue | — | TBD | Billing ledger |
| Gross profit | — | TBD | Revenue - COGS |
| Gross margin | — | TBD% | GP / revenue |

لا تملأ TBD بتقديرات غير موثقة. ابدأ بعميل تجريبي واحد ومجموعة استخدام اصطناعية لاختبار خط الأنابيب، ثم استبدلها ببيانات فعلية مصرح بها.

## 7. تحويل التكلفة إلى باقات

لكل باقة:
- حد استخدام شامل قابل للفهم.
- fair-use policy معلنة.
- overage pricing واضح ومحدد.
- سقف إنفاق/تنبيه للعميل.
- هامش حماية لتقلب أسعار المزودين.
- منع استهلاك غير محدود إذا كانت تكلفة AI متغيرة.
- لا تبيع Enterprise بسعر ثابت قبل قياس workload ممثل وعقد provider.

صيغة اختبار داخلية:

`Minimum sustainable price = expected monthly service COGS / (1 - target gross margin)`

هذه صيغة حسابية داخلية، ولا تعني أن target gross margin محدد مسبقاً. اختر الهدف بعد قياس الدعم والاستضافة والمنافسة واستعداد العملاء للدفع.

## 8. بوابات القبول قبل نشر الأسعار

- [ ] Rate catalog موثق المصدر والتاريخ ومراجع من شخص مخول.
- [ ] اختبارات تمنع missing/negative/NaN/Infinity rates.
- [ ] حالات unknown لا تظهر كتكلفة صفرية.
- [ ] قياس input/output/cached tokens حسب إمكانات المزود.
- [ ] ربط كل usage record بنسخة أسعار immutable.
- [ ] منع duplicate charging عند retries/idempotency.
- [ ] مطابقة فاتورة مزود واحدة على الأقل لدورة كاملة.
- [ ] قياس التخزين والـegress والبريد والدفع والحوسبة.
- [ ] تقرير COGS لكل عميل/باقة مع نسبة التغطية.
- [ ] مراجعة الخصوصية والاحتفاظ وصلاحيات التقارير.
- [ ] اختبار حد الإنفاق والتنبيه والإيقاف الآمن.
- [ ] مراجعة الأسعار مع بيانات عملاء تجريبيين قبل النشر.

## 9. خطة التنفيذ المقترحة

### المرحلة 1 — دون تغيير قاعدة البيانات
- جرد providers/models المفعلة فعلياً.
- توثيق مصدر الأسعار وتاريخها.
- التحقق من إعداد AI_PRICING_JSON في كل بيئة مصرح بها دون كشف القيم السرية.
- بناء spreadsheet/CSV داخلي لقياس تكلفة مجموعة استخدام تجريبية.

### المرحلة 2 — تصميم تقني
- تصميم immutable price catalog.
- تصميم cost ledger منفصل عن UsageLog أو extension متوافق.
- تصميم idempotency والتسوية والتقارير.
- تحديد صلاحيات قراءة التقارير وسياسة الاحتفاظ.

### المرحلة 3 — تنفيذ واختبارات
- اختبارات rates غير الصالحة والمفقودة.
- اختبارات التسعير التاريخي بعد تغير الأسعار.
- اختبارات duplicate/retry.
- اختبارات reconciliation مع فاتورة عينة.
- مراجعة migrations والـquery performance.

### المرحلة 4 — تجربة تجارية
- عميل تجريبي واحد أو workload اصطناعي أولاً.
- مراقبة COGS يومياً ومطابقة المزود شهرياً.
- اعتماد الباقات بعد توفر شهر قياس كامل على الأقل، ويفضل أكثر من دورة عند تغير الاستخدام.

## 10. قرار التسعير الحالي

- لا نثبت Starter/Professional/Business/Enterprise كسعر نهائي الآن.
- تبقى نطاقات الأسعار فرضيات مقابلات فقط.
- لا نعلن AI usage included بلا حد واضح.
- لا نعلن هامش ربح أو تكلفة لكل عميل قبل مطابقة الفاتورة.
- لا نستخدم zero-cost عند غياب السعر.
- لا نضيف secrets أو مفاتيح API أو فواتير تحتوي بيانات شخصية إلى المستودع.

**المخرج المطلوب قبل اعتماد الأسعار:** تقرير COGS يغطي مزود AI واحداً على الأقل، شهر استخدام كامل، تخزيناً وبنية تحتية، ومطابقة مع فاتورة فعلية.
