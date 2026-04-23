# Basic Calculator Program 🔢
from datetime import datetime

def get_operation_name(op):
    op_names = {
        '+': '加法',
        '-': '减法',
        '*': '乘法',
        '/': '除法'
    }
    return op_names.get(op, '未知')

def format_record(record):
    if record['success']:
        return f"{record['num1']} {record['operation']} {record['num2']} = {record['result']}"
    else:
        return f"{record['num1']} {record['operation']} {record['num2']} = {record['error']}"

def display_records(records, title="计算历史记录"):
    if not records:
        print(f"\n📭 暂无{title}")
        return
    
    print(f"\n📊 {title}:")
    print("=" * 70)
    print(f"{'序号':<4} {'时间':<20} {'类型':<6} {'计算过程'}")
    print("-" * 70)
    
    for i, record in enumerate(records, 1):
        time_str = record['timestamp'].strftime("%Y-%m-%d %H:%M:%S")
        op_name = get_operation_name(record['operation'])
        calc_str = format_record(record)
        print(f"{i:<4} {time_str:<20} {op_name:<6} {calc_str}")
    
    print("=" * 70)

def filter_by_operation(history):
    print("\n🔍 按运算类型筛选")
    print("=" * 30)
    print("1. 加法 (+)")
    print("2. 减法 (-)")
    print("3. 乘法 (*)")
    print("4. 除法 (/)")
    print("5. 查看所有记录")
    print("=" * 30)
    
    choice = input("\n请选择筛选类型 (1-5): ")
    
    op_map = {
        '1': '+',
        '2': '-',
        '3': '*',
        '4': '/'
    }
    
    if choice == '5':
        display_records(history, "全部计算历史")
    elif choice in op_map:
        op = op_map[choice]
        filtered = [r for r in history if r['operation'] == op]
        display_records(filtered, f"{get_operation_name(op)}记录")
    else:
        print("\n❌ 无效的选择！")

def filter_by_time(history):
    print("\n📅 按时间范围筛选")
    print("=" * 40)
    print("1. 今天的记录")
    print("2. 本周的记录")
    print("3. 自定义时间范围")
    print("4. 查看所有记录")
    print("=" * 40)
    
    choice = input("\n请选择时间范围 (1-4): ")
    now = datetime.now()
    today_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
    
    if choice == '1':
        filtered = [r for r in history if r['timestamp'] >= today_start]
        display_records(filtered, "今天的计算记录")
    
    elif choice == '2':
        week_start = today_start
        while week_start.weekday() != 0:
            from datetime import timedelta
            week_start -= timedelta(days=1)
        filtered = [r for r in history if r['timestamp'] >= week_start]
        display_records(filtered, "本周的计算记录")
    
    elif choice == '3':
        try:
            print("\n请输入时间范围 (格式: YYYY-MM-DD)")
            start_str = input("开始日期: ")
            end_str = input("结束日期: ")
            
            start_date = datetime.strptime(start_str, "%Y-%m-%d")
            end_date = datetime.strptime(end_str, "%Y-%m-%d")
            end_date = end_date.replace(hour=23, minute=59, second=59)
            
            if start_date > end_date:
                print("\n❌ 开始日期不能晚于结束日期！")
                return
            
            filtered = [r for r in history if start_date <= r['timestamp'] <= end_date]
            display_records(filtered, f"{start_str} 至 {end_str} 的记录")
        
        except ValueError:
            print("\n❌ 日期格式错误！请使用 YYYY-MM-DD 格式")
    
    elif choice == '4':
        display_records(history, "全部计算历史")
    
    else:
        print("\n❌ 无效的选择！")

def view_history_menu(history):
    if not history:
        print("\n📭 暂无历史记录")
        return
    
    while True:
        print("\n" + "=" * 40)
        print("      📚 历史记录查询菜单")
        print("=" * 40)
        print("1. 查看全部记录")
        print("2. 按运算类型筛选")
        print("3. 按时间范围筛选")
        print("4. 返回主菜单")
        print("=" * 40)
        
        choice = input("\n请选择操作 (1-4): ")
        
        if choice == '4':
            break
        
        elif choice == '1':
            display_records(history, "全部计算历史")
        
        elif choice == '2':
            filter_by_operation(history)
        
        elif choice == '3':
            filter_by_time(history)
        
        else:
            print("\n❌ 无效的选择！请输入 1-4")

def calculator():
    history = []
    
    while True:
        print("\n" + "=" * 40)
        print("      🧮 计算器主菜单")
        print("=" * 40)
        print("1. 执行计算")
        print("2. 查看历史记录")
        print("3. 退出程序")
        print("=" * 40)
        
        choice = input("\n请选择操作 (1-3): ")
        
        if choice == '3':
            print("\n👋 感谢使用计算器，再见！")
            break
        
        elif choice == '2':
            view_history_menu(history)
        
        elif choice == '1':
            try:
                print("\n" + "-" * 30)
                print("      执行计算")
                print("-" * 30)
                
                num1_input = input("输入第一个数字: ")
                num2_input = input("输入第二个数字: ")
                
                num1 = float(num1_input)
                num2 = float(num2_input)
                
                operation = input("输入运算符号 (+, -, *, /): ")
                
                timestamp = datetime.now()
                record = {
                    'timestamp': timestamp,
                    'num1': num1,
                    'num2': num2,
                    'operation': operation,
                    'result': None,
                    'success': False,
                    'error': None
                }
                
                if operation == '+':
                    result = num1 + num2
                    record['result'] = result
                    record['success'] = True
                    print(f"\n✅ 计算结果: {num1} + {num2} = {result}")
                    history.append(record)
                
                elif operation == '-':
                    result = num1 - num2
                    record['result'] = result
                    record['success'] = True
                    print(f"\n✅ 计算结果: {num1} - {num2} = {result}")
                    history.append(record)
                
                elif operation == '*':
                    result = num1 * num2
                    record['result'] = result
                    record['success'] = True
                    print(f"\n✅ 计算结果: {num1} * {num2} = {result}")
                    history.append(record)
                
                elif operation == '/':
                    if num2 != 0:
                        result = num1 / num2
                        record['result'] = result
                        record['success'] = True
                        print(f"\n✅ 计算结果: {num1} / {num2} = {result}")
                        history.append(record)
                    else:
                        error_msg = "错误: 不允许除以零"
                        record['error'] = error_msg
                        record['success'] = False
                        print(f"\n❌ {error_msg}")
                        history.append(record)
                
                else:
                    print("\n❌ 无效的运算符号！请选择 +, -, *, 或 /")
            
            except ValueError as e:
                print(f"\n❌ 输入错误！请输入有效的数字")
        
        else:
            print("\n❌ 无效的选择！请输入 1, 2, 或 3")

if __name__ == "__main__":
    calculator()
