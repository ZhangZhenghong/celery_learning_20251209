# Celery 学习笔记
https://www.cnblogs.com/pyedu/p/12461819.html

学习某个内容，将该内容设置为主文件夹，回自动切换到对应的环境

## 准备工作
- 安装环境：python -m venv celery-learning
- 安装包： 创建pyproject.toml文件， pip install . 
- 激活环境： celery-learning/script/activate
- 使用Linux环境，windows环境不支持多进程，可能出不同问题

## 基本使用
1. 基本框架
示意图<br>
<img src="./media/framework.jpg" width="100"> <br>

注意事项：
需要在wsl中启动 redis-server

## django+celery主要步骤：
1. 创建项目 django startproject dcelery
2. 创建app python manage.py startapp app01
3. 和app01同级目录创建 mycelery， 并配置celery，config.py配置broker和backend， main.py创建celecry对象并读取配置。目录配置如下
```
.
├── dcelecry
│   ├── app01
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── models.py
│   │   ├── tests.py
│   │   └── views.py
│   ├── dcelecry
│   │   ├── __init__.py
│   │   ├── asgi.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── manage.py
│   └── mycelery
│       ├── __init__.py
│       ├── config.py
│       ├── main.py
│       └── sms
│           ├── __init__.py
│           └── tasks.py
```
4. 编写tasks.py和views.py文件。
5. 在mycelery同级目录，运行celery -A mycelery.main worker -l info
6. 启动django， manage.py runserver 8000



    

    