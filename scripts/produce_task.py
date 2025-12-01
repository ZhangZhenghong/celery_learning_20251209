from celery_tasks import send_email, send_message

result = send_email.delay("yuan") #使用delay方法，帮助用户通过broker连接worker下面创建好的队列 （消费者）
print(result.id)

result2 = send_message.delay("alex")
print(result2.id)
