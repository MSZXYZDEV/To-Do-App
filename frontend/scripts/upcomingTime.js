export function upcomingTime() {
    document.addEventListener('click', (e) => {
        const btn = e.target.closest('button');
        if(!btn) return;

        const id = btn.dataset.id;
        const API = `http://localhost:5000/api/deadline`

        if(id === 'upcomingTimeBtn') {
        
        const btnClose = document.createElement('button');
        const container = document.createElement('div');
        const containerList = document.createElement('ul');
        const paragraph = document.createElement("p");
        
        btnClose.dataset.id = 'closeButton'
        btnClose.textContent = "Zamknij"
        paragraph.textContent = 'Najbliższy koncowy termin zadania'

        btnClose.addEventListener('click', () => {
            container.remove();
        });
        container.append(paragraph, containerList, btnClose)
        document.body.append(container)
            fetch(API, {
                method: 'GET',
                headers: {
                    'Content-Type': 'application/json'
                }, 
            })
            .then(res => res.json())
            .then(data => {
                for (let i of data.dataTasks) {
                    const list = document.createElement('li')
                    list.dataset.id = 'doneTask'
                    list.textContent = `id: ${i.id}, nazwa zadania: ${i.nameTask}, czas do zakończenia: ${i.timetoend}.`
                    containerList.append(list)
                }
            })
            .catch(err => {
                console.log(err)
            })
        }
    })    
}