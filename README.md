# 目标：
   >实现一个简单spring的IoC容器功能

#  实现方法:
  >1,程序入口,main.py中的main()方法;

  >2,容器中的实现在container.py中的Container中，通过扫描models包下的py结尾文件，
    只要有发现有class的类型，就自动创建一个相应对像，并以dict的形式存放{'ClassName':obj},
    container.class是一个单实例对像；

  >3,程序通过container.beans.get('ClassName'),就可以获取相关对像；而不且手动创建对像了；

  >4,由于python大部分以函数形式发开，所以用类的方式开发一般存放配置,logger和数据库等需要保持状
    状的工具类

# 待完成:
  >1,实现属性自动注入功能；