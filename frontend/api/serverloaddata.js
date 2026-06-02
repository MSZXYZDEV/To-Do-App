export function loadTasks() {

    const result = document.getElementById('result');
    if (!result) return;

    result.innerHTML = '';

    fetch('http://localhost:5000/api/tasks')
        .then(res => res.json())
        .then(data => {

            if (!data.tasks || data.tasks.length === 0) {
                const p = document.createElement('p');
                p.textContent = 'Nie posiadasz zapisanego zadania.';
                result.appendChild(p);
                return;
            }

            for (let i of data.tasks) {

                const li = document.createElement('li');
                const delBtn = document.createElement('button');

                delBtn.textContent = "Usuń zadanie";
                delBtn.dataset.id = i.id;

                li.textContent = i.timetoend
                    ? `${i.task} wykonać do: ${i.timetoend}, Priorytet: ${i.priorityType}, kategoria: ${i.specialGroup}`
                    : `${i.task} wykonać do: nieokreślono`;

                result.appendChild(li);
                li.appendChild(delBtn);
            }
        })
        .catch(error => {
            console.log(error);
        });
}