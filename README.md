# vscode_add_right_click_context
往文件,文件夹,空白地方鼠标右键添加使用VSCODE打开;
主要是vscode 1.103.0版本没了右键菜单, 用 code . 打开不方便.
直接添加吧;



Copyright (C) 2025 gamefunc   
----------------
    Author: gamefunc:    
    website: https://www.gamefunc.top:9029    
    github: https://github.com/gamefunc    
    qq: 32686647    
    weixin & tel: 18576539615: name: gamefunc
    mail: fevefun@hotmail.com
    使用或修改本项目必须保留以上信息在用户可见位置;
    free to use and modify, but need keep the above information.  
    Redistribution or modification must retain the original author information: 
        (gamefunc @ QQ-32686647) in all source and binary forms.
    This project is licensed under the GNU General Public License v3.0;


```python
# https://github.com/microsoft/vscode/blob/88dc5d301c0be666dff294880c720d7cfc3595e1/build/win32/code.iss#L1537-L1545
# user install 的 vsocode 要处理 4个 位置:
    # 右键文件:
    [HKEY_CURRENT_USER\Software\Classes\*\shell\VSCode]
        默认: 通过 Code 打开
        Icon: path\Code.exe
        command:
            默认: "path\Code.exe" "%1"

    # 右键文件夹:
    [HKEY_CURRENT_USER\Software\Classes\Directory\shell\VSCode]
        默认: 通过 Code 打开
        Icon: path\Code.exe
        command:
            默认: "path\Code.exe" "%V"

    # 空白处右键:
    [HKEY_CURRENT_USER\Software\Classes\Directory\Background\shell\VSCode]
        默认: 通过 Code 打开
        Icon: path\Code.exe
        command:
            默认: "path\Code.exe" "%V"

    # 分区比如右键C盘(本脚本不添加这里):
    [HKEY_CURRENT_USER\Software\Classes\Drive\shell\VSCode]
        默认: 通过 Code 打开
        Icon: path\Code.exe
        command:
            默认: "path\Code.exe" "%V"
```   



![image](https://github.com/gamefunc/vscode_add_right_click_context/blob/main/imgs/vscode_01.jpg)   