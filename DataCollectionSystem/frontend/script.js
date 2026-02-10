// 全局配置
const API_BASE_URL = "http://localhost:5000/api";
let currentEditSubmissionId = null;
let allSubmissions = [];
let allDepartments = [];
let allMaterials = [];

// ==================== 初始化 ====================

document.addEventListener("DOMContentLoaded", function () {
  loadDashboard();
  loadDepartments();
  loadMaterials();
  loadSubmissions();
  populateFilterYears();
  populateAddYear();
});

// ==================== 标签页切换 ====================

function switchTab(tabName) {
  // 隐藏所有标签页
  document.querySelectorAll(".tab-content").forEach((tab) => {
    tab.classList.add("d-none");
  });

  // 更新导航按钮
  document.querySelectorAll(".list-group-item").forEach((item) => {
    item.classList.remove("active");
  });

  // 显示选中的标签页
  document.getElementById(tabName + "-tab").classList.remove("d-none");

  // 更新导航状态
  event.target.closest(".list-group-item").classList.add("active");

  // 根据标签页加载相应数据
  if (tabName === "dashboard") {
    loadDashboard();
  } else if (tabName === "submission") {
    filterSubmissions();
  } else if (tabName === "settings") {
    loadDepartments();
    loadMaterials();
  }
}

// ==================== 仪表板 ====================

function loadDashboard() {
  fetchWithLoading(`${API_BASE_URL}/statistics`, "GET", null, (data) => {
    document.getElementById("total-count").textContent = data.total;
    document.getElementById("submitted-count").textContent =
      data.by_status["submitted"] || 0;
    document.getElementById("pending-count").textContent =
      data.by_status["pending"] || 0;

    // 加载部门进度
    const deptProgressBody = document.getElementById("dept-progress-body");
    deptProgressBody.innerHTML = "";

    if (data.by_department && data.by_department.length > 0) {
      data.by_department.forEach((dept) => {
        const total = dept.total || 0;
        const submitted = dept.submitted || 0;
        const rate = total > 0 ? Math.round((submitted / total) * 100) : 0;

        const row = document.createElement("tr");
        row.innerHTML = `
                    <td>${dept.name || "未分配"}</td>
                    <td>${submitted}</td>
                    <td>${total}</td>
                    <td>
                        <div class="progress" style="height: 20px;">
                            <div class="progress-bar bg-success" role="progressbar" 
                                 style="width: ${rate}%" aria-valuenow="${rate}" 
                                 aria-valuemin="0" aria-valuemax="100">${rate}%</div>
                        </div>
                    </td>
                `;
        deptProgressBody.appendChild(row);
      });
    } else {
      deptProgressBody.innerHTML =
        '<tr><td colspan="4" class="text-center text-muted">暂无数据</td></tr>';
    }
  });
}

// ==================== 单位管理 ====================

function loadDepartments() {
  fetchWithLoading(`${API_BASE_URL}/departments`, "GET", null, (data) => {
    allDepartments = data;

    // 更新部门表格
    const deptBody = document.getElementById("departments-body");
    deptBody.innerHTML = "";

    data.forEach((dept) => {
      const row = document.createElement("tr");
      row.innerHTML = `
                <td>${dept.name}</td>
                <td>${formatDate(dept.created_at)}</td>
                <td>
                    <button class="btn btn-sm btn-danger" onclick="deleteDepartment(${dept.id})">
                        <i class="fas fa-trash"></i>
                    </button>
                </td>
            `;
      deptBody.appendChild(row);
    });

    // 更新下拉菜单
    updateDepartmentSelects();
  });
}

function addDepartment() {
  const name = document.getElementById("new-dept-name").value.trim();
  if (!name) {
    alert("请输入单位名称");
    return;
  }

  fetchWithLoading(`${API_BASE_URL}/departments`, "POST", { name }, (data) => {
    document.getElementById("new-dept-name").value = "";
    loadDepartments();
    showNotification("单位添加成功", "success");
  });
}

function deleteDepartment(deptId) {
  if (confirm("确定要删除该单位吗？")) {
    fetchWithLoading(
      `${API_BASE_URL}/departments/${deptId}`,
      "DELETE",
      null,
      (data) => {
        loadDepartments();
        showNotification("单位删除成功", "success");
      },
    );
  }
}

