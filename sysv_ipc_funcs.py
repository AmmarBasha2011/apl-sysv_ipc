"""مولّد تلقائياً — مكتبة sysv_ipc لـ APL.

مكتبة sysv_ipc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sysv_ipc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SYSV_IPC_FUNCS = {
    "سيسف_يبك_اتاتش": "sysv_ipc.attach",
    "سيسف_يبك_احذف_سيمافور": "sysv_ipc.remove_semaphore",
    "سيسف_يبك_احذف_شاريد_ميموري": "sysv_ipc.remove_shared_memory",
    "سيسف_يبك_احذف_ميساج_كويوي": "sysv_ipc.remove_message_queue",
    "سيسف_يبك_بوسي_خطأ": "sysv_ipc.BusyError",
    "سيسف_يبك_بيرميسيونس_خطأ": "sysv_ipc.PermissionsError",
    "سيسف_يبك_خطأ": "sysv_ipc.Error",
    "سيسف_يبك_سيمافور": "sysv_ipc.Semaphore",
    "سيسف_يبك_سيمافور_P": "sysv_ipc.Semaphore.P",
    "سيسف_يبك_سيمافور_V": "sysv_ipc.Semaphore.V",
    "سيسف_يبك_سيمافور_Z": "sysv_ipc.Semaphore.Z",
    "سيسف_يبك_سيمافور_احذف": "sysv_ipc.Semaphore.remove",
    "سيسف_يبك_سيمافور_اكوير": "sysv_ipc.Semaphore.acquire",
    "سيسف_يبك_سيمافور_ريليس": "sysv_ipc.Semaphore.release",
    "سيسف_يبك_شاريد_ميموري": "sysv_ipc.SharedMemory",
    "سيسف_يبك_شاريد_ميموري_اتاتش": "sysv_ipc.SharedMemory.attach",
    "سيسف_يبك_شاريد_ميموري_احذف": "sysv_ipc.SharedMemory.remove",
    "سيسف_يبك_شاريد_ميموري_اقرأ": "sysv_ipc.SharedMemory.read",
    "سيسف_يبك_شاريد_ميموري_اكتب": "sysv_ipc.SharedMemory.write",
    "سيسف_يبك_شاريد_ميموري_ديتاتش": "sysv_ipc.SharedMemory.detach",
    "سيسف_يبك_فتوك": "sysv_ipc.ftok",
    "سيسف_يبك_ميساج_كويوي": "sysv_ipc.MessageQueue",
    "سيسف_يبك_ميساج_كويوي_احذف": "sysv_ipc.MessageQueue.remove",
    "سيسف_يبك_ميساج_كويوي_ريسيف": "sysv_ipc.MessageQueue.receive",
    "سيسف_يبك_ميساج_كويوي_سيند": "sysv_ipc.MessageQueue.send",
    "سيسف_يبك_نوت_اتاتشيد_خطأ": "sysv_ipc.NotAttachedError",
    "سيسف_يبك_يكسيستينتيال_خطأ": "sysv_ipc.ExistentialError",
    "سيسف_يبك_ينتيرنال_خطأ": "sysv_ipc.InternalError",
}

SYSV_IPC_CONSTS = {
    "سيسف_يبك_IPC_CREAT": "sysv_ipc.IPC_CREAT",
    "سيسف_يبك_IPC_CREX": "sysv_ipc.IPC_CREX",
    "سيسف_يبك_IPC_EXCL": "sysv_ipc.IPC_EXCL",
    "سيسف_يبك_IPC_بريفات": "sysv_ipc.IPC_PRIVATE",
    "سيسف_يبك_KEY_MAX": "sysv_ipc.KEY_MAX",
    "سيسف_يبك_KEY_MIN": "sysv_ipc.KEY_MIN",
    "سيسف_يبك_PAGE_SIZE": "sysv_ipc.PAGE_SIZE",
    "سيسف_يبك_SHM_REMAP": "sysv_ipc.SHM_REMAP",
    "سيسف_يبك_SHM_RND": "sysv_ipc.SHM_RND",
    "سيسف_يبك_SHM_ردونلي": "sysv_ipc.SHM_RDONLY",
    "سيسف_يبك_SHM_نوريسيرف": "sysv_ipc.SHM_NORESERVE",
    "سيسف_يبك_SHM_هوجيتلب": "sysv_ipc.SHM_HUGETLB",
    "سيسف_يبك_سيمافور_VALUE_MAX": "sysv_ipc.SEMAPHORE_VALUE_MAX",
    "سيسف_يبك_سيمافور_مهلة_سوبورتيد": "sysv_ipc.SEMAPHORE_TIMEOUT_SUPPORTED",
    "سيسف_يبك_فيرسيون": "sysv_ipc.VERSION",
}

IMPORT_MODULES = ['sysv_ipc']
IMPORT_CHECK = r"(?<![\w.])(?:sysv_ipc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SYSV_IPC_HELP = [
    "# sysv_ipc - مكتبة sysv_ipc للغة APL",
]

_SYSV_IPC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sysv_ipc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SYSV_IPC_CONSTS:
        return SYSV_IPC_CONSTS[word]
    if word in SYSV_IPC_FUNCS:
        return SYSV_IPC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SYSV_IPC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SYSV_IPC_TOKEN.sub(_sysv_ipc_replace, text)
