import os, sys, winreg

# vscode 的 code.exe 的路径:
VSCODE_BIN_PATH = r"C:\Users\gamefunc\AppData\Local\Programs\Microsoft VS Code\Code.exe"
VSCODE_BIN_PATH = os.path.normpath(VSCODE_BIN_PATH)
VSCODE_BIN_PATH = VSCODE_BIN_PATH.strip()
if not os.path.exists(VSCODE_BIN_PATH):
    print(f"VSCODE_BIN_PATH: 不存在;"); input(); raise

# 右键打开VSCODE显示的名字, 中文默认: "通过 Code 打开":
VSCODE_CONTEXT_NAME = "VScode"
VSCODE_CONTEXT_NAME = VSCODE_CONTEXT_NAME.strip()


# 注册表项和对应的命令
items = [
    # 右键文件:
    (r"Software\Classes\*\shell\VSCode", 
        VSCODE_CONTEXT_NAME, 
        VSCODE_BIN_PATH, 
        r'"{}" "%1"'.format(VSCODE_BIN_PATH)),
    # 右键文件夹:
    (r"Software\Classes\Directory\shell\VSCode", 
        VSCODE_CONTEXT_NAME, 
        VSCODE_BIN_PATH, 
        r'"{}" "%V"'.format(VSCODE_BIN_PATH)),
    # 空白处右键:
    (r"Software\Classes\Directory\Background\shell\VSCode", 
        VSCODE_CONTEXT_NAME, 
        VSCODE_BIN_PATH, 
        r'"{}" "%V"'.format(VSCODE_BIN_PATH)),
]

for reg_path, default_name, icon_path, command_str in items:
    print(f"正在添加: {reg_path}")
    # 创建主键:
    with winreg.CreateKey(winreg.HKEY_CURRENT_USER, reg_path) as key:
        # 默认:
        winreg.SetValueEx(key, None, 0, winreg.REG_EXPAND_SZ, default_name)
        # Icon:
        winreg.SetValueEx(key, "Icon", 0, winreg.REG_EXPAND_SZ, icon_path)

    # 创建 command 子键:
    with winreg.CreateKey(winreg.HKEY_CURRENT_USER, reg_path + r"\command") as key:
        # command 默认: 执行指令:
        winreg.SetValueEx(key, None, 0, winreg.REG_EXPAND_SZ, command_str)

print("右键菜单已添加,请重新打开文件资源管理器查看效果;")
input()
