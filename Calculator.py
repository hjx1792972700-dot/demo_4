# Basic Calculator Program 🔢
from datetime import datetime, timedelta

PAGE_SIZE = 10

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

def display_page(records, page, total_pages, title="计算历史记录"):
    if not records:
        print(f"\n📭 暂无{title}")
        return
    
    start_idx = (page - 1) * PAGE_SIZE
    end_idx = start_idx + PAGE_SIZE
    current_records = records[start_idx:end_idx]
    
    print(f"\n📊 {title} (第 {page}/{total_pages} 页，共 {len(records)} 条记录):")
    print("=" * 70)
    print(f"{'序号':<4} {'时间':<20} {'类型':<6} {'计算过程'}")
    print("-" * 70)
    
    for i, record in enumerate(current_records, start_idx + 1):
        time_str = record['timestamp'].strftime("%Y-%m-%d %H:%M:%S")
        op_name = get_operation_name(record['operation'])
        calc_str = format_record(record)
        print(f"{i:<4} {time_str:<20} {op_name:<6} {calc_str}")
    
    print("=" * 70)

def paginated_display(records, title="计算历史记录"):
    if not records:
        print(f"\n📭 暂无{title}")
        return
    
    total_pages = (len(records) + PAGE_SIZE - 1) // PAGE_SIZE
    current_page = 1
    
    while True:
        display_page(records, current_page, total_pages, title)
        
        if total_pages == 1:
            print("\n📄 只有 1 页，按回车返回")
            input()
            break
        
        print(f"\n📄 共 {total_pages} 页，当前第 {current_page} 页")
        print("=" * 40)
        print("1. 上一页 (←)")
        print("2. 下一页 (→)")
        print("3. 跳转到指定页")
        print("4. 返回")
        print("=" * 40)
        
        choice = input("\n请选择操作 (1-4) 或直接输入页码: ")
        
        if choice == '4':
            break
        
        elif choice == '1' or choice.lower() == '←':
            if current_page > 1:
                current_page -= 1
            else:
                print("\n❌ 已经是第一页了！")
        
        elif choice == '2' or choice.lower() == '→':
            if current_page < total_pages:
                current_page += 1
            else:
                print("\n❌ 已经是最后一页了！")
        
        elif choice == '3':
            try:
                page_num = int(input("请输入页码: "))
                if 1 <= page_num <= total_pages:
                    current_page = page_num
                else:
                    print(f"\n❌ 页码必须在 1 到 {total_pages} 之间！")
            except ValueError:
                print("\n❌ 请输入有效的数字！")
        
        else:
            try:
                page_num = int(choice)
                if 1 <= page_num <= total_pages:
                    current_page = page_num
                else:
                    print(f"\n❌ 页码必须在 1 到 {total_pages} 之间！")
            except ValueError:
                print("\n❌ 无效的选择！")

def search_records(history):
    print("\n🔍 搜索历史记录")
    print("=" * 40)
    print("1. 按数字搜索")
    print("2. 按运算符号搜索")
    print("3. 按结果范围搜索")
    print("4. 返回")
    print("=" * 40)
    
    choice = input("\n请选择搜索方式 (1-4): ")
    
    if choice == '4':
        return
    
    elif choice == '1':
        keyword = input("\n请输入要搜索的数字: ")
        try:
            num = float(keyword)
            results = [r for r in history if 
                       r['num1'] == num or r['num2'] == num or 
                       (r['success'] and r['result'] == num)]
            paginated_display(results, f"包含数字 '{keyword}' 的记录")
        except ValueError:
            print("\n❌ 请输入有效的数字！")
    
    elif choice == '2':
        print("\n运算符号选项:")
        print("  + - * /")
        op = input("请输入运算符号: ")
        if op in ['+', '-', '*', '/']:
            results = [r for r in history if r['operation'] == op]
            paginated_display(results, f"{get_operation_name(op)}记录")
        else:
            print("\n❌ 无效的运算符号！")
    
    elif choice == '3':
        try:
            print("\n请输入结果范围:")
            min_val = float(input("最小值 (直接回车忽略): ") or "-inf")
            max_val = float(input("最大值 (直接回车忽略): ") or "inf")
            
            results = []
            for r in history:
                if r['success']:
                    if (min_val == float('-inf') or r['result'] >= min_val) and \
                       (max_val == float('inf') or r['result'] <= max_val):
                        results.append(r)
            
            paginated_display(results, f"结果范围记录")
        except ValueError:
            print("\n❌ 请输入有效的数字！")
    
    else:
        print("\n❌ 无效的选择！")

