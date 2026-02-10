"""
初始化测试数据脚本
用于快速演示系统功能
"""
import sys
from pathlib import Path

# 添加项目路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))
sys.path.insert(0, str(project_root / 'database'))

from database.db_handler import Database

def init_demo_data():
    """初始化演示数据"""
    db = Database(str(project_root / 'database' / 'data.db'))
    
    # 添加示例单位
    departments = [
        '财务部',
        '人力资源部',
        '技术部',
        '市场部',
        '行政部'
    ]
    
    dept_ids = []
    for dept_name in departments:
        try:
            dept_id = db.add_department(dept_name)
            dept_ids.append(dept_id)
            print(f"✓ 添加单位: {dept_name}")
        except Exception as e:
            print(f"✗ 单位 {dept_name} 已存在或出错: {e}")
    
    # 添加示例资料类型
    materials = [
        '财务报表',
        '人员名单',
        '项目总结',
        '工作计划',
        '会议纪要',
        '合同文件',
        '审计报告'
    ]
    
    material_ids = []
    for material_name in materials:
        try:
            material_id = db.add_material(material_name)
            material_ids.append(material_id)
            print(f"✓ 添加资料类型: {material_name}")
        except Exception as e:
            print(f"✗ 资料类型 {material_name} 已存在或出错: {e}")
    
    # 添加示例提交记录
    import random
    from datetime import datetime, timedelta
    
    years = [2023, 2024, 2025]
    statuses = ['pending', 'submitted', 'approved']
    
    count = 0
    for year in years:
        for dept_id in dept_ids:
            for material_id in material_ids[:4]:  # 只为前4个资料类型创建记录
                try:
                    status = random.choice(statuses)
                    submission_id = db.create_submission(dept_id, material_id, year, status)
                    
                    # 如果状态是已提交或已批准，设置提交时间
                    if status in ['submitted', 'approved']:
                        submitted_time = (datetime.now() - timedelta(days=random.randint(1, 30))).isoformat()
                        db.update_submission_status(submission_id, status, f'示例备注-{random.randint(1, 100)}')
                    
                    count += 1
                except Exception as e:
                    # 如果记录已存在，忽略
                    pass
    
    print(f"\n✓ 成功创建 {count} 条提交记录")
    print("\n" + "="*50)
    print("演示数据初始化完成！")
    print("="*50)

if __name__ == '__main__':
    print("\n开始初始化演示数据...\n")
    init_demo_data()
    print("\n现在可以运行 python tools/start_simple.py 启动系统了\n")
