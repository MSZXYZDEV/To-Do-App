window.addEventListener("load", (e) => {
    const result = document.getElementById('result')
    // console.log('test')
    fetch('http://localhost:5000/api/loadsave', {
        method: "GET",
        headers: {
            "Content-Type": "application/json"
        },
    })
    .then(res => res.json())
    .then(data => {
            if(data.tasks.length === 0) {
                const tasknotfound = document.createElement('p')
                tasknotfound.textContent = 'Nie posiadasz zapisanego zadania.'
                result.appendChild(tasknotfound)
            } else {
                for (let i of data.tasks) {
                    const newTask = document.createElement('li');
                    const delBtn = document.createElement('button');
                    delBtn.textContent = "Usuń zadanie";
                    if(!i.timetoend) {
                       newTask.textContent = `${i.task} wykonać do: nieokreślono ` 
                    } else {
                        newTask.textContent = `${i.task} wykonać do: ${i.timetoend} `
                    }
                    delBtn.id = i.uid
                    newTask.id = i.uid
                    // delBtn.type = 'delete'
                    // delBtn.action = "http://localhost:5000/delete"
                    result.appendChild(newTask)
                    newTask.appendChild(delBtn)
                    // delBtn.addEventListener('click', deleteBtn)
            }
            }    
        })
    .catch(error => {
        result.textContent = "Nie ma takiego połączenia"
    })
})
