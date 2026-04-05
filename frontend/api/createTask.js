const form = document.getElementById("task")
const result = document.getElementById("result")
const choiceTask = document.getElementsByName("taskPriorityType")
const specialTaskGroup = document.getElementsByName('specialTaskGroup')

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
            const newTask = document.createElement("li");
            const delBtn = document.createElement('button');
            const editBtn = document.createElement('button')
            delBtn.textContent = 'Usuń zadanie';
            editBtn.textContent = "Edytuj zadanie";
            newTask.textContent = data.message;
            delBtn.id = data.uid
            result.appendChild(newTask)
            newTask.appendChild(delBtn)
        }
        // window.location.reload()
    })
    .catch(error => {
        result.textContent = "Nie ma takiego połączenia"
    });
})



// console.log(typeof uid)