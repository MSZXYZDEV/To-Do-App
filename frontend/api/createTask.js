export function initCreateTask() {
    const form = document.getElementById("task")
    const result = document.getElementById("result")
    const choiceTask = document.getElementsByName("taskPriorityType")
    const specialTaskGroup = document.getElementsByName('specialTaskGroup')

    if (!form) return;

    form.addEventListener("submit", function (e) {
    e.preventDefault()



    const name = document.getElementById("name").value;
    const datetime = document.getElementById("datetime").value;
    let priorityType = '';
    let specialGroup = '';

    const checked = document.querySelector('input[name="taskPriorityType"]:checked');
    if (checked) {
        priorityType = checked.id
    }

    const checkClickSpecialGroup = document.querySelector('input[name="specialTaskGroup"]:checked');
    if (checkClickSpecialGroup) {
        specialGroup = checkClickSpecialGroup.id 
    }

    fetch("http://localhost:5000/api/submit", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            name: name,
            datetime: datetime,
            priorityType: priorityType,    
            specialGroup: specialGroup,        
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
            // newTask.appendChild(completeTask)


            console.log(data)
        }
        // loadTasks();
    })
    .catch(error => {
        result.textContent = "Nie ma takiego połączenia"
    });
})
}