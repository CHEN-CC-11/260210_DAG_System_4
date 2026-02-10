"""
资料收集系统 - Flask后端应用
"""
import sys
import os
from pathlib import Path

# 添加项目根目录和database目录到Python路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))
sys.path.insert(0, str(project_root / 'database'))
sys.path.insert(0, str(project_root / 'backend'))

from flask import Flask, request, jsonify
from flask_cors import CORS
from db_handler import Database
from datetime import datetime
import json

app = Flask(__name__)
CORS(app)

# 初始化数据库（使用环境变量或默认路径）
db_path = os.environ.get('DB_PATH', '../database/data.db')
db = Database(db_path)

# ==================== 单位管理接口 ====================

@app.route('/api/departments', methods=['GET'])
def get_departments():
    """获取所有单位列表"""
    try:
        departments = db.get_all_departments()
        return jsonify({'success': True, 'data': departments})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/departments', methods=['POST'])
def add_department():
    """添加新单位"""
    try:
        data = request.json
        name = data.get('name', '').strip()
        if not name:
            return jsonify({'success': False, 'error': '单位名称不能为空'}), 400
        
        result = db.add_department(name)
        return jsonify({'success': True, 'message': '单位添加成功', 'id': result})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/departments/<int:dept_id>', methods=['DELETE'])
def delete_department(dept_id):
    """删除单位"""
    try:
        db.delete_department(dept_id)
        return jsonify({'success': True, 'message': '单位删除成功'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ==================== 资料类型管理接口 ====================

@app.route('/api/materials', methods=['GET'])
def get_materials():
    """获取所有资料类型"""
    try:
        materials = db.get_all_materials()
        return jsonify({'success': True, 'data': materials})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/materials', methods=['POST'])
def add_material():
    """添加资料类型"""
    try:
        data = request.json
        name = data.get('name', '').strip()
        if not name:
            return jsonify({'success': False, 'error': '资料名称不能为空'}), 400
        
        result = db.add_material(name)
        return jsonify({'success': True, 'message': '资料类型添加成功', 'id': result})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/materials/<int:material_id>', methods=['DELETE'])
def delete_material(material_id):
    """删除资料类型"""
    try:
        db.delete_material(material_id)
        return jsonify({'success': True, 'message': '资料类型删除成功'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ==================== 资料提交管理接口 ====================

@app.route('/api/submissions', methods=['GET'])
def get_submissions():
    """获取资料提交列表"""
    try:
        dept_id = request.args.get('dept_id', type=int)
        year = request.args.get('year', type=int)
        
        submissions = db.get_submissions(dept_id=dept_id, year=year)
        return jsonify({'success': True, 'data': submissions})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/submissions', methods=['POST'])
def create_submission():
    """创建或更新资料提交记录"""
    try:
        data = request.json
        dept_id = data.get('dept_id')
        material_id = data.get('material_id')
        year = data.get('year')
        status = data.get('status', 'pending')  # pending, submitted, approved
        
        if not all([dept_id, material_id, year]):
            return jsonify({'success': False, 'error': '缺少必要参数'}), 400
        
        submission_id = db.create_submission(dept_id, material_id, year, status)
        return jsonify({'success': True, 'message': '资料记录创建成功', 'id': submission_id})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/submissions/<int:submission_id>', methods=['PUT'])
def update_submission(submission_id):
    """更新资料提交状态"""
    try:
        data = request.json
        status = data.get('status')
        notes = data.get('notes', '')
        
        if status not in ['pending', 'submitted', 'approved']:
            return jsonify({'success': False, 'error': '无效的状态值'}), 400
        
        db.update_submission_status(submission_id, status, notes)
        return jsonify({'success': True, 'message': '资料状态更新成功'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/submissions/<int:submission_id>', methods=['DELETE'])
def delete_submission(submission_id):
    """删除资料记录"""
    try:
        db.delete_submission(submission_id)
        return jsonify({'success': True, 'message': '资料记录删除成功'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ==================== 导出功能接口 ====================

@app.route('/api/export', methods=['POST'])
def export_data():
    """导出数据到Excel"""
    try:
        from exporter import export_to_excel
        
        data = request.json
        dept_id = data.get('dept_id')
        year = data.get('year')
        format_type = data.get('format', 'excel')  # excel 或 csv
        
        file_path = export_to_excel(dept_id=dept_id, year=year, db=db, format_type=format_type)
        
        return jsonify({
            'success': True, 
            'message': '数据导出成功',
            'file_path': file_path
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/download/<filename>', methods=['GET'])
def download_file(filename):
    """下载导出的文件"""
    try:
        from flask import send_file
        file_path = f'exports/{filename}'
        return send_file(file_path, as_attachment=True)
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ==================== 统计接口 ====================

@app.route('/api/statistics', methods=['GET'])
def get_statistics():
    """获取统计信息"""
    try:
        year = request.args.get('year', type=int)
        stats = db.get_statistics(year=year)
        return jsonify({'success': True, 'data': stats})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ==================== 错误处理 ====================

@app.errorhandler(404)
def not_found(error):
    return jsonify({'success': False, 'error': '资源不存在'}), 404

@app.errorhandler(500)
def server_error(error):
    return jsonify({'success': False, 'error': '服务器错误'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