function updateDepartmentSelects() {
  const selects = ["filter-department", "add-dept"];
  selects.forEach((selectId) => {
    const select = document.getElementById(selectId);
    const currentValue = select.value;

    // 保留第一个空选项
    const firstOption = select.options[0];
    select.innerHTML = "";
    select.appendChild(firstOption);

    allDepartments.forEach((dept) => {
      const option = document.createElement("option");
      option.value = dept.id;
      option.textContent = dept.name;
      select.appendChild(option);
    });

    select.value = currentValue;
  });
}

// ==================== 资料类型管理 ====================

function loadMaterials() {
  fetchWithLoading(`${API_BASE_URL}/materials`, "GET", null, (data) => {
    allMaterials = data;

    // 更新资料类型表格
    const matBody = document.getElementById("materials-body");
    matBody.innerHTML = "";

    data.forEach((mat) => {
      const row = document.createElement("tr");
      row.innerHTML = `
                <td>${mat.name}</td>
                <td>${formatDate(mat.created_at)}</td>
                <td>
                    <button class="btn btn-sm btn-danger" onclick="deleteMaterial(${mat.id})">
                        <i class="fas fa-trash"></i>
                    </button>
                </td>
            `;
      matBody.appendChild(row);
    });

    // 更新下拉菜单
    updateMaterialSelect();
  });
}

function addMaterial() {
  const name = document.getElementById("new-material-name").value.trim();
  if (!name) {
    alert("请输入资料类型名称");
    return;
  }

  fetchWithLoading(`${API_BASE_URL}/materials`, "POST", { name }, (data) => {
    document.getElementById("new-material-name").value = "";
    loadMaterials();
    showNotification("资料类型添加成功", "success");
  });
}

function deleteMaterial(materialId) {
  if (confirm("确定要删除该资料类型吗？")) {
    fetchWithLoading(
      `${API_BASE_URL}/materials/${materialId}`,
      "DELETE",
      null,
      (data) => {
        loadMaterials();
        showNotification("资料类型删除成功", "success");
      },
    );
  }
}

function updateMaterialSelect() {
  const select = document.getElementById("add-material");
  const currentValue = select.value;

  const firstOption = select.options[0];
  select.innerHTML = "";
  select.appendChild(firstOption);

  allMaterials.forEach((mat) => {
    const option = document.createElement("option");
    option.value = mat.id;
    option.textContent = mat.name;
    select.appendChild(option);
  });

  select.value = currentValue;
}

// ==================== 资料提交管理 ====================

function loadSubmissions() {
  fetchWithLoading(`${API_BASE_URL}/submissions`, "GET", null, (data) => {
    allSubmissions = data;
    filterSubmissions();
  });
}

function filterSubmissions() {
  const deptId = document.getElementById("filter-department").value;
  const year = document.getElementById("filter-year").value;
  const status = document.getElementById("filter-status").value;

  let filtered = allSubmissions;

  if (deptId) {
    filtered = filtered.filter((s) => s.dept_id == deptId);
  }
  if (year) {
    filtered = filtered.filter((s) => s.year == year);
  }
  if (status) {
    filtered = filtered.filter((s) => s.status === status);
  }

  updateSubmissionsTable(filtered);
}

function updateSubmissionsTable(submissions) {
  const body = document.getElementById("submissions-body");
  body.innerHTML = "";

  if (submissions.length === 0) {
    body.innerHTML =
      '<tr><td colspan="7" class="text-center text-muted">暂无数据</td></tr>';
    return;
  }

  submissions.forEach((sub) => {
    const row = document.createElement("tr");
    const statusBadge = getStatusBadge(sub.status);
    const submittedTime = sub.submitted_time
      ? formatDate(sub.submitted_time)
      : "未提交";

    row.innerHTML = `
            <td>${sub.year}</td>
            <td>${sub.dept_name}</td>
            <td>${sub.material_name}</td>
            <td>${statusBadge}</td>
            <td>${submittedTime}</td>
            <td>${sub.notes || "-"}</td>
            <td>
                <div class="action-buttons">
                    <button class="btn btn-sm btn-primary" onclick="openEditModal(${sub.id}, '${sub.status}', '${sub.notes || ""}')">
                        <i class="fas fa-edit"></i>
                    </button>
                    <button class="btn btn-sm btn-danger" onclick="deleteSubmission(${sub.id})">
                        <i class="fas fa-trash"></i>
                    </button>
                </div>
            </td>
        `;
    body.appendChild(row);
  });
}

