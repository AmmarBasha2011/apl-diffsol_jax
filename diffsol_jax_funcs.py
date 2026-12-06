"""مولّد تلقائياً — مكتبة diffsol_jax لـ APL.

مكتبة diffsol_jax للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية diffsol_jax، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DIFFSOL_JAX_FUNCS = {
    "ديفسول_جاكس_بروبليم_ODE_بروبليم": "diffsol_jax.problem.ODEProblem",
    "ديفسول_جاكس_بروبليم_ODE_بروبليم_سولف": "diffsol_jax.problem.ODEProblem.solve",
    "ديفسول_جاكس_سولفير_نوع_ود_سولفير_نوع": "diffsol_jax.solver_type.OdeSolverType",
    "ديفسول_جاكس_سولفير_نوع_ود_سولفير_نوع_كويرك": "diffsol_jax.solver_type.OdeSolverType.coerce",
    "ديفسول_جاكس_لويرينج_قيمة": "diffsol_jax.lowering.Value",
    "ديفسول_جاكس_لويرينج_قيمة_ريف": "diffsol_jax.lowering.Value.ref",
    "ديفسول_جاكس_لويرينج_لويرينج": "diffsol_jax.lowering.Lowering",
    "ديفسول_جاكس_لويرينج_لويرينج_بيند": "diffsol_jax.lowering.Lowering.bind",
    "ديفسول_جاكس_لويرينج_لويرينج_بيند_كونست": "diffsol_jax.lowering.Lowering.bind_const",
    "ديفسول_جاكس_لويرينج_لويرينج_ريسولف": "diffsol_jax.lowering.Lowering.resolve",
    "ديفسول_جاكس_لويرينج_لويرينج_فريش": "diffsol_jax.lowering.Lowering.fresh",
    "ديفسول_جاكس_لويرينج_لويرينج_لوير_يقنس": "diffsol_jax.lowering.Lowering.lower_eqns",
    "ديفسول_جاكس_لويرينج_لويرينج_يميت": "diffsol_jax.lowering.Lowering.emit",
    "ديفسول_جاكس_لويرينج_ماك_ديفسل_صف": "diffsol_jax.lowering.make_diffsl_tuple",
}

DIFFSOL_JAX_CONSTS = {
    "ديفسول_جاكس_سولفير_نوع_ود_سولفير_نوع_BDF": "diffsol_jax.solver_type.OdeSolverType.BDF",
    "ديفسول_جاكس_سولفير_نوع_ود_سولفير_نوع_TR_BDF2": "diffsol_jax.solver_type.OdeSolverType.TR_BDF2",
    "ديفسول_جاكس_سولفير_نوع_ود_سولفير_نوع_تسيت45": "diffsol_jax.solver_type.OdeSolverType.TSIT45",
    "ديفسول_جاكس_سولفير_نوع_ود_سولفير_نوع_يسديرك34": "diffsol_jax.solver_type.OdeSolverType.ESDIRK34",
    "ديفسول_جاكس_سينسيتيفيتي_TYPE_تشيكينج": "diffsol_jax.sensitivity.TYPE_CHECKING",
}

IMPORT_MODULES = ['diffsol_jax', 'diffsol_jax.lowering', 'diffsol_jax.problem', 'diffsol_jax.sensitivity', 'diffsol_jax.solver_type']
IMPORT_CHECK = r"(?<![\w.])(?:diffsol_jax)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DIFFSOL_JAX_HELP = [
    "# diffsol_jax - مكتبة diffsol_jax للغة APL",
]

_DIFFSOL_JAX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _diffsol_jax_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DIFFSOL_JAX_CONSTS:
        return DIFFSOL_JAX_CONSTS[word]
    if word in DIFFSOL_JAX_FUNCS:
        return DIFFSOL_JAX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DIFFSOL_JAX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DIFFSOL_JAX_TOKEN.sub(_diffsol_jax_replace, text)
