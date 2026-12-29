Last updated: 2026-12-24

# مكتبة aehf للغة APL

مكتبة aehf للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aehf`.

## التثبيت

```
عمار مكتبة تحميل aehf
```

أو من داخل مشروعك:

```apl
استورد aehf
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aehf`، فلازم تكون متسطبة:

```
pip install aehf
```

## الكلمات اللي بتضيفها

**45 عنصراً عربياً** (الدوال: 43، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ايهف_إحصاءات_اجريجات_اجريجات` | `aehf.stats.aggregate.aggregate` | دالة |
| `ايهف_إحصاءات_اجريجات_كاس_إحصاءات` | `aehf.stats.aggregate.CaseStats` | دالة |
| `ايهف_إحصاءات_سامبلينج_ويلسون_ينتيرفال` | `aehf.stats.sampling.wilson_interval` | دالة |
| `ايهف_إحصاءات_كومبار_كومبار_نتيجة` | `aehf.stats.compare.compare_result` | دالة |
| `ايهف_إحصاءات_كومبار_كومباريسون_نتيجة` | `aehf.stats.compare.ComparisonResult` | دالة |
| `ايهف_إحصاءات_كومبار_مكنيمار_تيست` | `aehf.stats.compare.mcnemar_test` | دالة |
| `ايهف_ادابتيرس_أساس_اجينت` | `aehf.adapters.base.Agent` | دالة |
| `ايهف_ادابتيرس_أساس_اجينت_شغّل` | `aehf.adapters.base.Agent.run` | دالة |
| `ايهف_ادابتيرس_انثروبيك_انثروبيك_ادابتير` | `aehf.adapters.anthropic.AnthropicAdapter` | دالة |
| `ايهف_ادابتيرس_انثروبيك_انثروبيك_ادابتير_شغّل` | `aehf.adapters.anthropic.AnthropicAdapter.run` | دالة |
| `ايهف_ادابتيرس_فاك_فاك_اجينت` | `aehf.adapters.fake.FakeAgent` | دالة |
| `ايهف_ادابتيرس_فاك_فاك_اجينت_شغّل` | `aehf.adapters.fake.FakeAgent.run` | دالة |
| `ايهف_ادابتيرس_وبيني_افتح_AI_ادابتير` | `aehf.adapters.openai.OpenAIAdapter` | دالة |
| `ايهف_ادابتيرس_وبيني_افتح_AI_ادابتير_شغّل` | `aehf.adapters.openai.OpenAIAdapter.run` | دالة |
| `ايهف_كلي_اجينت_تشويك` | `aehf.cli.AgentChoice` | دالة |
| `ايهف_كلي_بويلد_اجينت` | `aehf.cli.build_agent` | دالة |
| `ايهف_كلي_بويلد_جودج` | `aehf.cli.build_judge` | دالة |
| `ايهف_كلي_تول_تشويك` | `aehf.cli.ToolChoice` | دالة |
| `ايهف_كلي_جودج_تشويك` | `aehf.cli.JudgeChoice` | دالة |
| `ايهف_كلي_ديف` | `aehf.cli.diff` | دالة |
| `ايهف_كلي_شغّل` | `aehf.cli.run` | دالة |
| `ايهف_كلي_كاليبرات` | `aehf.cli.calibrate` | دالة |
| `ايهف_كلي_كومبار` | `aehf.cli.compare` | دالة |
| `ايهف_كلي_لابيل` | `aehf.cli.label` | دالة |
| `ايهف_كلي_يكسبورت_لابيلس` | `aehf.cli.export_labels` | دالة |
| `ايهف_كور_ترانسكريبت_ترانسكريبت` | `aehf.core.transcript.Transcript` | دالة |
| `ايهف_كور_ترانسكريبت_تول_استدعاء` | `aehf.core.transcript.ToolCall` | دالة |
| `ايهف_كور_ترانسكريبت_تيرميناتيون` | `aehf.core.transcript.Termination` | دالة |
| `ايهف_كور_ترانسكريبت_ستيب` | `aehf.core.transcript.Step` | دالة |
| `ايهف_كور_رونير_شغّل_سويت` | `aehf.core.runner.run_suite` | دالة |
| `ايهف_كور_رونير_شغّل_كاس` | `aehf.core.runner.run_case` | دالة |
| `ايهف_كور_ريسولتس_حمّل_سويت_نتيجة` | `aehf.core.results.load_suite_result` | دالة |
| `ايهف_كور_ريسولتس_ساف_سويت_نتيجة` | `aehf.core.results.save_suite_result` | دالة |
| `ايهف_كور_ريسولتس_سويت_نتيجة` | `aehf.core.results.SuiteResult` | دالة |
| `ايهف_كور_ريسولتس_فيرديكت` | `aehf.core.results.Verdict` | دالة |
| `ايهف_كور_ريسولتس_كاس_باسيد` | `aehf.core.results.case_passed` | دالة |
| `ايهف_كور_ريسولتس_كاس_نتيجة` | `aehf.core.results.CaseResult` | دالة |
| `ايهف_كور_كاس_تول_سبيك` | `aehf.core.case.ToolSpec` | دالة |
| `ايهف_كور_كاس_سوكسيس_كريتيريا` | `aehf.core.case.SuccessCriteria` | دالة |
| `ايهف_كور_كاس_سويت` | `aehf.core.case.Suite` | دالة |
| `ايهف_كور_كاس_يفال_كاس` | `aehf.core.case.EvalCase` | دالة |
| `ايهف_كور_لودير_حمّل_سويت` | `aehf.core.loader.load_suite` | دالة |
| `ايهف_كور_لودير_سويت_حمّل_خطأ` | `aehf.core.loader.SuiteLoadError` | دالة |
| `ايهف_ادابتيرس_وبيني_TYPE_تشيكينج` | `aehf.adapters.openai.TYPE_CHECKING` | ثابت |
| `ايهف_كلي_افتراضي_MODEL` | `aehf.cli.DEFAULT_MODEL` | ثابت |