def clear_history_menu(history):
    print("\n🗑️  清除历史记录")
    print("=" * 40)
    print("1. 清除所有历史记录")
    print("2. 清除今天的记录")
    print("3. 清除本周的记录")
    print("4. 清除指定时间范围的记录")
    print("5. 返回")
    print("=" * 40)
    
    choice = input("\n请选择清除方式 (1-5): ")
    
    if choice == '5':
        return False
    
    elif choice == '1':
        confirm = input("\n⚠️  确定要清除所有历史记录吗？(y/N): ")
        if confirm.lower() == 'y':
            history.clear()
            print("\n✅ 已清除所有历史记录！")
            return True
        else:
            print("\n已取消操作")
    
    elif choice == '2':
        today_start = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        count = sum(1 for r in history if r['timestamp'] >= today_start)
        if count == 0:
            print("\n📭 今天没有记录")
            return False
        
        confirm = input(f"\n⚠️  确定要清除今天的 {count} 条记录吗？(y/N): ")
        if confirm.lower() == 'y':
            history[:] = [r for r in history if r['timestamp'] < today_start]
            print(f"\n✅ 已清除 {count} 条记录！")
            return True
        else:
            print("\n已取消操作")
    
    elif choice == '3':
        week_start = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        while week_start.weekday() != 0:
            week_start -= timedelta(days=1)
        
        count = sum(1 for r in history if r['timestamp'] >= week_start)
        if count == 0:
            print("\n📭 本周没有记录")
            return False
        
        confirm = input(f"\n⚠️  确定要清除本周的 {count} 条记录吗？(y/N): ")
        if confirm.lower() == 'y':
            history[:] = [r for r in history if r['timestamp'] < week_start]
            print(f"\n✅ 已清除 {count} 条记录！")
            return True
        else:
            print("\n已取消操作")
    
    elif choice == '4':
        try:
            print("\n请输入时间范围 (格式: YYYY-MM-DD)")
            start_str = input("开始日期: ")
            end_str = input("结束日期: ")
            
            start_date = datetime.strptime(start_str, "%Y-%m-%d")
            end_date = datetime.strptime(end_str, "%Y-%m-%d")
            end_date = end_date.replace(hour=23, minute=59, second=59)
            
            if start_date > end_date:
                print("\n❌ 开始日期不能晚于结束日期！")
                return False
            
            count = sum(1 for r in history if start_date <= r['timestamp'] <= end_date)
            if count == 0:
                print(f"\n📭 {start_str} 至 {end_str} 没有记录")
                return False
            
            confirm = input(f"\n⚠️  确定要清除 {start_str} 至 {end_str} 的 {count} 条记录吗？(y/N): ")
            if confirm.lower() == 'y':
                history[:] = [r for r in history if not (start_date <= r['timestamp'] <= end_date)]
                print(f"\n✅ 已清除 {count} 条记录！")
                return True
            else:
                print("\n已取消操作")
        
        except ValueError:
            print("\n❌ 日期格式错误！请使用 YYYY-MM-DD 格式")
    
    else:
        print("\n❌ 无效的选择！")
    
    return False

def quick_filter(history):
    print("\n⚡ 快速筛选")
    print("=" * 40)
    print("1. 加法记录 (+)")
    print("2. 减法记录 (-)")
    print("3. 乘法记录 (*)")
    print("4. 除法记录 (/)")
    print("5. 今天的记录")
    print("6. 本周的记录")
    print("7. 成功的计算")
    print("8. 失败的计算")
    print("9. 返回")
    print("=" * 40)
    
    choice = input("\n请选择筛选条件 (1-9): ")
    
    if choice == '9':
        return
    
    now = datetime.now()
    today_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
    
    filter_map = {
        '1': ('加法', lambda r: r['operation'] == '+'),
        '2': ('减法', lambda r: r['operation'] == '-'),
        '3': ('乘法', lambda r: r['operation'] == '*'),
        '4': ('除法', lambda r: r['operation'] == '/'),
        '5': ('今天', lambda r: r['timestamp'] >= today_start),
        '7': ('成功', lambda r: r['success']),
        '8': ('失败', lambda r: not r['success']),
    }
    
    if choice == '6':
        week_start = today_start
        while week_start.weekday() != 0:
            week_start -= timedelta(days=1)
        results = [r for r in history if r['timestamp'] >= week_start]
        paginated_display(results, "本周的记录")
    
    elif choice in filter_map:
        name, func = filter_map[choice]
        results = [r for r in history if func(r)]
        paginated_display(results, f"{name}记录")
    
    else:
        print("\n❌ 无效的选择！")

def view_history_menu(history):
    while True:
        record_count = len(history)
        print("\n" + "=" * 45)
        print("      📚 历史记录管理")
        print("=" * 45)
        print(f"当前共有 {record_count} 条记录")
        print("-" * 45)
        print("1. 📄 查看全部记录 (分页)")
        print("2. ⚡ 快速筛选")
        print("3. 🔍 搜索记录")
        print("4. 🗑️  清除记录")
        print("5. 🔙 返回主菜单")
        print("=" * 45)
        
        choice = input("\n请选择操作 (1-5): ")
        
        if choice == '5':
            break
        
        elif choice == '1':
            if not history:
                print("\n📭 暂无历史记录")
            else:
                paginated_display(history, "全部计算历史")
        
        elif choice == '2':
            if not history:
                print("\n📭 暂无历史记录")
            else:
                quick_filter(history)
        
        elif choice == '3':
            if not history:
                print("\n📭 暂无历史记录")
            else:
                search_records(history)
        
        elif choice == '4':
            if not history:
                print("\n📭 暂无历史记录")
            else:
                clear_history_menu(history)
        
        else:
            print("\n❌ 无效的选择！请输入 1-5")

def calculator():
    history = []
    
    while True:
        print("\n" + "=" * 45)
        print("      🧮 智能计算器")
        print("=" * 45)
        print("1. ➕ 执行计算")
        print(f"2. 📚 历史记录管理 ({len(history)} 条)")
        print("3. 🚪 退出程序")
        print("=" * 45)
        
        choice = input("\n请选择操作 (1-3): ")
        
        if choice == '3':
            print("\n👋 感谢使用计算器，再见！")
            break
        
        elif choice == '2':
            view_history_menu(history)
        
        elif choice == '1':
            try:
                print("\n" + "-" * 35)
                print("      📝 执行计算")
                print("-" * 35)
                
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
