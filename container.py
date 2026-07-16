

from models.logger import _get_log
from  pathlib  import Path
import  importlib
import inspect



class Container():
    _instance = None
    def __init__(self):
        self.beans={}

        #把logger对像放进来，
        self.beans["logger"] = _get_log()
        logger= self.beans.get("logger")
        logger.info("mini containter init...")

        #如果还有其他对像也城机全局使用，也可以使用这种方式进行添加进来
        # self.beans["XXX"] = XXXX


        # 扫描目录
        for file in Path(f"models").glob("*.py"):
            if not file.stem.startswith("__"):
                module = importlib.import_module(f"models.{file.stem}")
                # 如果是class对像，就创建class
                for _, cls in inspect.getmembers(module, inspect.isclass):
                    # 新建对像，并放到container中
                    self.beans[cls.name] = cls()
    @classmethod
    def instance(cls):
        #单例模式创建容器
        if cls._instance is None:
            cls._instance = Container()
        return cls._instance

container = Container.instance()