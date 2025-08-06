from .winrm_handler import WinRMConnection
from .psexec_handler import PsExecRunner
from .pywinauto_wrapper import PyWinAutoWrapper

class WindowsAutomation:
    def __init__(self, config_path):
        self.config = load_config(config_path)
        self.winrm = WinRMConnection(self.config["winrm"])
        self.psexec = PsExecRunner(self.config["psexec"])
        self.pywinauto = PyWinAutoWrapper()

    def run_script(self, script_path, elevated=False):
        if elevated:
            self.psexec.execute(script_path)
        else:
            self.winrm.run_script(script_path)

    def automate_gui(self, app_name, actions):
        self.pywinauto.connect(app_name)
        self.pywinauto.perform_actions(actions)