export function initCreateTask() {

    const form = document.getElementById("task");
    const result = document.getElementById("result");
    const choiceTask = document.getElementsByName("taskPriorityType");
    const typeOfTask = document.getElementsByName('typeOfTask')
    const statusTask = document.getElementsByName('statusType');

    let createtime = new Date()

    if (!form) return;

    form.addEventListener("submit", function (e) {
    e.preventDefault()

    const descriptionTask = document.getElementById("descriptionTask").value;
    const nameTask = document.getElementById('nameTask').value;
    const datetime = document.getElementById("datetime").value;

    let priorityType = '';
    let typeOfTask = '';
    let statusType = '';


    const checked = document.querySelector('input[name="taskPriorityType"]:checked');
    if (checked) {
        priorityType = checked.id
    }

    const checkClicktypeOfTask = document.querySelector('input[name="typeOfTask"]:checked');
    if (checkClicktypeOfTask) {
        typeOfTask = checkClicktypeOfTask.id 
    }

    const checkClickStatus = document.querySelector('input[name="statusType"]:checked');
    if (checkClickStatus) {
        statusType = checkClickStatus.id
    }

    const difficulty_userElement = document.getElementById('difficulty_user');
    const difficulty_user = difficulty_userElement ? Number(difficulty_userElement.value) : null;

    let estimateTimeHours = Number(document.getElementById('estimateTimeHours').value) || 0; //input type number
    let estimateTimeMinutes = Number(document.getElementById('estimateTimeMinutes').value) || 0; //input type number
    
    if (estimateTimeHours > 24) {
        console.log('Nie można dodać') 
    }

    let estimate_time = (estimateTimeHours * 3600) + (estimateTimeMinutes * 60);

    

    fetch("http://localhost:5000/api/submit", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            nameTask: nameTask,
            descriptionTask: descriptionTask,
            statusType: statusType,
            datetime: datetime,
            priorityType: priorityType,    
            typeOfTask: typeOfTask, 
            createtime: createtime,
            estimate_time: estimate_time,
            difficulty_user: difficulty_user,
        })
    })
    .then(res => res.json())
    .then(data => {
        if(data.status === 'error') {
            alert('Nie wprowadzono żadnego zadania')
        } else {
            console.log("SUBMIT RESPONSE:", data)
            
            const newTask = document.createElement("li");
            const delBtn = document.createElement('button');
            const editBtn = document.createElement('button')
            const completeTask = document.createElement('button')
            delBtn.textContent = 'Usuń zadanie';
            editBtn.textContent = "Edytuj zadanie";
            completeTask.textContent = "Zadanie skończone";
            newTask.textContent = data.message;
            delBtn.dataset.id = data.id
            // completeTask.dataset.id = data.id
            result.appendChild(newTask)
            newTask.appendChild(delBtn)
        }
    })
    .catch(error => {
        result.textContent = "Nie ma takiego połączenia"
    });
})
}