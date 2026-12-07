"""مولّد تلقائياً — مكتبة runexp لـ APL.

مكتبة runexp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية runexp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RUNEXP_FUNCS = {
    "رونيكسب_إعداد_ملف_إلى_قاموس": "runexp.config_file.to_dict",
    "رونيكسب_إعداد_ملف_اسيس_موتوالي_يكسكلوسيف": "runexp.config_file.assess_mutually_exclusive",
    "رونيكسب_إعداد_ملف_اعكس_اضمم": "runexp.config_file.reverse_zip",
    "رونيكسب_إعداد_ملف_اقرأ_إعداد": "runexp.config_file.read_config",
    "رونيكسب_إعداد_ملف_اكتب_إعداد": "runexp.config_file.write_config",
    "رونيكسب_إعداد_ملف_بريب_بارسير": "runexp.config_file.prep_parser",
    "رونيكسب_إعداد_ملف_تري_كاست": "runexp.config_file.try_cast",
    "رونيكسب_إعداد_ملف_تكرار_سويب": "runexp.config_file.iter_sweep",
    "رونيكسب_إعداد_ملف_تيبيد_قاموس_ليك": "runexp.config_file.TypedDictLike",
    "رونيكسب_إعداد_ملف_تيبيد_قاموس_ليك_2": "runexp.config_file.typed_dict_like",
    "رونيكسب_إعداد_ملف_جلب_ارجس": "runexp.config_file.get_args",
    "رونيكسب_إعداد_ملف_رونيكسب_مولتي": "runexp.config_file.runexp_multi",
    "رونيكسب_إعداد_ملف_رونيكسب_مين": "runexp.config_file.runexp_main",
    "رونيكسب_إعداد_ملف_ريبر_استدعاء": "runexp.config_file.repr_call",
    "رونيكسب_إعداد_ملف_سانيتيز": "runexp.config_file.sanitize",
    "رونيكسب_إعداد_ملف_سوبيرسيت_سويب_جراوبس": "runexp.config_file.superset_sweep_groups",
    "رونيكسب_إعداد_ملف_شغّل_سويب": "runexp.config_file.run_sweep",
    "رونيكسب_إعداد_ملف_شغّل_نو_سويب": "runexp.config_file.run_no_sweep",
    "رونيكسب_ارجبارس_أضف_سويب": "runexp.argparse.add_sweep",
    "رونيكسب_ارجبارس_بارس": "runexp.argparse.parse",
    "رونيكسب_ارجبارس_بروهيبيت_بريفيكس": "runexp.argparse.prohibit_prefix",
    "رونيكسب_ارجبارس_بويلد_بارام": "runexp.argparse.build_param",
    "رونيكسب_ارجبارس_بويلد_كوماند": "runexp.argparse.build_command",
    "رونيكسب_ارجبارس_تشيك_اكتيون": "runexp.argparse.check_action",
    "رونيكسب_ارجبارس_تكرار_سويب": "runexp.argparse.iter_sweep",
    "رونيكسب_ارجبارس_جلب_بيثون_رأس_أعلام": "runexp.argparse.get_python_head_flags",
    "رونيكسب_ارجبارس_سكيب_شغّل_يكسب": "runexp.argparse.SkipRunExp",
    "رونيكسب_ارجبارس_سويب_اس_قاموس": "runexp.argparse.sweep_as_dict",
    "رونيكسب_ارجبارس_سويب_قيم": "runexp.argparse.sweep_values",
    "رونيكسب_ارجبارس_شغّل_سويب": "runexp.argparse.run_sweep",
    "رونيكسب_ارجبارس_شغّل_نو_سويب": "runexp.argparse.run_no_sweep",
    "رونيكسب_ارجبارس_ماك_رونيكسب_بارسير": "runexp.argparse.make_runexp_parser",
    "رونيكسب_بارسير_وتيلس_أضف_رونيكسب_ارجس": "runexp.parser_utils.add_runexp_args",
    "رونيكسب_بارسير_وتيلس_احذف_رونيكسب_ارجس": "runexp.parser_utils.remove_runexp_args",
    "رونيكسب_بارسير_وتيلس_خيارات": "runexp.parser_utils.Options",
    "رونيكسب_بارسير_وتيلس_خيارات_كل_ديست_بريفيكسيس": "runexp.parser_utils.Options.all_dest_prefixes",
    "رونيكسب_بارسير_وتيلس_شغّل_يكسب_حالة": "runexp.parser_utils.RunExpState",
    "رونيكسب_بارسير_وتيلس_شغّل_يكسب_حالة_اسحب_حالة": "runexp.parser_utils.RunExpState.pop_state",
    "رونيكسب_بارسير_وتيلس_شغّل_يكسب_حالة_فاليد_جوب_اوت_دير": "runexp.parser_utils.RunExpState.valid_job_out_dir",
    "رونيكسب_دري_شغّل_دري_شغّل": "runexp.dry_run.DryRun",
    "رونيكسب_دري_شغّل_دري_شغّل_برينت": "runexp.dry_run.DryRun.print",
    "رونيكسب_سلورم_وتيلس_اكتب_جوب_ملف": "runexp.slurm_utils.write_job_file",
    "رونيكسب_سلورم_وتيلس_جوب_مسار": "runexp.slurm_utils.job_path",
    "رونيكسب_سلورم_وتيلس_حمّل_تيمبلات": "runexp.slurm_utils.load_template",
    "رونيكسب_سلورم_وتيلس_شغّل_سباتش": "runexp.slurm_utils.run_sbatch",
    "رونيكسب_سلورم_وتيلس_شغّل_سلورم": "runexp.slurm_utils.run_slurm",
    "رونيكسب_سلورم_وتيلس_شغّل_سلورم_اري": "runexp.slurm_utils.run_slurm_array",
    "رونيكسب_سلورم_وتيلس_فريد": "runexp.slurm_utils.unique",
    "رونيكسب_سلورم_ينف_SLURM_ينف": "runexp.slurm_env.SLURMEnv",
    "رونيكسب_سلورم_ينف_SLURM_ينف_اري_بوس_طول": "runexp.slurm_env.SLURMEnv.array_pos_len",
    "رونيكسب_سلورم_ينف_SLURM_ينف_اري_تاسك_أدنى": "runexp.slurm_env.SLURMEnv.array_task_min",
    "رونيكسب_سلورم_ينف_SLURM_ينف_اري_تاسك_أقصى": "runexp.slurm_env.SLURMEnv.array_task_max",
    "رونيكسب_سلورم_ينف_SLURM_ينف_اري_تاسك_عدد": "runexp.slurm_env.SLURMEnv.array_task_count",
    "رونيكسب_سلورم_ينف_SLURM_ينف_اري_تاسك_يد": "runexp.slurm_env.SLURMEnv.array_task_id",
    "رونيكسب_سلورم_ينف_SLURM_ينف_اري_جوب_يد": "runexp.slurm_env.SLURMEnv.array_job_id",
    "رونيكسب_سلورم_ينف_SLURM_ينف_جوب_يد": "runexp.slurm_env.SLURMEnv.job_id",
    "رونيكسب_سلورم_ينف_SLURM_ينف_هل_اري": "runexp.slurm_env.SLURMEnv.is_array",
    "رونيكسب_سلورم_ينف_SLURM_ينف_هل_ران_حسب_سلورم": "runexp.slurm_env.SLURMEnv.is_ran_by_slurm",
    "رونيكسب_شغّل_بروك_استدعاء_فن": "runexp.run_proc.call_fn",
    "رونيكسب_شغّل_بروك_شغّل_كوماند": "runexp.run_proc.run_command",
    "رونيكسب_شغّل_بروك_شغّل_مولتي": "runexp.run_proc.run_multi",
    "رونيكسب_وتيلس_ونيكسبيكتيد_خطأ": "runexp.utils.unexpected_error",
    "رونيكسب_ينفيرونمينت_ينف": "runexp.environment.env",
    "رونيكسب_ينفيرونمينت_ينف_ماك_يكسيكوتيون_كونتيكست": "runexp.environment.env.make_execution_context",
    "رونيكسب_ينفيرونمينت_ينف_هل_يكسيكوتيون_كونتيكست": "runexp.environment.env.is_execution_context",
    "رونيكسب_ينفيرونمينت_ينف_يكسيكوتيون_مفتاح": "runexp.environment.env.execution_key",
    "رونيكسب_ينفيرونمينت_ينف_يكسيكوتيون_ينف_دكت": "runexp.environment.env.execution_env_dct",
    "رونيكسب_ينفيرونمينت_ينف_يكسيكوتيون_ينف_نص": "runexp.environment.env.execution_env_str",
    "رونيكسب_ينفيرونمينت_ينف_ينفوكاتيون_مفتاح": "runexp.environment.env.invocation_key",
}

RUNEXP_CONSTS = {
}

IMPORT_MODULES = ['runexp', 'runexp.argparse', 'runexp.config_file', 'runexp.dry_run', 'runexp.environment', 'runexp.parser_utils', 'runexp.run_proc', 'runexp.slurm_env', 'runexp.slurm_utils', 'runexp.utils']
IMPORT_CHECK = r"(?<![\w.])(?:runexp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RUNEXP_HELP = [
    "# runexp - مكتبة runexp للغة APL",
]

_RUNEXP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _runexp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RUNEXP_CONSTS:
        return RUNEXP_CONSTS[word]
    if word in RUNEXP_FUNCS:
        return RUNEXP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RUNEXP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RUNEXP_TOKEN.sub(_runexp_replace, text)
