// TaskFlow Frontend Application

const API_BASE_URL = 'http://127.0.0.1:8000';

// State
let tasks = [];
let projects = [];
let editingTaskId = null;

// DOM Elements
const taskList = document.getElementById('taskList');
const addTaskForm = document.getElementById('addTaskForm');
const taskTitle = document.getElementById('taskTitle');
const taskPriority = document.getElementById('taskPriority');
const taskDueDate = document.getElementById('taskDueDate');
const taskProject = document.getElementById('taskProject');
const quickAddInput = document.getElementById('quickAdd');
const quickAddBtn = document.getElementById('quickAddBtn');
const titleError = document.getElementById('titleError');

// Load projects on startup
async function loadProjects() {
    try {
        const response = await fetch(`${API_BASE_URL}/projects`);
        if (response.ok) {
            projects = await response.json();
            populateProjectSelect();
        }
    } catch (error) {
        console.error('Error loading projects:', error);
    }
}

function populateProjectSelect() {
    taskProject.innerHTML = '<option value="">Select a project...</option>';
    projects.forEach(project => {
        const option = document.createElement('option');
        option.value = project.id;
        option.textContent = project.name;
        taskProject.appendChild(option);
    });
}

// Load tasks from backend
async function loadTasks() {
    try {
        const response = await fetch(`${API_BASE_URL}/tasks`);
        if (response.ok) {
            const data = await response.json();
            tasks = data;
            // Update cache
            localStorage.setItem('tasksCache', JSON.stringify(data));
            renderTasks(tasks);
        }
    } catch (error) {
        console.error('Error loading tasks:', error);
        // Render from cache if available
        renderFromCache();
    }
}

// Render from cache on page load
function renderFromCache() {
    const cached = localStorage.getItem('tasksCache');
    if (cached) {
        try {
            tasks = JSON.parse(cached);
            renderTasks(tasks);
        } catch (e) {
            console.error('Error parsing cache:', e);
        }
    }
}

// Render tasks
function renderTasks(tasksToRender) {
    taskList.innerHTML = '';
    
    if (!tasksToRender || tasksToRender.length === 0) {
        const emptyState = document.createElement('div');
        emptyState.className = 'empty-state';
        emptyState.innerHTML = `
            <div class="icon">📭</div>
            <h3>No tasks yet</h3>
            <p>Add your first task above!</p>
        `;
        taskList.appendChild(emptyState);
        return;
    }
    
    tasksToRender.forEach(task => {
        const taskItem = createTaskElement(task);
        taskList.appendChild(taskItem);
    });
}

// Create task element
function createTaskElement(task) {
    const taskDiv = document.createElement('div');
    taskDiv.className = `task-item priority-${task.priority}`;
    taskDiv.dataset.taskId = task.id;
    
    // If editing this task
    if (editingTaskId === task.id) {
        const editForm = createEditForm(task);
        taskDiv.appendChild(editForm);
        return taskDiv;
    }
    
    // Task content
    const content = document.createElement('div');
    content.className = 'task-content';
    
    const title = document.createElement('div');
    title.className = 'task-title';
    title.textContent = task.title;
    
    const meta = document.createElement('div');
    meta.className = 'task-meta';
    
    const prioritySpan = document.createElement('span');
    prioritySpan.textContent = `🔹 ${task.priority}`;
    
    const dueSpan = document.createElement('span');
    dueSpan.textContent = task.due_date ? `📅 ${task.due_date}` : '📅 No due date';
    
    const statusSpan = document.createElement('span');
    statusSpan.textContent = `📌 ${task.status || 'pending'}`;
    
    meta.appendChild(prioritySpan);
    meta.appendChild(dueSpan);
    meta.appendChild(statusSpan);
    
    content.appendChild(title);
    content.appendChild(meta);
    
    // Actions
    const actions = document.createElement('div');
    actions.className = 'task-actions';
    
    const editBtn = document.createElement('button');
    editBtn.className = 'btn btn-edit';
    editBtn.textContent = 'Edit';
    editBtn.addEventListener('click', () => startEditing(task.id));
    
    const deleteBtn = document.createElement('button');
    deleteBtn.className = 'btn btn-danger';
    deleteBtn.textContent = 'Delete';
    deleteBtn.addEventListener('click', () => deleteTask(task.id));
    
    actions.appendChild(editBtn);
    actions.appendChild(deleteBtn);
    
    taskDiv.appendChild(content);
    taskDiv.appendChild(actions);
    
    return taskDiv;
}

