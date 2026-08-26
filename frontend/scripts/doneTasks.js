export function doneTasks () {
    const btnOpen = document.getElementById('doneTasksOpen');
    if(!btnOpen) return;
    btnOpen.addEventListener('click', (e) => {
        const API = `http://localhost:5000/api/taskDone`;

        const btnClose = document.createElement('button');
        const container = document.createElement('div');
        const containerList = document.createElement('ul');
        
        btnClose.dataset.id = 'doneTaskClose'
        btnClose.textContent = "Zamknij"

        btnClose.addEventListener('click', () => {
            container.remove();
        });
        container.append(containerList, btnClose)
        document.body.append(container)

       fetch(API)
        .then(res => res.json())
        .then(data => {    
            for(let i of data.tasksDone) {
                const list = document.createElement('li')
                list.dataset.id = 'doneTask'
                list.textContent = `id: ${i.id}, nazwa zadania: ${i.nameTask}, opis zadania: ${i.descriptionTask},`
                containerList.append(list)
            }
        })
        .catch(err => {
            console.log(err)
        })
    })    
}