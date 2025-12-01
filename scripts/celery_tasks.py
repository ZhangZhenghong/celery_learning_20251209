import celery
import time
backend = "redis://127.0.0.1:6379/1"
broker = "redis://127.0.0.1:6379/2"

cel = celery.Celery('test', backend=backend, broker=broker) #test 名字
#cel2 = ...可以添加多个任务 

@cel.task
def send_email(name):
    print("send mail to %s" %name)
    time.sleep(3)
    print("send mail to %s finished" %name)
    return "mail has been sent out"

@cel.task
def send_message(name):
    print("send mes to %s" % name)
    time.sleep(3)
    print("send mes to %s finished" %name)
    return "message has been send out"


#现在wsl种启动redis-server, 如果6379端口被使用，在powershell种查杀进程 netstat -ano | findstr :6379 查出进程号， taskkill /PID 1234 /F 杀掉进程
# 
# 然后终端执行： celery -A celery_task worker -l info  (-A 要执行的文件， -l info级别的日志) 将任务导入到worker （生产者）
#可以定义几个不同的终端，重命名终端，可以切换