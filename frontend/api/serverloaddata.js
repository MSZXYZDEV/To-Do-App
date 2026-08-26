export function loadTasks() {

    const result = document.getElementById('result');
    if (!result) return;

    result.innerHTML = '';
    fetch('http://localhost:5000/api/tasks')
        .then(res => res.json())
        .then(data => {

            if (!data.tasks || data.tasks.length === 0) {
                const p = document.createElement('p');
                p.id = 'informationtask'
                p.textContent = 'Nie posiadasz zapisanego zadania.';
                result.appendChild(p);
                return;
            }

            for (let i of data.tasks) {

                const li = document.createElement('li');
                const delBtn = document.createElement('button');
                const moreBtn = document.createElement('button');
                
                moreBtn.textContent = "Więcej"
                delBtn.textContent = "Usuń zadanie";
                
                delBtn.dataset.id = i.id;
                moreBtn.dataset.id = i.id;

                delBtn.dataset.action = 'delete'
                moreBtn.dataset.action = 'information'
                
                li.textContent = i.timetoend
                    ? `${i.nameTask}, wykonać do: ${i.timetoend}, Priorytet: ${i.priorityType}`
                    : `${i.nameTask} wykonać do: nieokreślono`;

                result.appendChild(li);
                li.appendChild(delBtn);
                li.appendChild(moreBtn);
            }
        })
        .catch(error => {
            console.log(error);
        });
}