// Create edit form
function createEditForm(task) {
    const form = document.createElement('div');
    form.className = 'edit-form';
    
    const titleInput = document.createElement('input');
    titleInput.type = 'text';
    titleInput.value = task.title;
    titleInput.className = 'edit-title';
    
    const prioritySelect = document.createElement('select');
    ['low', 'medium', 'high'].forEach(p => {
        const option = document.createElement('option');
        option.value = p;
        option.textContent = p.charAt(0).toUpperCase() + p.slice(1);
        if (p === task.priority) option.selected = true;
        prioritySelect.appendChild(option);
    });
    
    const dueInput = document.createElement('input');
    dueInput.type = 'text';
    dueInput.value = task.due_date || '';
    dueInput.placeholder = 'Due date (e.g., tomorrow)';
    
    const saveBtn = document.createElement('button');
    saveBtn.className = 'btn btn-primary';
    saveBtn.textContent = 'Save';
    saveBtn.addEventListener('click', () => {
        const updatedData = {
            title: titleInput.value.trim(),
            priority: prioritySelect.value,
            due_date: dueInput.value || null
        };
        updateTask(task.id, updatedData);
    });
    
    const cancelBtn = document.createElement('button');
    cancelBtn.className = 'btn btn-secondary';
    cancelBtn.textContent = 'Cancel';
    cancelBtn.addEventListener('click', () => {
        editingTaskId = null;
        renderTasks(tasks);
    });
    
    form.appendChild(titleInput);
    form.appendChild(prioritySelect);
    form.appendChild(dueInput);
    form.appendChild(saveBtn);
    form.appendChild(cancelBtn);
    
    return form;
}

function startEditing(taskId) {
    editingTaskId = taskId;
    renderTasks(tasks);
}

// Add task
async function addTask(taskData) {
    try {
        const response = await fetch(`${API_BASE_URL}/tasks`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(taskData),
        });
        
        if (response.ok) {
            const newTask = await response.json();
            await loadTasks(); // Reload to refresh list
            return newTask;
        } else {
            const error = await response.json();
            console.error('Error adding task:', error);
            showError(error.detail || 'Failed to add task');
        }
    } catch (error) {
        console.error('Error adding task:', error);
        showError('Network error. Please try again.');
    }
}

// Update task
async function updateTask(taskId, data) {
    try {
        const response = await fetch(`${API_BASE_URL}/tasks/${taskId}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(data),
        });
        
        if (response.ok) {
            editingTaskId = null;
            await loadTasks();
        } else {
            const error = await response.json();
            console.error('Error updating task:', error);
            showError(error.detail || 'Failed to update task');
        }
    } catch (error) {
        console.error('Error updating task:', error);
        showError('Network error. Please try again.');
    }
}

// Delete task
async function deleteTask(taskId) {
    if (!confirm('Are you sure you want to delete this task?')) return;
    
    try {
        const response = await fetch(`${API_BASE_URL}/tasks/${taskId}`, {
            method: 'DELETE',
        });
        
        if (response.ok) {
            await loadTasks();
        } else {
            const error = await response.json();
            console.error('Error deleting task:', error);
            showError(error.detail || 'Failed to delete task');
        }
    } catch (error) {
        console.error('Error deleting task:', error);
        showError('Network error. Please try again.');
    }
}

// Quick Add
async function quickAddTask(description, projectId) {
    try {
        const response = await fetch(`${API_BASE_URL}/tasks/quick-add`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                description: description,
                project_id: parseInt(projectId),
            }),
        });
        
        if (response.ok) {
            const newTask = await response.json();
            await loadTasks();
            showSuccess('Task added successfully!');
            return newTask;
        } else {
            const error = await response.json();
            console.error('Error with quick add:', error);
            showError(error.detail || 'Failed to parse task description');
        }
    } catch (error) {
        console.error('Error with quick add:', error);
        showError('Network error. Please try again.');
    }
}

// Show error message
function showError(message) {
    // Simple alert for now - can be enhanced
    alert('Error: ' + message);
}

function showSuccess(message) {
    alert('Success: ' + message);
}

// Client-side validation
function validateTitle(title) {
    const trimmed = title.trim();
    if (!trimmed) {
        titleError.style.display = 'block';
        return false;
    }
    titleError.style.display = 'none';
    return true;
}

// Event Listeners

// Form submit
addTaskForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const title = taskTitle.value;
    if (!validateTitle(title)) {
        return;
    }
    
    const projectId = taskProject.value;
    if (!projectId) {
        alert('Please select a project.');
        return;
    }
    
    const taskData = {
        title: title.trim(),
        priority: taskPriority.value,
        due_date: taskDueDate.value.trim() || null,
        project_id: parseInt(projectId),
    };
    
    await addTask(taskData);
    addTaskForm.reset();
    taskTitle.focus();
});

// Quick Add button
quickAddBtn.addEventListener('click', async () => {
    const description = quickAddInput.value.trim();
    if (!description) {
        alert('Please enter a task description.');
        return;
    }
    
    const projectId = taskProject.value;
    if (!projectId) {
        alert('Please select a project.');
        return;
    }
    
    await quickAddTask(description, projectId);
    quickAddInput.value = '';
});

// Real-time validation
taskTitle.addEventListener('input', () => {
    validateTitle(taskTitle.value);
});

// Load data on page load
document.addEventListener('DOMContentLoaded', async () => {
    // Load from cache first
    renderFromCache();
    
    // Load fresh data
    await loadProjects();
    await loadTasks();
});