function addSubmission(event) {
  event.preventDefault();

  const deptId = document.getElementById("add-dept").value;
  const materialId = document.getElementById("add-material").value;
  const year = document.getElementById("add-year").value;

  if (!deptId || !materialId || !year) {
    alert("请填写所有字段");
    return;
  }

  fetchWithLoading(
    `${API_BASE_URL}/submissions`,
    "POST",
    {
      dept_id: parseInt(deptId),
      material_id: parseInt(materialId),
      year: parseInt(year),
      status: "pending",
    },
    (data) => {
      document.getElementById("add-submission-form").reset();
      loadSubmissions();
      showNotification("资料记录添加成功", "success");
    },
  );
}

function openEditModal(submissionId, status, notes) {
  currentEditSubmissionId = submissionId;
  document.getElementById("edit-status").value = status;
  document.getElementById("edit-notes").value = decodeURIComponent(
    notes,
  ).replace(/\\"/g, '"');

  const modal = new bootstrap.Modal(document.getElementById("editModal"));
  modal.show();
}

function saveEditSubmission() {
  const status = document.getElementById("edit-status").value;
  const notes = document.getElementById("edit-notes").value;

  fetchWithLoading(
    `${API_BASE_URL}/submissions/${currentEditSubmissionId}`,
    "PUT",
    {
      status,
      notes,
    },
    (data) => {
      bootstrap.Modal.getInstance(document.getElementById("editModal")).hide();
      loadSubmissions();
      showNotification("资料状态更新成功", "success");
    },
  );
}

function deleteSubmission(submissionId) {
  if (confirm("确定要删除该资料记录吗？")) {
    fetchWithLoading(
      `${API_BASE_URL}/submissions/${submissionId}`,
      "DELETE",
      null,
      (data) => {
        loadSubmissions();
        showNotification("资料记录删除成功", "success");
      },
    );
  }
}

// ==================== 导出功能 ====================

function exportData() {
  const deptId = document.getElementById("filter-department").value;
  const year = document.getElementById("filter-year").value;

  fetchWithLoading(
    `${API_BASE_URL}/export`,
    "POST",
    {
      dept_id: deptId ? parseInt(deptId) : null,
      year: year ? parseInt(year) : null,
      format: "excel",
    },
    (data) => {
      showNotification("数据导出成功，准备下载...", "success");
      setTimeout(() => {
        const filename = data.file_path.split("\\").pop();
        downloadFile(filename);
      }, 500);
    },
  );
}

function downloadFile(filename) {
  const link = document.createElement("a");
  link.href = `${API_BASE_URL}/download/${filename}`;
  link.download = filename;
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
}

// ==================== 辅助函数 ====================

function getStatusBadge(status) {
  const statusMap = {
    pending: { text: "待提交", class: "badge-pending" },
    submitted: { text: "已提交", class: "badge-submitted" },
    approved: { text: "已批准", class: "badge-approved" },
  };

  const info = statusMap[status] || { text: status, class: "bg-secondary" };
  return `<span class="badge ${info.class}">${info.text}</span>`;
}

function formatDate(dateStr) {
  if (!dateStr) return "-";
  const date = new Date(dateStr);
  return date.toLocaleString("zh-CN");
}

function fetchWithLoading(url, method, data, callback) {
  const options = {
    method,
    headers: {
      "Content-Type": "application/json",
    },
  };

  if (data) {
    options.body = JSON.stringify(data);
  }

  fetch(url, options)
    .then((response) => {
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      return response.json();
    })
    .then((result) => {
      if (result.success) {
        callback(result.data || result);
      } else {
        showNotification(result.error || "操作失败", "danger");
      }
    })
    .catch((error) => {
      console.error("Error:", error);
      showNotification("网络错误或服务器无法连接", "danger");
    });
}

function showNotification(message, type = "info") {
  const alertId = "alert-" + Date.now();
  const alertHtml = `
        <div id="${alertId}" class="alert alert-${type} alert-dismissible fade show position-fixed" 
             role="alert" style="top: 20px; right: 20px; z-index: 9999; min-width: 300px;">
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
    `;
  document.body.insertAdjacentHTML("beforeend", alertHtml);

  setTimeout(() => {
    const alert = document.getElementById(alertId);
    if (alert) {
      alert.remove();
    }
  }, 3000);
}

function populateFilterYears() {
  const currentYear = new Date().getFullYear();
  const select = document.getElementById("filter-year");

  for (let i = currentYear; i >= 2000; i--) {
    const option = document.createElement("option");
    option.value = i;
    option.textContent = i;
    select.appendChild(option);
  }
}

function populateAddYear() {
  const currentYear = new Date().getFullYear();
  const input = document.getElementById("add-year");
  input.value = currentYear;
}
