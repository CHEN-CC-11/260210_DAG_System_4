"""
数据导出模块
支持Excel和CSV格式导出
"""
import pandas as pd
from datetime import datetime
from pathlib import Path
import os

def export_to_excel(dept_id=None, year=None, db=None, format_type='excel'):
    """
    导出数据到Excel或CSV
    
    :param dept_id: 单位ID（可选）
    :param year: 年份（可选）
    :param db: 数据库实例
    :param format_type: 导出格式 'excel' 或 'csv'
    :return: 文件路径
    """
    
    # 创建导出目录
    export_dir = Path('exports')
    export_dir.mkdir(exist_ok=True)
    
    # 获取数据
    submissions = db.get_submissions(dept_id=dept_id, year=year)
    
    # 转换为DataFrame
    if submissions:
        data = []
        for sub in submissions:
            data.append({
                '年份': sub['year'],
                '单位': sub['dept_name'],
                '资料类型': sub['material_name'],
                '状态': get_status_display(sub['status']),
                '提交时间': sub['submitted_time'] or '未提交',
                '备注': sub['notes'] or ''
            })
        
        df = pd.DataFrame(data)
        
        # 按年份和单位排序
        df = df.sort_values(by=['年份', '单位'], ascending=[False, True])
    else:
        df = pd.DataFrame(columns=['年份', '单位', '资料类型', '状态', '提交时间', '备注'])
    
    # 生成文件名
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    
    if format_type == 'excel':
        filename = f'资料收集汇总_{timestamp}.xlsx'
        file_path = export_dir / filename
        
        # 写入Excel
        with pd.ExcelWriter(file_path, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='资料统计', index=False)
            
            # 调整列宽
            worksheet = writer.sheets['资料统计']
            for idx, col in enumerate(df.columns, 1):
                max_length = max(
                    df[col].astype(str).map(len).max(),
                    len(col)
                ) + 2
                worksheet.column_dimensions[chr(64 + idx)].width = max_length
    
    else:  # CSV格式
        filename = f'资料收集汇总_{timestamp}.csv'
        file_path = export_dir / filename
        df.to_csv(file_path, index=False, encoding='utf-8-sig')
    
    return str(file_path)

def get_status_display(status):
    """将状态值转换为显示文本"""
    status_map = {
        'pending': '待提交',
        'submitted': '已提交',
        'approved': '已批准'
    }
    return status_map.get(status, status)
