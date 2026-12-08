"""مولّد تلقائياً — مكتبة vmware_fusion_py لـ APL.

مكتبة vmware_fusion_py للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vmware_fusion_py، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VMWARE_FUSION_PY_FUNCS = {
    "فموار_فوسيون_بي_فمريست_VM_ريست": "vmware_fusion_py.vmrest.VMRest",
    "فموار_فوسيون_بي_فمريست_VM_ريست_اوث_خطأ": "vmware_fusion_py.vmrest.VMRestAuthError",
    "فموار_فوسيون_بي_فمريست_VM_ريست_خطأ": "vmware_fusion_py.vmrest.VMRestError",
    "فموار_فوسيون_بي_فمريست_VM_ريست_سيرفير_خطأ": "vmware_fusion_py.vmrest.VMRestServerError",
    "فموار_فوسيون_بي_فمريست_VM_ريست_كونفليكت_خطأ": "vmware_fusion_py.vmrest.VMRestConflictError",
    "فموار_فوسيون_بي_فمريست_VM_ريست_كونيكتيون_خطأ": "vmware_fusion_py.vmrest.VMRestConnectionError",
    "فموار_فوسيون_بي_فمريست_VM_ريست_نوت_فاوند_خطأ": "vmware_fusion_py.vmrest.VMRestNotFoundError",
    "فموار_فوسيون_بي_فمريست_VM_ريست_ينفاليد_بارام_خطأ": "vmware_fusion_py.vmrest.VMRestInvalidParamError",
    "فموار_فوسيون_بي_فمكلي_V_موار_CLI": "vmware_fusion_py.vmcli.VMwareCLI",
    "فموار_فوسيون_بي_فموار_V_موار": "vmware_fusion_py.vmware.VMware",
    "فموار_فوسيون_بي_فموار_V_موار_أضف_شاريد_فولدير": "vmware_fusion_py.vmware.VMware.add_shared_folder",
    "فموار_فوسيون_بي_فموار_V_موار_أضف_نيتورك_ادابتير": "vmware_fusion_py.vmware.VMware.add_network_adapter",
    "فموار_فوسيون_بي_فموار_V_موار_إنشاء_تيمب_ملف_ين_جويست": "vmware_fusion_py.vmware.VMware.create_temp_file_in_guest",
    "فموار_فوسيون_بي_فموار_V_موار_إنشاء_ديريكتوري_ين_جويست": "vmware_fusion_py.vmware.VMware.create_directory_in_guest",
    "فموار_فوسيون_بي_فموار_V_موار_إيقاف": "vmware_fusion_py.vmware.VMware.stop",
    "فموار_فوسيون_بي_فموار_V_موار_احذف_بورت_فورواردينج": "vmware_fusion_py.vmware.VMware.delete_port_forwarding",
    "فموار_فوسيون_بي_فموار_V_موار_احذف_ديريكتوري_ين_جويست": "vmware_fusion_py.vmware.VMware.delete_directory_in_guest",
    "فموار_فوسيون_بي_فموار_V_موار_احذف_سنابشوت": "vmware_fusion_py.vmware.VMware.delete_snapshot",
    "فموار_فوسيون_بي_فموار_V_موار_احذف_شاريد_فولدير": "vmware_fusion_py.vmware.VMware.remove_shared_folder",
    "فموار_فوسيون_بي_فموار_V_موار_احذف_فم": "vmware_fusion_py.vmware.VMware.delete_vm",
    "فموار_فوسيون_بي_فموار_V_موار_احذف_ملف_ين_جويست": "vmware_fusion_py.vmware.VMware.delete_file_in_guest",
    "فموار_فوسيون_بي_فموار_V_موار_احذف_نيتورك_ادابتير": "vmware_fusion_py.vmware.VMware.delete_network_adapter",
    "فموار_فوسيون_بي_فموار_V_موار_اقرأ_فاريابل": "vmware_fusion_py.vmware.VMware.read_variable",
    "فموار_فوسيون_بي_فموار_V_موار_اكتب_فاريابل": "vmware_fusion_py.vmware.VMware.write_variable",
    "فموار_فوسيون_بي_فموار_V_موار_انسخ_ملف_فروم_جويست_إلى_هوست": "vmware_fusion_py.vmware.VMware.copy_file_from_guest_to_host",
    "فموار_فوسيون_بي_فموار_V_موار_انسخ_ملف_فروم_هوست_إلى_جويست": "vmware_fusion_py.vmware.VMware.copy_file_from_host_to_guest",
    "فموار_فوسيون_بي_فموار_V_موار_باوس": "vmware_fusion_py.vmware.VMware.pause",
    "فموار_فوسيون_بي_فموار_V_موار_بدء": "vmware_fusion_py.vmware.VMware.start",
    "فموار_فوسيون_بي_فموار_V_موار_تشيك_تولس_حالة": "vmware_fusion_py.vmware.VMware.check_tools_state",
    "فموار_فوسيون_بي_فموار_V_موار_جلب_بروسيس_حسب_يد": "vmware_fusion_py.vmware.VMware.get_process_by_id",
    "فموار_فوسيون_بي_فموار_V_موار_جلب_جويست_يب_ادريس": "vmware_fusion_py.vmware.VMware.get_guest_ip_address",
    "فموار_فوسيون_بي_فموار_V_موار_دونلود_فوتون_فم": "vmware_fusion_py.vmware.VMware.download_photon_vm",
    "فموار_فوسيون_بي_فموار_V_موار_ديريكتوري_يكسيستس_ين_جويست": "vmware_fusion_py.vmware.VMware.directory_exists_in_guest",
    "فموار_فوسيون_بي_فموار_V_موار_ديسابل_شاريد_فولديرس": "vmware_fusion_py.vmware.VMware.disable_shared_folders",
    "فموار_فوسيون_بي_فموار_V_موار_ديسكونيكت_ناميد_ديفيك": "vmware_fusion_py.vmware.VMware.disconnect_named_device",
    "فموار_فوسيون_بي_فموار_V_موار_ريسيت": "vmware_fusion_py.vmware.VMware.reset",
    "فموار_فوسيون_بي_فموار_V_موار_ريفيرت_إلى_سنابشوت": "vmware_fusion_py.vmware.VMware.revert_to_snapshot",
    "فموار_فوسيون_بي_فموار_V_موار_رينام_ملف_ين_جويست": "vmware_fusion_py.vmware.VMware.rename_file_in_guest",
    "فموار_فوسيون_بي_فموار_V_موار_سنابشوت": "vmware_fusion_py.vmware.VMware.snapshot",
    "فموار_فوسيون_بي_فموار_V_موار_سوسبيند": "vmware_fusion_py.vmware.VMware.suspend",
    "فموار_فوسيون_بي_فموار_V_موار_شغّل_بروجرام_ين_جويست": "vmware_fusion_py.vmware.VMware.run_program_in_guest",
    "فموار_فوسيون_بي_فموار_V_موار_شغّل_سكريبت_ين_جويست": "vmware_fusion_py.vmware.VMware.run_script_in_guest",
    "فموار_فوسيون_بي_فموار_V_موار_ضبط_بورت_فورواردينج": "vmware_fusion_py.vmware.VMware.set_port_forwarding",
    "فموار_فوسيون_بي_فموار_V_موار_ضبط_جويست_باسورد": "vmware_fusion_py.vmware.VMware.set_guest_password",
    "فموار_فوسيون_بي_فموار_V_موار_ضبط_جويست_وسير": "vmware_fusion_py.vmware.VMware.set_guest_user",
    "فموار_فوسيون_بي_فموار_V_موار_ضبط_شاريد_فولدير_حالة": "vmware_fusion_py.vmware.VMware.set_shared_folder_state",
    "فموار_فوسيون_بي_فموار_V_موار_ضبط_فم_باسورد": "vmware_fusion_py.vmware.VMware.set_vm_password",
    "فموار_فوسيون_بي_فموار_V_موار_ضبط_فم_مسار": "vmware_fusion_py.vmware.VMware.set_vm_path",
    "فموار_فوسيون_بي_فموار_V_موار_ضبط_فمرون_مسار": "vmware_fusion_py.vmware.VMware.set_vmrun_path",
    "فموار_فوسيون_بي_فموار_V_موار_ضبط_نيتورك_ادابتير": "vmware_fusion_py.vmware.VMware.set_network_adapter",
    "فموار_فوسيون_بي_فموار_V_موار_ضبط_هوست_نوع": "vmware_fusion_py.vmware.VMware.set_host_type",
    "فموار_فوسيون_بي_فموار_V_موار_قائمة": "vmware_fusion_py.vmware.VMware.list",
    "فموار_فوسيون_بي_فموار_V_موار_قائمة_بروسيسيس_ين_جويست": "vmware_fusion_py.vmware.VMware.list_processes_in_guest",
    "فموار_فوسيون_بي_فموار_V_موار_قائمة_بورت_فورواردينجس": "vmware_fusion_py.vmware.VMware.list_port_forwardings",
    "فموار_فوسيون_بي_فموار_V_موار_قائمة_ديريكتوري_ين_جويست": "vmware_fusion_py.vmware.VMware.list_directory_in_guest",
    "فموار_فوسيون_بي_فموار_V_موار_قائمة_سنابشوتس": "vmware_fusion_py.vmware.VMware.list_snapshots",
    "فموار_فوسيون_بي_فموار_V_موار_قائمة_نيتورك_ادابتيرس": "vmware_fusion_py.vmware.VMware.list_network_adapters",
    "فموار_فوسيون_بي_فموار_V_موار_قائمة_هوست_نيتوركس": "vmware_fusion_py.vmware.VMware.list_host_networks",
    "فموار_فوسيون_بي_فموار_V_موار_كابتور_سكرين": "vmware_fusion_py.vmware.VMware.capture_screen",
    "فموار_فوسيون_بي_فموار_V_موار_كلون": "vmware_fusion_py.vmware.VMware.clone",
    "فموار_فوسيون_بي_فموار_V_موار_كونيكت_ناميد_ديفيك": "vmware_fusion_py.vmware.VMware.connect_named_device",
    "فموار_فوسيون_بي_فموار_V_موار_كيل_بروسيس_ين_جويست": "vmware_fusion_py.vmware.VMware.kill_process_in_guest",
    "فموار_فوسيون_بي_فموار_V_موار_ملف_يكسيستس_ين_جويست": "vmware_fusion_py.vmware.VMware.file_exists_in_guest",
    "فموار_فوسيون_بي_فموار_V_موار_نوع_كيستروكيس_ين_جويست": "vmware_fusion_py.vmware.VMware.type_keystrokes_in_guest",
    "فموار_فوسيون_بي_فموار_V_موار_وبجراد_فم": "vmware_fusion_py.vmware.VMware.upgrade_vm",
    "فموار_فوسيون_بي_فموار_V_موار_ونباوس": "vmware_fusion_py.vmware.VMware.unpause",
    "فموار_فوسيون_بي_فموار_V_موار_ينابل_شاريد_فولديرس": "vmware_fusion_py.vmware.VMware.enable_shared_folders",
    "فموار_فوسيون_بي_فموار_V_موار_ينستال_تولس": "vmware_fusion_py.vmware.VMware.install_tools",
}

VMWARE_FUSION_PY_CONSTS = {
    "فموار_فوسيون_بي_فمريست_VM_ريست_افتراضي_BASE_URL": "vmware_fusion_py.vmrest.VMRest.DEFAULT_BASE_URL",
}

IMPORT_MODULES = ['vmware_fusion_py', 'vmware_fusion_py.vmcli', 'vmware_fusion_py.vmrest', 'vmware_fusion_py.vmware']
IMPORT_CHECK = r"(?<![\w.])(?:vmware_fusion_py)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VMWARE_FUSION_PY_HELP = [
    "# vmware_fusion_py - مكتبة vmware_fusion_py للغة APL",
]

_VMWARE_FUSION_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vmware_fusion_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VMWARE_FUSION_PY_CONSTS:
        return VMWARE_FUSION_PY_CONSTS[word]
    if word in VMWARE_FUSION_PY_FUNCS:
        return VMWARE_FUSION_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VMWARE_FUSION_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VMWARE_FUSION_PY_TOKEN.sub(_vmware_fusion_py_replace, text)
