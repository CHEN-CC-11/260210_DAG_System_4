#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
API 测试脚本
验证系统是否正常工作
"""
import requests
import json
import time

API_BASE = "http://localhost:5000/api"
TIMEOUT = 5

def test_api():
    """测试API接口"""
    print("\n" + "="*60)
    print("资料收集系统 - API 测试")
    print("="*60 + "\n")
    
    try:
        # 1. 获取所有单位
        print("1️⃣  测试获取单位列表...")
        resp = requests.get(f"{API_BASE}/departments", timeout=TIMEOUT)
        if resp.status_code == 200:
            data = resp.json()
            print(f"   ✅ 成功: 获取 {len(data.get('data', []))} 个单位")
        else:
            print(f"   ❌ 失败: {resp.status_code}")
            return False
        
        # 2. 添加单位
        print("\n2️⃣  测试添加单位...")
        resp = requests.post(
            f"{API_BASE}/departments",
            json={"name": f"测试部门_{int(time.time())}"},
            timeout=TIMEOUT
        )
        if resp.status_code == 200:
            data = resp.json()
            dept_id = data.get('id')
            print(f"   ✅ 成功: 添加单位 (ID: {dept_id})")
        else:
            print(f"   ❌ 失败: {resp.status_code}")
            return False
        
        # 3. 获取所有资料类型
        print("\n3️⃣  测试获取资料类型列表...")
        resp = requests.get(f"{API_BASE}/materials", timeout=TIMEOUT)
        if resp.status_code == 200:
            data = resp.json()
            print(f"   ✅ 成功: 获取 {len(data.get('data', []))} 个资料类型")
        else:
            print(f"   ❌ 失败: {resp.status_code}")
            return False
        
        # 4. 添加资料类型
        print("\n4️⃣  测试添加资料类型...")
        resp = requests.post(
            f"{API_BASE}/materials",
            json={"name": f"测试资料_{int(time.time())}"},
            timeout=TIMEOUT
        )
        if resp.status_code == 200:
            data = resp.json()
            material_id = data.get('id')
            print(f"   ✅ 成功: 添加资料类型 (ID: {material_id})")
        else:
            print(f"   ❌ 失败: {resp.status_code}")
            return False
        
        # 5. 创建提交记录
        if dept_id and material_id:
            print("\n5️⃣  测试创建提交记录...")
            resp = requests.post(
                f"{API_BASE}/submissions",
                json={
                    "dept_id": dept_id,
                    "material_id": material_id,
                    "year": 2024,
                    "status": "pending"
                },
                timeout=TIMEOUT
            )
            if resp.status_code == 200:
                data = resp.json()
                submission_id = data.get('id')
                print(f"   ✅ 成功: 创建提交记录 (ID: {submission_id})")
            else:
                print(f"   ❌ 失败: {resp.status_code}")
        
        # 6. 获取提交列表
        print("\n6️⃣  测试获取提交列表...")
        resp = requests.get(f"{API_BASE}/submissions", timeout=TIMEOUT)
        if resp.status_code == 200:
            data = resp.json()
            print(f"   ✅ 成功: 获取 {len(data.get('data', []))} 条提交记录")
        else:
            print(f"   ❌ 失败: {resp.status_code}")
            return False
        
        # 7. 获取统计信息
        print("\n7️⃣  测试获取统计信息...")
        resp = requests.get(f"{API_BASE}/statistics", timeout=TIMEOUT)
        if resp.status_code == 200:
            data = resp.json()
            stats = data.get('data', {})
            print(f"   ✅ 成功: 总数={stats.get('total', 0)}")
        else:
            print(f"   ❌ 失败: {resp.status_code}")
            return False
        
        print("\n" + "="*60)
        print("✅ 所有测试通过！系统正常工作")
        print("="*60 + "\n")
        return True
        
    except requests.exceptions.ConnectionError:
        print(f"\n❌ 错误: 无法连接到 {API_BASE}")
        print("请确保后端服务已启动: python tools/start_simple.py\n")
        return False
    except Exception as e:
        print(f"\n❌ 错误: {e}\n")
        return False

if __name__ == '__main__':
    test_api()
