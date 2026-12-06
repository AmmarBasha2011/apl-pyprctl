"""مولّد تلقائياً — مكتبة pyprctl لـ APL.

مكتبة pyprctl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyprctl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYPRCTL_FUNCS = {
    "بيبركتل_فسيد_جيتفسجيد": "pyprctl.fsid.getfsgid",
    "بيبركتل_فسيد_جيتفسويد": "pyprctl.fsid.getfsuid",
    "بيبركتل_فسيد_سيتفسجيد": "pyprctl.fsid.setfsgid",
    "بيبركتل_فسيد_سيتفسويد": "pyprctl.fsid.setfsuid",
    "بيبركتل_في_بركتل": "pyprctl.ffi.prctl",
    "بيبركتل_في_بويلد_وسيرور": "pyprctl.ffi.build_oserror",
    "بيبركتل_في_سيس_سيتجراوبس": "pyprctl.ffi.sys_setgroups",
    "بيبركتل_في_سيس_سيتريسجيد": "pyprctl.ffi.sys_setresgid",
    "بيبركتل_في_سيس_سيتريسويد": "pyprctl.ffi.sys_setresuid",
    "بيبركتل_في_سيس_يكسيت": "pyprctl.ffi.sys_exit",
    "بيبركتل_كابس_جلب_سيكوريبيتس": "pyprctl.caps.get_securebits",
    "بيبركتل_كابس_سكوبيد_يفيكتيف_كابس": "pyprctl.caps.scoped_effective_caps",
    "بيبركتل_كابس_سيكبيتس": "pyprctl.caps.Secbits",
    "بيبركتل_كابس_ضبط_سيكوريبيتس": "pyprctl.caps.set_securebits",
    "بيبركتل_كابس_كاب": "pyprctl.caps.Cap",
    "بيبركتل_كابس_كاب_امبينت_امسح_كل": "pyprctl.caps.cap_ambient_clear_all",
    "بيبركتل_كابس_كاب_امبينت_بروب": "pyprctl.caps.cap_ambient_probe",
    "بيبركتل_كابس_كاب_امبينت_ريس": "pyprctl.caps.cap_ambient_raise",
    "بيبركتل_كابس_كاب_امبينت_سوبورتيد": "pyprctl.caps.cap_ambient_supported",
    "بيبركتل_كابس_كاب_امبينت_لوير": "pyprctl.caps.cap_ambient_lower",
    "بيبركتل_كابس_كاب_امبينت_هل_ضبط": "pyprctl.caps.cap_ambient_is_set",
    "بيبركتل_كابس_كاب_بروب_سوبورتيد": "pyprctl.caps.Cap.probe_supported",
    "بيبركتل_كابس_كاب_حالة": "pyprctl.caps.CapState",
    "بيبركتل_كابس_كاب_حالة_انسخ": "pyprctl.caps.CapState.copy",
    "بيبركتل_كابس_كاب_حالة_جلب_فور_بيد": "pyprctl.caps.CapState.get_for_pid",
    "بيبركتل_كابس_كاب_حالة_جلب_كورينت": "pyprctl.caps.CapState.get_current",
    "بيبركتل_كابس_كاب_حالة_ضبط_كورينت": "pyprctl.caps.CapState.set_current",
    "بيبركتل_كابس_كاب_حالة_فروم_نص": "pyprctl.caps.CapState.from_text",
    "بيبركتل_كابس_كاب_ضبط_يدس": "pyprctl.caps.cap_set_ids",
    "بيبركتل_كابس_كاب_فروم_اسم": "pyprctl.caps.Cap.from_name",
    "بيبركتل_كابس_كاب_هل_سوبورتيد": "pyprctl.caps.Cap.is_supported",
    "بيبركتل_كابس_كابسيت_أسقط": "pyprctl.caps.capbset_drop",
    "بيبركتل_كابس_كابسيت_اقرأ": "pyprctl.caps.capbset_read",
    "بيبركتل_كابس_كابسيت_بروب": "pyprctl.caps.capbset_probe",
    "بيبركتل_ملف_كابس_ملف_كابس": "pyprctl.file_caps.FileCaps",
    "بيبركتل_ملف_كابس_ملف_كابس_احذف_فور_ملف": "pyprctl.file_caps.FileCaps.remove_for_file",
    "بيبركتل_ملف_كابس_ملف_كابس_انسخ": "pyprctl.file_caps.FileCaps.copy",
    "بيبركتل_ملف_كابس_ملف_كابس_جلب_فور_ملف": "pyprctl.file_caps.FileCaps.get_for_file",
    "بيبركتل_ملف_كابس_ملف_كابس_ضبط_فور_ملف": "pyprctl.file_caps.FileCaps.set_for_file",
    "بيبركتل_ملف_كابس_ملف_كابس_فروم_نص": "pyprctl.file_caps.FileCaps.from_text",
    "بيبركتل_ميسك_MCE_كيل_بوليسي": "pyprctl.misc.MCEKillPolicy",
    "بيبركتل_ميسك_تيمينج_ميثود": "pyprctl.misc.TimingMethod",
    "بيبركتل_ميسك_جلب_اسم": "pyprctl.misc.get_name",
    "بيبركتل_ميسك_جلب_بديثسيج": "pyprctl.misc.get_pdeathsig",
    "بيبركتل_ميسك_جلب_تيمينج": "pyprctl.misc.get_timing",
    "بيبركتل_ميسك_جلب_مك_كيل": "pyprctl.misc.get_mce_kill",
    "بيبركتل_ميسك_ضبط_اسم": "pyprctl.misc.set_name",
    "بيبركتل_ميسك_ضبط_بديثسيج": "pyprctl.misc.set_pdeathsig",
    "بيبركتل_ميسك_ضبط_تيمينج": "pyprctl.misc.set_timing",
    "بيبركتل_ميسك_ضبط_سيكومب_نمط_صارم": "pyprctl.misc.set_seccomp_mode_strict",
    "بيبركتل_ميسك_ضبط_مك_كيل": "pyprctl.misc.set_mce_kill",
    "بيبركتل_ميسك_ضبط_نو_جديد_بريفس": "pyprctl.misc.set_no_new_privs",
}

PYPRCTL_CONSTS = {
    "بيبركتل_فسيد_UGID_MAX": "pyprctl.fsid.UGID_MAX",
    "بيبركتل_في_PR_CAP_امبينت": "pyprctl.ffi.PR_CAP_AMBIENT",
    "بيبركتل_في_PR_CAP_امبينت_CLEAR_ALL": "pyprctl.ffi.PR_CAP_AMBIENT_CLEAR_ALL",
    "بيبركتل_في_PR_CAP_امبينت_IS_SET": "pyprctl.ffi.PR_CAP_AMBIENT_IS_SET",
    "بيبركتل_في_PR_CAP_امبينت_LOWER": "pyprctl.ffi.PR_CAP_AMBIENT_LOWER",
    "بيبركتل_في_PR_CAP_امبينت_RAISE": "pyprctl.ffi.PR_CAP_AMBIENT_RAISE",
    "بيبركتل_في_PR_GET_CHILD_سوبريبير": "pyprctl.ffi.PR_GET_CHILD_SUBREAPER",
    "بيبركتل_في_PR_GET_NAME": "pyprctl.ffi.PR_GET_NAME",
    "بيبركتل_في_PR_GET_NO_NEW_PRIVS": "pyprctl.ffi.PR_GET_NO_NEW_PRIVS",
    "بيبركتل_في_PR_GET_بديثسيج": "pyprctl.ffi.PR_GET_PDEATHSIG",
    "بيبركتل_في_PR_GET_تيميرسلاك": "pyprctl.ffi.PR_GET_TIMERSLACK",
    "بيبركتل_في_PR_GET_تيمينج": "pyprctl.ffi.PR_GET_TIMING",
    "بيبركتل_في_PR_GET_دومبابل": "pyprctl.ffi.PR_GET_DUMPABLE",
    "بيبركتل_في_PR_GET_سيكوريبيتس": "pyprctl.ffi.PR_GET_SECUREBITS",
    "بيبركتل_في_PR_GET_سيكومب": "pyprctl.ffi.PR_GET_SECCOMP",
    "بيبركتل_في_PR_GET_كيبكابس": "pyprctl.ffi.PR_GET_KEEPCAPS",
    "بيبركتل_في_PR_MCE_KILL": "pyprctl.ffi.PR_MCE_KILL",
    "بيبركتل_في_PR_MCE_KILL_CLEAR": "pyprctl.ffi.PR_MCE_KILL_CLEAR",
    "بيبركتل_في_PR_MCE_KILL_EARLY": "pyprctl.ffi.PR_MCE_KILL_EARLY",
    "بيبركتل_في_PR_MCE_KILL_GET": "pyprctl.ffi.PR_MCE_KILL_GET",
    "بيبركتل_في_PR_MCE_KILL_LATE": "pyprctl.ffi.PR_MCE_KILL_LATE",
    "بيبركتل_في_PR_MCE_KILL_SET": "pyprctl.ffi.PR_MCE_KILL_SET",
    "بيبركتل_في_PR_MCE_KILL_افتراضي": "pyprctl.ffi.PR_MCE_KILL_DEFAULT",
    "بيبركتل_في_PR_SET_CHILD_سوبريبير": "pyprctl.ffi.PR_SET_CHILD_SUBREAPER",
    "بيبركتل_في_PR_SET_NAME": "pyprctl.ffi.PR_SET_NAME",
    "بيبركتل_في_PR_SET_NO_NEW_PRIVS": "pyprctl.ffi.PR_SET_NO_NEW_PRIVS",
    "بيبركتل_في_PR_SET_بديثسيج": "pyprctl.ffi.PR_SET_PDEATHSIG",
    "بيبركتل_في_PR_SET_تيميرسلاك": "pyprctl.ffi.PR_SET_TIMERSLACK",
    "بيبركتل_في_PR_SET_تيمينج": "pyprctl.ffi.PR_SET_TIMING",
    "بيبركتل_في_PR_SET_دومبابل": "pyprctl.ffi.PR_SET_DUMPABLE",
    "بيبركتل_في_PR_SET_سيكوريبيتس": "pyprctl.ffi.PR_SET_SECUREBITS",
    "بيبركتل_في_PR_SET_سيكومب": "pyprctl.ffi.PR_SET_SECCOMP",
    "بيبركتل_في_PR_SET_كيبكابس": "pyprctl.ffi.PR_SET_KEEPCAPS",
    "بيبركتل_في_PR_تيمينج_تيميستامب": "pyprctl.ffi.PR_TIMING_TIMESTAMP",
    "بيبركتل_في_PR_تيمينج_ستاتيستيكال": "pyprctl.ffi.PR_TIMING_STATISTICAL",
    "بيبركتل_في_PR_كابسيت_DROP": "pyprctl.ffi.PR_CAPBSET_DROP",
    "بيبركتل_في_PR_كابسيت_READ": "pyprctl.ffi.PR_CAPBSET_READ",
    "بيبركتل_في_VFS_CAP_FLAGS_MASK": "pyprctl.ffi.VFS_CAP_FLAGS_MASK",
    "بيبركتل_في_VFS_CAP_FLAGS_يفيكتيف": "pyprctl.ffi.VFS_CAP_FLAGS_EFFECTIVE",
    "بيبركتل_في_VFS_CAP_ريفيسيون_1": "pyprctl.ffi.VFS_CAP_REVISION_1",
    "بيبركتل_في_VFS_CAP_ريفيسيون_2": "pyprctl.ffi.VFS_CAP_REVISION_2",
    "بيبركتل_في_VFS_CAP_ريفيسيون_3": "pyprctl.ffi.VFS_CAP_REVISION_3",
    "بيبركتل_في_VFS_CAP_ريفيسيون_MASK": "pyprctl.ffi.VFS_CAP_REVISION_MASK",
    "بيبركتل_في_XATTR_CAPS_SZ_1": "pyprctl.ffi.XATTR_CAPS_SZ_1",
    "بيبركتل_في_XATTR_CAPS_SZ_2": "pyprctl.ffi.XATTR_CAPS_SZ_2",
    "بيبركتل_في_XATTR_CAPS_SZ_3": "pyprctl.ffi.XATTR_CAPS_SZ_3",
    "بيبركتل_في_XATTR_NAME_CAPS": "pyprctl.ffi.XATTR_NAME_CAPS",
    "بيبركتل_في_سيكومب_MODE_صارم": "pyprctl.ffi.SECCOMP_MODE_STRICT",
}

IMPORT_MODULES = ['pyprctl', 'pyprctl.caps', 'pyprctl.ffi', 'pyprctl.file_caps', 'pyprctl.fsid', 'pyprctl.misc']
IMPORT_CHECK = r"(?<![\w.])(?:pyprctl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYPRCTL_HELP = [
    "# pyprctl - مكتبة pyprctl للغة APL",
]

_PYPRCTL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyprctl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYPRCTL_CONSTS:
        return PYPRCTL_CONSTS[word]
    if word in PYPRCTL_FUNCS:
        return PYPRCTL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYPRCTL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYPRCTL_TOKEN.sub(_pyprctl_replace, text)
