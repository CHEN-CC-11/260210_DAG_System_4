/**
 * 资料收集系统 - 高级功能参考
 * 这个文件包含可选的高级功能实现示例
 */

// ==================== 高级导出功能 ====================

/**
 * 导出为CSV格式
 */
function exportAsCSV() {
  const deptId = document.getElementById("filter-department").value;
  const year = document.getElementById("filter-year").value;

  fetch(`${API_BASE_URL}/export`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      dept_id: deptId ? parseInt(deptId) : null,
      year: year ? parseInt(year) : null,
      format: "csv",
    }),
  })
    .then((r) => r.json())
    .then((data) => {
      if (data.success) {
        const filename = data.file_path.split("\\").pop();
        downloadFile(filename);
        showNotification("数据已导出为CSV格式", "success");
      }
    });
}

/**
 * 批量导入资料需求
 */
function importBatchSubmissions() {
  const input = document.createElement("input");
  input.type = "file";
  input.accept = ".csv,.xlsx";

  input.onchange = (e) => {
    const file = e.target.files[0];
    const formData = new FormData();
    formData.append("file", file);

    fetch(`${API_BASE_URL}/import`, {
      method: "POST",
      body: formData,
    })
      .then((r) => r.json())
      .then((data) => {
        if (data.success) {
          loadSubmissions();
          showNotification(`成功导入 ${data.count} 条记录`, "success");
        }
      });
  };

  input.click();
}

// ==================== 数据统计和图表 ====================

/**
 * 生成柱状图（需要引入Chart.js库）
 */
function generateChart() {
  const ctx = document.getElementById("statisticsChart");
  if (!ctx) return;

  fetch(`${API_BASE_URL}/statistics`)
    .then((r) => r.json())
    .then((data) => {
      const stats = data.data;
      const statuses = Object.keys(stats.by_status);
      const counts = Object.values(stats.by_status);

      // 使用Chart.js绘制
      new Chart(ctx, {
        type: "bar",
        data: {
          labels: ["待提交", "已提交", "已批准"],
          datasets: [
            {
              label: "数量",
              data: counts,
              backgroundColor: ["#ffc107", "#198754", "#0d6efd"],
            },
          ],
        },
        options: {
          responsive: true,
          plugins: {
            legend: { display: false },
          },
          scales: {
            y: { beginAtZero: true },
          },
        },
      });
    });
}

// ==================== 定时任务提醒 ====================

/**
 * 检查待提交的资料（每小时检查一次）
 */
function checkPendingSubmissions() {
  fetch(`${API_BASE_URL}/submissions?status=pending`)
    .then((r) => r.json())
    .then((data) => {
      const pending = data.data || [];
      if (pending.length > 0) {
        showNotification(
          `提醒: 您有 ${pending.length} 项待提交的资料`,
          "warning",
        );
      }
    });
}

// 每小时检查一次
setInterval(checkPendingSubmissions, 60 * 60 * 1000);

// ==================== 搜索和过滤增强 ====================

/**
 * 高级搜索
 */
function advancedSearch(query) {
  if (!query || query.length < 2) {
    filterSubmissions();
    return;
  }

  const filtered = allSubmissions.filter(
    (s) =>
      s.dept_name.includes(query) ||
      s.material_name.includes(query) ||
      s.notes.includes(query),
  );

  updateSubmissionsTable(filtered);
}

/**
 * 导出搜索结果
 */
function exportSearchResults() {
  const query = document.getElementById("search-input")?.value || "";

  if (!query) {
    exportData();
    return;
  }

  const filtered = allSubmissions.filter(
    (s) =>
      s.dept_name.includes(query) ||
      s.material_name.includes(query) ||
      s.notes.includes(query),
  );

  if (filtered.length === 0) {
    alert("没有搜索结果可导出");
    return;
  }

  // 创建临时导出
  const csv = convertToCSV(filtered);
  downloadCSVFile(csv, `search_results_${Date.now()}.csv`);
}

/**
 * 转换为CSV格式
 */
