
#模拟一个简单的类

class Order():
    name="Order"
    def __init__(self):
        pass
        #self.logger =  Container.instance().beans.get("logger")
        #self.logger.info(self.__class__.name+" init...")
    def get_name(self):
        return self.name