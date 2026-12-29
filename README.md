Last updated: 2026-12-07

# مكتبة sysv_ipc للغة APL

مكتبة sysv_ipc للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sysv_ipc`.

## التثبيت

```
عمار مكتبة تحميل sysv_ipc
```

أو من داخل مشروعك:

```apl
استورد sysv_ipc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sysv_ipc`، فلازم تكون متسطبة:

```
pip install sysv_ipc
```

## الكلمات اللي بتضيفها

**43 عنصراً عربياً** (الدوال: 28، الثوابت: 15).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيسف_يبك_اتاتش` | `sysv_ipc.attach` | دالة |
| `سيسف_يبك_احذف_سيمافور` | `sysv_ipc.remove_semaphore` | دالة |
| `سيسف_يبك_احذف_شاريد_ميموري` | `sysv_ipc.remove_shared_memory` | دالة |
| `سيسف_يبك_احذف_ميساج_كويوي` | `sysv_ipc.remove_message_queue` | دالة |
| `سيسف_يبك_بوسي_خطأ` | `sysv_ipc.BusyError` | دالة |
| `سيسف_يبك_بيرميسيونس_خطأ` | `sysv_ipc.PermissionsError` | دالة |
| `سيسف_يبك_خطأ` | `sysv_ipc.Error` | دالة |
| `سيسف_يبك_سيمافور` | `sysv_ipc.Semaphore` | دالة |
| `سيسف_يبك_سيمافور_P` | `sysv_ipc.Semaphore.P` | دالة |
| `سيسف_يبك_سيمافور_V` | `sysv_ipc.Semaphore.V` | دالة |
| `سيسف_يبك_سيمافور_Z` | `sysv_ipc.Semaphore.Z` | دالة |
| `سيسف_يبك_سيمافور_احذف` | `sysv_ipc.Semaphore.remove` | دالة |
| `سيسف_يبك_سيمافور_اكوير` | `sysv_ipc.Semaphore.acquire` | دالة |
| `سيسف_يبك_سيمافور_ريليس` | `sysv_ipc.Semaphore.release` | دالة |
| `سيسف_يبك_شاريد_ميموري` | `sysv_ipc.SharedMemory` | دالة |
| `سيسف_يبك_شاريد_ميموري_اتاتش` | `sysv_ipc.SharedMemory.attach` | دالة |
| `سيسف_يبك_شاريد_ميموري_احذف` | `sysv_ipc.SharedMemory.remove` | دالة |
| `سيسف_يبك_شاريد_ميموري_اقرأ` | `sysv_ipc.SharedMemory.read` | دالة |
| `سيسف_يبك_شاريد_ميموري_اكتب` | `sysv_ipc.SharedMemory.write` | دالة |
| `سيسف_يبك_شاريد_ميموري_ديتاتش` | `sysv_ipc.SharedMemory.detach` | دالة |
| `سيسف_يبك_فتوك` | `sysv_ipc.ftok` | دالة |
| `سيسف_يبك_ميساج_كويوي` | `sysv_ipc.MessageQueue` | دالة |
| `سيسف_يبك_ميساج_كويوي_احذف` | `sysv_ipc.MessageQueue.remove` | دالة |
| `سيسف_يبك_ميساج_كويوي_ريسيف` | `sysv_ipc.MessageQueue.receive` | دالة |
| `سيسف_يبك_ميساج_كويوي_سيند` | `sysv_ipc.MessageQueue.send` | دالة |
| `سيسف_يبك_نوت_اتاتشيد_خطأ` | `sysv_ipc.NotAttachedError` | دالة |
| `سيسف_يبك_يكسيستينتيال_خطأ` | `sysv_ipc.ExistentialError` | دالة |
| `سيسف_يبك_ينتيرنال_خطأ` | `sysv_ipc.InternalError` | دالة |
| `سيسف_يبك_IPC_CREAT` | `sysv_ipc.IPC_CREAT` | ثابت |
| `سيسف_يبك_IPC_CREX` | `sysv_ipc.IPC_CREX` | ثابت |
| `سيسف_يبك_IPC_EXCL` | `sysv_ipc.IPC_EXCL` | ثابت |
| `سيسف_يبك_IPC_بريفات` | `sysv_ipc.IPC_PRIVATE` | ثابت |
| `سيسف_يبك_KEY_MAX` | `sysv_ipc.KEY_MAX` | ثابت |
| `سيسف_يبك_KEY_MIN` | `sysv_ipc.KEY_MIN` | ثابت |
| `سيسف_يبك_PAGE_SIZE` | `sysv_ipc.PAGE_SIZE` | ثابت |
| `سيسف_يبك_SHM_REMAP` | `sysv_ipc.SHM_REMAP` | ثابت |
| `سيسف_يبك_SHM_RND` | `sysv_ipc.SHM_RND` | ثابت |
| `سيسف_يبك_SHM_ردونلي` | `sysv_ipc.SHM_RDONLY` | ثابت |
| `سيسف_يبك_SHM_نوريسيرف` | `sysv_ipc.SHM_NORESERVE` | ثابت |
| `سيسف_يبك_SHM_هوجيتلب` | `sysv_ipc.SHM_HUGETLB` | ثابت |
| `سيسف_يبك_سيمافور_VALUE_MAX` | `sysv_ipc.SEMAPHORE_VALUE_MAX` | ثابت |
| `سيسف_يبك_سيمافور_مهلة_سوبورتيد` | `sysv_ipc.SEMAPHORE_TIMEOUT_SUPPORTED` | ثابت |
| `سيسف_يبك_فيرسيون` | `sysv_ipc.VERSION` | ثابت |