function convertToCSV(data) {
  const headers = ["年份", "单位", "资料类型", "状态", "提交时间", "备注"];
  const rows = data.map((item) => [
    item.year,
    item.dept_name,
    item.material_name,
    getStatusDisplay(item.status),
    item.submitted_time || "未提交",
    item.notes || "",
  ]);

  const csv = [headers, ...rows]
    .map((row) => row.map((cell) => `"${cell}"`).join(","))
    .join("\n");

  return csv;
}

/**
 * 下载CSV文件
 */
function downloadCSVFile(csv, filename) {
  const blob = new Blob([csv], { type: "text/csv;charset=utf-8;" });
  const link = document.createElement("a");
  link.href = URL.createObjectURL(blob);
  link.download = filename;
  link.click();
}

// ==================== 权限控制示例 ====================

/**
 * 基于角色的访问控制（示例）
 */
function checkPermission(action) {
  const userRole = localStorage.getItem("userRole") || "viewer";

  const permissions = {
    admin: ["view", "create", "edit", "delete", "export", "import"],
    manager: ["view", "create", "edit", "export"],
    viewer: ["view", "export"],
  };

  return permissions[userRole]?.includes(action) || false;
}

/**
 * 禁用/启用按钮基于权限
 */
function updateUIPermissions() {
  if (!checkPermission("edit")) {
    document.querySelectorAll(".btn-edit").forEach((btn) => {
      btn.disabled = true;
      btn.title = "您没有编辑权限";
    });
  }

  if (!checkPermission("delete")) {
    document.querySelectorAll(".btn-delete").forEach((btn) => {
      btn.disabled = true;
      btn.title = "您没有删除权限";
    });
  }

  if (!checkPermission("import")) {
    document.getElementById("import-btn")?.hide();
  }
}

// ==================== 实时通知 ====================

/**
 * WebSocket连接（实时更新）
 */
let ws = null;

function connectWebSocket() {
  ws = new WebSocket("ws://localhost:5000/ws");

  ws.onmessage = (event) => {
    const data = JSON.parse(event.data);

    if (data.type === "submission_updated") {
      loadSubmissions();
      showNotification(
        `资料 "${data.material_name}" 已被 ${data.user} 更新`,
        "info",
      );
    }
  };

  ws.onclose = () => {
    setTimeout(connectWebSocket, 3000); // 重新连接
  };
}

// 页面加载时连接
// connectWebSocket();

// ==================== 数据备份 ====================

/**
 * 备份所有数据
 */
function backupData() {
  fetch(`${API_BASE_URL}/backup`, {
    method: "POST",
  })
    .then((r) => r.json())
    .then((data) => {
      if (data.success) {
        downloadFile(data.backup_file);
        showNotification("数据备份成功", "success");
      }
    });
}

/**
 * 恢复数据备份
 */
function restoreBackup() {
  if (!confirm("确认要恢复备份吗？这将覆盖所有当前数据。")) {
    return;
  }

  const input = document.createElement("input");
  input.type = "file";
  input.accept = ".backup";

  input.onchange = (e) => {
    const file = e.target.files[0];
    const formData = new FormData();
    formData.append("backup_file", file);

    fetch(`${API_BASE_URL}/restore`, {
      method: "POST",
      body: formData,
    })
      .then((r) => r.json())
      .then((data) => {
        if (data.success) {
          loadDepartments();
          loadMaterials();
          loadSubmissions();
          showNotification("数据恢复成功", "success");
        }
      });
  };

  input.click();
}

// ==================== 按计划生成报告 ====================

/**
 * 按年份生成年度总结报告
 */
function generateAnnualReport(year) {
  fetch(`${API_BASE_URL}/reports/annual`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ year }),
  })
    .then((r) => r.json())
    .then((data) => {
      if (data.success) {
        downloadFile(data.report_file);
        showNotification(`${year}年度报告已生成`, "success");
      }
    });
}

/**
 * 生成单位年度总结
 */
function generateDepartmentReport(deptId, year) {
  fetch(`${API_BASE_URL}/reports/department`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ dept_id: deptId, year }),
  })
    .then((r) => r.json())
    .then((data) => {
      if (data.success) {
        downloadFile(data.report_file);
        showNotification("单位年度报告已生成", "success");
      }
    });
}
