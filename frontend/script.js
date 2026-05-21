const taskForm = document.getElementById("task-form");
const taskInput = document.getElementById("task-input");
const taskList = document.getElementById("task-list");

const API_URL = "/tasks";

async function fetchTasks() {
    const response = await fetch(API_URL);
    const tasks = await response.json();

    taskList.innerHTML = "";

    tasks.forEach((task) => {
        renderTask(task);
    });
}

function renderTask(task) {
    const li = document.createElement("li");

    const span = document.createElement("span");
    span.textContent = task.description;

    if (task.status === "COMPLETED") {
        span.classList.add("completed");
    }

    const actions = document.createElement("div");

    const toggleButton = document.createElement("button");
    toggleButton.textContent = "Toggle";

    toggleButton.addEventListener("click", async () => {
        const updatedStatus =
            task.status === "PENDING" ? "COMPLETED" : "PENDING";

        await fetch(`${API_URL}/${task.id}`, {
            method: "PATCH",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({
                status: updatedStatus,
            }),
        });

        fetchTasks();
    });

    const deleteButton = document.createElement("button");
    deleteButton.textContent = "Delete";

    deleteButton.addEventListener("click", async () => {
        await fetch(`${API_URL}/${task.id}`, {
            method: "DELETE",
        });

        fetchTasks();
    });

    actions.appendChild(toggleButton);
    actions.appendChild(deleteButton);

    li.appendChild(span);
    li.appendChild(actions);

    taskList.appendChild(li);
}
taskForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const description = taskInput.value.trim();

    if (!description) {
        return;
    }

    await fetch(API_URL, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({
            description,
        }),
    });

    taskInput.value = "";

    fetchTasks();
});


fetchTasks();