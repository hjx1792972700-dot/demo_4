# Basic Calculator Program 🔢

def calculator():
    history = []
    
    while True:
        print("\n" + "="*30)
        print("      计算器菜单")
        print("="*30)
        print("1. 执行计算")
        print("2. 查看历史记录")
        print("3. 退出")
        print("="*30)
        
        choice = input("\n请选择操作 (1/2/3): ")
        
        if choice == '3':
            print("\n感谢使用计算器，再见！👋")
            break
        
        elif choice == '2':
            if not history:
                print("\n📭 暂无历史记录")
            else:
                print("\n📊 计算历史记录:")
                print("-"*30)
                for i, record in enumerate(history, 1):
                    print(f"{i}. {record}")
                print("-"*30)
        
        elif choice == '1':
            try:
                num1 = float(input("\n输入第一个数字: "))
                num2 = float(input("输入第二个数字: "))
                operation = input("输入运算符号 (+, -, *, /): ")
                
                if operation == '+':
                    result = num1 + num2
                    record = f"{num1} + {num2} = {result}"
                    print(f"\n{record}")
                    history.append(record)
                
                elif operation == '-':
                    result = num1 - num2
                    record = f"{num1} - {num2} = {result}"
                    print(f"\n{record}")
                    history.append(record)
                
                elif operation == '*':
                    result = num1 * num2
                    record = f"{num1} * {num2} = {result}"
                    print(f"\n{record}")
                    history.append(record)
                
                elif operation == '/':
                    if num2 != 0:
                        result = num1 / num2
                        record = f"{num1} / {num2} = {result}"
                        print(f"\n{record}")
                        history.append(record)
                    else:
                        error_msg = "错误: 不允许除以零"
                        print(f"\n{error_msg}")
                        history.append(f"{num1} / {num2} = {error_msg}")
                
                else:
                    print("\n❌ 无效的运算符号！请选择 +, -, *, 或 /")
            
            except ValueError:
                print("\n❌ 输入错误！请输入有效的数字")
        
        else:
            print("\n❌ 无效的选择！请输入 1, 2, 或 3")

if __name__ == "__main__":
    calculator()
