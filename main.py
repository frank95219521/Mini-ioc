

from container import container




def main():
    #尝试获取一个对像
    user = container.beans.get("User")
    print(user.get_name())

    # 尝试获取一个对像
    order = container.beans.get("Order")
    print(order.get_name())




if __name__ == '__main__':
    main()