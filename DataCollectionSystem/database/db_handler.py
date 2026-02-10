"""
数据库处理模块
使用SQLite
"""
import sqlite3
from datetime import datetime
from pathlib import Path
import os

class Database:
    def __init__(self, db_path='database/data.db'):
        self.db_path = Path(db_path).resolve()  # 转换为绝对路径
        print(f"[Database] 数据库路径: {self.db_path}")
        
        # 确保目录存在
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        print(f"[Database] 数据库目录: {self.db_path.parent}")
        
        self.init_database()

    def init_database(self):
        """初始化数据库表"""
        try:
            conn = sqlite3.connect(str(self.db_path))
            cursor = conn.cursor()
            
            # 单位表
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS departments (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL UNIQUE,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # 资料类型表
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS materials (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL UNIQUE,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # 资料提交记录表
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS submissions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    dept_id INTEGER NOT NULL,
                    material_id INTEGER NOT NULL,
                    year INTEGER NOT NULL,
                    status TEXT DEFAULT 'pending',
                    notes TEXT,
                    submitted_time TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (dept_id) REFERENCES departments(id),
                    FOREIGN KEY (material_id) REFERENCES materials(id),
                    UNIQUE(dept_id, material_id, year)
                )
            ''')
            
            conn.commit()
            conn.close()
            print("[Database] 数据库初始化成功")
        except Exception as e:
            print(f"[Database] 错误: {e}")
            raise
    
    def get_connection(self):
        """获取数据库连接"""
        try:
            conn = sqlite3.connect(str(self.db_path))
            conn.row_factory = sqlite3.Row
            return conn
        except Exception as e:
            print(f"[Database] 连接失败: {e}")
            raise
    
    # ==================== 单位管理 ====================
    
    def get_all_departments(self):
        """获取所有单位"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, created_at FROM departments ORDER BY id')
        departments = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return departments
    
    def add_department(self, name):
        """添加单位"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('INSERT INTO departments (name) VALUES (?)', (name,))
        conn.commit()
        dept_id = cursor.lastrowid
        conn.close()
        return dept_id
    
    def delete_department(self, dept_id):
        """删除单位"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM departments WHERE id = ?', (dept_id,))
        conn.commit()
        conn.close()
    
    # ==================== 资料类型管理 ====================
    
    def get_all_materials(self):
        """获取所有资料类型"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, created_at FROM materials ORDER BY id')
        materials = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return materials
    
    def add_material(self, name):
        """添加资料类型"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('INSERT INTO materials (name) VALUES (?)', (name,))
        conn.commit()
        material_id = cursor.lastrowid
        conn.close()
        return material_id
    
    def delete_material(self, material_id):
        """删除资料类型"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM materials WHERE id = ?', (material_id,))
        conn.commit()
        conn.close()
    
    # ==================== 资料提交管理 ====================
    
    def get_submissions(self, dept_id=None, year=None):
        """获取资料提交记录"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        query = '''
            SELECT 
                s.id,
                s.dept_id,
                d.name as dept_name,
                s.material_id,
                m.name as material_name,
                s.year,
                s.status,
                s.notes,
                s.submitted_time,
                s.updated_at
            FROM submissions s
            LEFT JOIN departments d ON s.dept_id = d.id
            LEFT JOIN materials m ON s.material_id = m.id
            WHERE 1=1
        '''
        
        params = []
        if dept_id is not None:
            query += ' AND s.dept_id = ?'
            params.append(dept_id)
        if year is not None:
            query += ' AND s.year = ?'
            params.append(year)
        
        query += ' ORDER BY s.year DESC, s.dept_id, s.material_id'
        
        cursor.execute(query, params)
        submissions = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return submissions
    
    def create_submission(self, dept_id, material_id, year, status='pending'):
        """创建资料提交记录"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO submissions (dept_id, material_id, year, status)
                VALUES (?, ?, ?, ?)
            ''', (dept_id, material_id, year, status))
            conn.commit()
            submission_id = cursor.lastrowid
            conn.close()
            return submission_id
        except sqlite3.IntegrityError:
            conn.close()
            raise Exception('该单位该年份该资料已存在')
    
    def update_submission_status(self, submission_id, status, notes=''):
        """更新资料提交状态"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        submitted_time = datetime.now() if status == 'submitted' else None
        
        cursor.execute('''
            UPDATE submissions 
            SET status = ?, notes = ?, submitted_time = ?, updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
        ''', (status, notes, submitted_time, submission_id))
        
        conn.commit()
        conn.close()
    
    def delete_submission(self, submission_id):
        """删除资料提交记录"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM submissions WHERE id = ?', (submission_id,))
        conn.commit()
        conn.close()
    
    # ==================== 统计接口 ====================
    
    def get_statistics(self, year=None):
        """获取统计信息"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # 总体统计
        query = 'SELECT COUNT(*) as total FROM submissions WHERE 1=1'
        params = []
        
        if year:
            query += ' AND year = ?'
            params.append(year)
        
        cursor.execute(query, params)
        total = cursor.fetchone()['total']
        
        # 按状态统计
        status_query = '''
            SELECT status, COUNT(*) as count FROM submissions WHERE 1=1
        '''
        if year:
            status_query += ' AND year = ?'
        
        status_query += ' GROUP BY status'
        
        cursor.execute(status_query, params)
        status_stats = {row['status']: row['count'] for row in cursor.fetchall()}
        
        # 按单位统计
        dept_query = '''
            SELECT d.id, d.name, 
                   SUM(CASE WHEN s.status='submitted' THEN 1 ELSE 0 END) as submitted,
                   COUNT(*) as total
            FROM departments d
            LEFT JOIN submissions s ON d.id = s.dept_id
        '''
        if year:
            dept_query += ' WHERE s.year = ? OR s.year IS NULL'
        
        dept_query += ' GROUP BY d.id, d.name'
        
        cursor.execute(dept_query, params)
        dept_stats = [dict(row) for row in cursor.fetchall()]
        
        conn.close()
        
        return {
            'total': total,
            'by_status': status_stats,
            'by_department': dept_stats
        }
