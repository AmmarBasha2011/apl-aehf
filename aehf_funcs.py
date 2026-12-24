"""مولّد تلقائياً — مكتبة aehf لـ APL.

مكتبة aehf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aehf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AEHF_FUNCS = {
    "ايهف_إحصاءات_اجريجات_اجريجات": "aehf.stats.aggregate.aggregate",
    "ايهف_إحصاءات_اجريجات_كاس_إحصاءات": "aehf.stats.aggregate.CaseStats",
    "ايهف_إحصاءات_سامبلينج_ويلسون_ينتيرفال": "aehf.stats.sampling.wilson_interval",
    "ايهف_إحصاءات_كومبار_كومبار_نتيجة": "aehf.stats.compare.compare_result",
    "ايهف_إحصاءات_كومبار_كومباريسون_نتيجة": "aehf.stats.compare.ComparisonResult",
    "ايهف_إحصاءات_كومبار_مكنيمار_تيست": "aehf.stats.compare.mcnemar_test",
    "ايهف_ادابتيرس_أساس_اجينت": "aehf.adapters.base.Agent",
    "ايهف_ادابتيرس_أساس_اجينت_شغّل": "aehf.adapters.base.Agent.run",
    "ايهف_ادابتيرس_انثروبيك_انثروبيك_ادابتير": "aehf.adapters.anthropic.AnthropicAdapter",
    "ايهف_ادابتيرس_انثروبيك_انثروبيك_ادابتير_شغّل": "aehf.adapters.anthropic.AnthropicAdapter.run",
    "ايهف_ادابتيرس_فاك_فاك_اجينت": "aehf.adapters.fake.FakeAgent",
    "ايهف_ادابتيرس_فاك_فاك_اجينت_شغّل": "aehf.adapters.fake.FakeAgent.run",
    "ايهف_ادابتيرس_وبيني_افتح_AI_ادابتير": "aehf.adapters.openai.OpenAIAdapter",
    "ايهف_ادابتيرس_وبيني_افتح_AI_ادابتير_شغّل": "aehf.adapters.openai.OpenAIAdapter.run",
    "ايهف_كلي_اجينت_تشويك": "aehf.cli.AgentChoice",
    "ايهف_كلي_بويلد_اجينت": "aehf.cli.build_agent",
    "ايهف_كلي_بويلد_جودج": "aehf.cli.build_judge",
    "ايهف_كلي_تول_تشويك": "aehf.cli.ToolChoice",
    "ايهف_كلي_جودج_تشويك": "aehf.cli.JudgeChoice",
    "ايهف_كلي_ديف": "aehf.cli.diff",
    "ايهف_كلي_شغّل": "aehf.cli.run",
    "ايهف_كلي_كاليبرات": "aehf.cli.calibrate",
    "ايهف_كلي_كومبار": "aehf.cli.compare",
    "ايهف_كلي_لابيل": "aehf.cli.label",
    "ايهف_كلي_يكسبورت_لابيلس": "aehf.cli.export_labels",
    "ايهف_كور_ترانسكريبت_ترانسكريبت": "aehf.core.transcript.Transcript",
    "ايهف_كور_ترانسكريبت_تول_استدعاء": "aehf.core.transcript.ToolCall",
    "ايهف_كور_ترانسكريبت_تيرميناتيون": "aehf.core.transcript.Termination",
    "ايهف_كور_ترانسكريبت_ستيب": "aehf.core.transcript.Step",
    "ايهف_كور_رونير_شغّل_سويت": "aehf.core.runner.run_suite",
    "ايهف_كور_رونير_شغّل_كاس": "aehf.core.runner.run_case",
    "ايهف_كور_ريسولتس_حمّل_سويت_نتيجة": "aehf.core.results.load_suite_result",
    "ايهف_كور_ريسولتس_ساف_سويت_نتيجة": "aehf.core.results.save_suite_result",
    "ايهف_كور_ريسولتس_سويت_نتيجة": "aehf.core.results.SuiteResult",
    "ايهف_كور_ريسولتس_فيرديكت": "aehf.core.results.Verdict",
    "ايهف_كور_ريسولتس_كاس_باسيد": "aehf.core.results.case_passed",
    "ايهف_كور_ريسولتس_كاس_نتيجة": "aehf.core.results.CaseResult",
    "ايهف_كور_كاس_تول_سبيك": "aehf.core.case.ToolSpec",
    "ايهف_كور_كاس_سوكسيس_كريتيريا": "aehf.core.case.SuccessCriteria",
    "ايهف_كور_كاس_سويت": "aehf.core.case.Suite",
    "ايهف_كور_كاس_يفال_كاس": "aehf.core.case.EvalCase",
    "ايهف_كور_لودير_حمّل_سويت": "aehf.core.loader.load_suite",
    "ايهف_كور_لودير_سويت_حمّل_خطأ": "aehf.core.loader.SuiteLoadError",
}

AEHF_CONSTS = {
    "ايهف_ادابتيرس_وبيني_TYPE_تشيكينج": "aehf.adapters.openai.TYPE_CHECKING",
    "ايهف_كلي_افتراضي_MODEL": "aehf.cli.DEFAULT_MODEL",
}

IMPORT_MODULES = ['aehf', 'aehf.adapters.anthropic', 'aehf.adapters.base', 'aehf.adapters.fake', 'aehf.adapters.openai', 'aehf.cli', 'aehf.core.case', 'aehf.core.loader', 'aehf.core.results', 'aehf.core.runner', 'aehf.core.transcript', 'aehf.stats.aggregate', 'aehf.stats.compare', 'aehf.stats.sampling']
IMPORT_CHECK = r"(?<![\w.])(?:aehf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AEHF_HELP = [
    "# aehf - مكتبة aehf للغة APL",
]

_AEHF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aehf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AEHF_CONSTS:
        return AEHF_CONSTS[word]
    if word in AEHF_FUNCS:
        return AEHF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AEHF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AEHF_TOKEN.sub(_aehf_replace, text)
