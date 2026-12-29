Last updated: 2026-12-06

# مكتبة pyprctl للغة APL

مكتبة pyprctl للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyprctl`.

## التثبيت

```
عمار مكتبة تحميل pyprctl
```

أو من داخل مشروعك:

```apl
استورد pyprctl
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyprctl`، فلازم تكون متسطبة:

```
pip install pyprctl
```

## الكلمات اللي بتضيفها

**100 عنصراً عربياً** (الدوال: 52، الثوابت: 48).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيبركتل_فسيد_جيتفسجيد` | `pyprctl.fsid.getfsgid` | دالة |
| `بيبركتل_فسيد_جيتفسويد` | `pyprctl.fsid.getfsuid` | دالة |
| `بيبركتل_فسيد_سيتفسجيد` | `pyprctl.fsid.setfsgid` | دالة |
| `بيبركتل_فسيد_سيتفسويد` | `pyprctl.fsid.setfsuid` | دالة |
| `بيبركتل_في_بركتل` | `pyprctl.ffi.prctl` | دالة |
| `بيبركتل_في_بويلد_وسيرور` | `pyprctl.ffi.build_oserror` | دالة |
| `بيبركتل_في_سيس_سيتجراوبس` | `pyprctl.ffi.sys_setgroups` | دالة |
| `بيبركتل_في_سيس_سيتريسجيد` | `pyprctl.ffi.sys_setresgid` | دالة |
| `بيبركتل_في_سيس_سيتريسويد` | `pyprctl.ffi.sys_setresuid` | دالة |
| `بيبركتل_في_سيس_يكسيت` | `pyprctl.ffi.sys_exit` | دالة |
| `بيبركتل_كابس_جلب_سيكوريبيتس` | `pyprctl.caps.get_securebits` | دالة |
| `بيبركتل_كابس_سكوبيد_يفيكتيف_كابس` | `pyprctl.caps.scoped_effective_caps` | دالة |
| `بيبركتل_كابس_سيكبيتس` | `pyprctl.caps.Secbits` | دالة |
| `بيبركتل_كابس_ضبط_سيكوريبيتس` | `pyprctl.caps.set_securebits` | دالة |
| `بيبركتل_كابس_كاب` | `pyprctl.caps.Cap` | دالة |
| `بيبركتل_كابس_كاب_امبينت_امسح_كل` | `pyprctl.caps.cap_ambient_clear_all` | دالة |
| `بيبركتل_كابس_كاب_امبينت_بروب` | `pyprctl.caps.cap_ambient_probe` | دالة |
| `بيبركتل_كابس_كاب_امبينت_ريس` | `pyprctl.caps.cap_ambient_raise` | دالة |
| `بيبركتل_كابس_كاب_امبينت_سوبورتيد` | `pyprctl.caps.cap_ambient_supported` | دالة |
| `بيبركتل_كابس_كاب_امبينت_لوير` | `pyprctl.caps.cap_ambient_lower` | دالة |
| `بيبركتل_كابس_كاب_امبينت_هل_ضبط` | `pyprctl.caps.cap_ambient_is_set` | دالة |
| `بيبركتل_كابس_كاب_بروب_سوبورتيد` | `pyprctl.caps.Cap.probe_supported` | دالة |
| `بيبركتل_كابس_كاب_حالة` | `pyprctl.caps.CapState` | دالة |
| `بيبركتل_كابس_كاب_حالة_انسخ` | `pyprctl.caps.CapState.copy` | دالة |
| `بيبركتل_كابس_كاب_حالة_جلب_فور_بيد` | `pyprctl.caps.CapState.get_for_pid` | دالة |
| `بيبركتل_كابس_كاب_حالة_جلب_كورينت` | `pyprctl.caps.CapState.get_current` | دالة |
| `بيبركتل_كابس_كاب_حالة_ضبط_كورينت` | `pyprctl.caps.CapState.set_current` | دالة |
| `بيبركتل_كابس_كاب_حالة_فروم_نص` | `pyprctl.caps.CapState.from_text` | دالة |
| `بيبركتل_كابس_كاب_ضبط_يدس` | `pyprctl.caps.cap_set_ids` | دالة |
| `بيبركتل_كابس_كاب_فروم_اسم` | `pyprctl.caps.Cap.from_name` | دالة |
| `بيبركتل_كابس_كاب_هل_سوبورتيد` | `pyprctl.caps.Cap.is_supported` | دالة |
| `بيبركتل_كابس_كابسيت_أسقط` | `pyprctl.caps.capbset_drop` | دالة |
| `بيبركتل_كابس_كابسيت_اقرأ` | `pyprctl.caps.capbset_read` | دالة |
| `بيبركتل_كابس_كابسيت_بروب` | `pyprctl.caps.capbset_probe` | دالة |
| `بيبركتل_ملف_كابس_ملف_كابس` | `pyprctl.file_caps.FileCaps` | دالة |
| `بيبركتل_ملف_كابس_ملف_كابس_احذف_فور_ملف` | `pyprctl.file_caps.FileCaps.remove_for_file` | دالة |
| `بيبركتل_ملف_كابس_ملف_كابس_انسخ` | `pyprctl.file_caps.FileCaps.copy` | دالة |
| `بيبركتل_ملف_كابس_ملف_كابس_جلب_فور_ملف` | `pyprctl.file_caps.FileCaps.get_for_file` | دالة |
| `بيبركتل_ملف_كابس_ملف_كابس_ضبط_فور_ملف` | `pyprctl.file_caps.FileCaps.set_for_file` | دالة |
| `بيبركتل_ملف_كابس_ملف_كابس_فروم_نص` | `pyprctl.file_caps.FileCaps.from_text` | دالة |
| `بيبركتل_ميسك_MCE_كيل_بوليسي` | `pyprctl.misc.MCEKillPolicy` | دالة |
| `بيبركتل_ميسك_تيمينج_ميثود` | `pyprctl.misc.TimingMethod` | دالة |
| `بيبركتل_ميسك_جلب_اسم` | `pyprctl.misc.get_name` | دالة |
| `بيبركتل_ميسك_جلب_بديثسيج` | `pyprctl.misc.get_pdeathsig` | دالة |
| `بيبركتل_ميسك_جلب_تيمينج` | `pyprctl.misc.get_timing` | دالة |
| `بيبركتل_ميسك_جلب_مك_كيل` | `pyprctl.misc.get_mce_kill` | دالة |
| `بيبركتل_ميسك_ضبط_اسم` | `pyprctl.misc.set_name` | دالة |
| `بيبركتل_ميسك_ضبط_بديثسيج` | `pyprctl.misc.set_pdeathsig` | دالة |
| `بيبركتل_ميسك_ضبط_تيمينج` | `pyprctl.misc.set_timing` | دالة |
| `بيبركتل_ميسك_ضبط_سيكومب_نمط_صارم` | `pyprctl.misc.set_seccomp_mode_strict` | دالة |
| `بيبركتل_ميسك_ضبط_مك_كيل` | `pyprctl.misc.set_mce_kill` | دالة |
| `بيبركتل_ميسك_ضبط_نو_جديد_بريفس` | `pyprctl.misc.set_no_new_privs` | دالة |
| `بيبركتل_فسيد_UGID_MAX` | `pyprctl.fsid.UGID_MAX` | ثابت |
| `بيبركتل_في_PR_CAP_امبينت` | `pyprctl.ffi.PR_CAP_AMBIENT` | ثابت |
| `بيبركتل_في_PR_CAP_امبينت_CLEAR_ALL` | `pyprctl.ffi.PR_CAP_AMBIENT_CLEAR_ALL` | ثابت |
| `بيبركتل_في_PR_CAP_امبينت_IS_SET` | `pyprctl.ffi.PR_CAP_AMBIENT_IS_SET` | ثابت |
| `بيبركتل_في_PR_CAP_امبينت_LOWER` | `pyprctl.ffi.PR_CAP_AMBIENT_LOWER` | ثابت |
| `بيبركتل_في_PR_CAP_امبينت_RAISE` | `pyprctl.ffi.PR_CAP_AMBIENT_RAISE` | ثابت |
| `بيبركتل_في_PR_GET_CHILD_سوبريبير` | `pyprctl.ffi.PR_GET_CHILD_SUBREAPER` | ثابت |
| `بيبركتل_في_PR_GET_NAME` | `pyprctl.ffi.PR_GET_NAME` | ثابت |
| `بيبركتل_في_PR_GET_NO_NEW_PRIVS` | `pyprctl.ffi.PR_GET_NO_NEW_PRIVS` | ثابت |
| `بيبركتل_في_PR_GET_بديثسيج` | `pyprctl.ffi.PR_GET_PDEATHSIG` | ثابت |
| `بيبركتل_في_PR_GET_تيميرسلاك` | `pyprctl.ffi.PR_GET_TIMERSLACK` | ثابت |
| `بيبركتل_في_PR_GET_تيمينج` | `pyprctl.ffi.PR_GET_TIMING` | ثابت |
| `بيبركتل_في_PR_GET_دومبابل` | `pyprctl.ffi.PR_GET_DUMPABLE` | ثابت |
| `بيبركتل_في_PR_GET_سيكوريبيتس` | `pyprctl.ffi.PR_GET_SECUREBITS` | ثابت |
| `بيبركتل_في_PR_GET_سيكومب` | `pyprctl.ffi.PR_GET_SECCOMP` | ثابت |
| `بيبركتل_في_PR_GET_كيبكابس` | `pyprctl.ffi.PR_GET_KEEPCAPS` | ثابت |
| `بيبركتل_في_PR_MCE_KILL` | `pyprctl.ffi.PR_MCE_KILL` | ثابت |
| `بيبركتل_في_PR_MCE_KILL_CLEAR` | `pyprctl.ffi.PR_MCE_KILL_CLEAR` | ثابت |
| `بيبركتل_في_PR_MCE_KILL_EARLY` | `pyprctl.ffi.PR_MCE_KILL_EARLY` | ثابت |
| `بيبركتل_في_PR_MCE_KILL_GET` | `pyprctl.ffi.PR_MCE_KILL_GET` | ثابت |
| `بيبركتل_في_PR_MCE_KILL_LATE` | `pyprctl.ffi.PR_MCE_KILL_LATE` | ثابت |
| `بيبركتل_في_PR_MCE_KILL_SET` | `pyprctl.ffi.PR_MCE_KILL_SET` | ثابت |
| `بيبركتل_في_PR_MCE_KILL_افتراضي` | `pyprctl.ffi.PR_MCE_KILL_DEFAULT` | ثابت |
| `بيبركتل_في_PR_SET_CHILD_سوبريبير` | `pyprctl.ffi.PR_SET_CHILD_SUBREAPER` | ثابت |
| `بيبركتل_في_PR_SET_NAME` | `pyprctl.ffi.PR_SET_NAME` | ثابت |
| `بيبركتل_في_PR_SET_NO_NEW_PRIVS` | `pyprctl.ffi.PR_SET_NO_NEW_PRIVS` | ثابت |
| `بيبركتل_في_PR_SET_بديثسيج` | `pyprctl.ffi.PR_SET_PDEATHSIG` | ثابت |
| `بيبركتل_في_PR_SET_تيميرسلاك` | `pyprctl.ffi.PR_SET_TIMERSLACK` | ثابت |
| `بيبركتل_في_PR_SET_تيمينج` | `pyprctl.ffi.PR_SET_TIMING` | ثابت |
| `بيبركتل_في_PR_SET_دومبابل` | `pyprctl.ffi.PR_SET_DUMPABLE` | ثابت |
| `بيبركتل_في_PR_SET_سيكوريبيتس` | `pyprctl.ffi.PR_SET_SECUREBITS` | ثابت |
| `بيبركتل_في_PR_SET_سيكومب` | `pyprctl.ffi.PR_SET_SECCOMP` | ثابت |
| `بيبركتل_في_PR_SET_كيبكابس` | `pyprctl.ffi.PR_SET_KEEPCAPS` | ثابت |
| `بيبركتل_في_PR_تيمينج_تيميستامب` | `pyprctl.ffi.PR_TIMING_TIMESTAMP` | ثابت |
| `بيبركتل_في_PR_تيمينج_ستاتيستيكال` | `pyprctl.ffi.PR_TIMING_STATISTICAL` | ثابت |
| `بيبركتل_في_PR_كابسيت_DROP` | `pyprctl.ffi.PR_CAPBSET_DROP` | ثابت |
| `بيبركتل_في_PR_كابسيت_READ` | `pyprctl.ffi.PR_CAPBSET_READ` | ثابت |
| `بيبركتل_في_VFS_CAP_FLAGS_MASK` | `pyprctl.ffi.VFS_CAP_FLAGS_MASK` | ثابت |
| `بيبركتل_في_VFS_CAP_FLAGS_يفيكتيف` | `pyprctl.ffi.VFS_CAP_FLAGS_EFFECTIVE` | ثابت |
| `بيبركتل_في_VFS_CAP_ريفيسيون_1` | `pyprctl.ffi.VFS_CAP_REVISION_1` | ثابت |
| `بيبركتل_في_VFS_CAP_ريفيسيون_2` | `pyprctl.ffi.VFS_CAP_REVISION_2` | ثابت |
| `بيبركتل_في_VFS_CAP_ريفيسيون_3` | `pyprctl.ffi.VFS_CAP_REVISION_3` | ثابت |
| `بيبركتل_في_VFS_CAP_ريفيسيون_MASK` | `pyprctl.ffi.VFS_CAP_REVISION_MASK` | ثابت |
| `بيبركتل_في_XATTR_CAPS_SZ_1` | `pyprctl.ffi.XATTR_CAPS_SZ_1` | ثابت |
| `بيبركتل_في_XATTR_CAPS_SZ_2` | `pyprctl.ffi.XATTR_CAPS_SZ_2` | ثابت |
| `بيبركتل_في_XATTR_CAPS_SZ_3` | `pyprctl.ffi.XATTR_CAPS_SZ_3` | ثابت |
| `بيبركتل_في_XATTR_NAME_CAPS` | `pyprctl.ffi.XATTR_NAME_CAPS` | ثابت |
| `بيبركتل_في_سيكومب_MODE_صارم` | `pyprctl.ffi.SECCOMP_MODE_STRICT` | ثابت |
