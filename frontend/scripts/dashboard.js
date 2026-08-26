export function dashboard() {
    const btnOpenDashboard = document.getElementById('dashboard')
    if(!btnOpenDashboard) return;

    btnOpenDashboard.addEventListener('click', () => {
        const btnClose = document.createElement('button')
        
        btnClose.dataset.id = 'btnCloseDashboard'
        btnClose.textContent = 'Zamknij'

        const container = document.createElement('div')
        const p = document.createElement('p')
        const containerList = document.createElement('ul')

        p.textContent = 'Dashboard';
        const API = `http://localhost:5000/api/dashboard`
        fetch(API, {
            method: 'GET',
            headers: {
                "Content-Type": "application/json"
            }
        })
        .then(res => res.json())
        .then(data => {
            for(let i of data.data) {
                const list = document.createElement('li')
                console.log(data)
                list.innerHTML = `Nazwa zadania: ${i.nameTask} <span title="Wyznacznik ustawiony przez dodającego zadanie">poziom trudności: ${i.difficulty_real}</span> <span title="Dokładność jest wyliczana na podstawie czasu trwania /1800 + ilość pauz * 0.5 + ilość przerw * 0.3">dokładność: ${i.accuracy}</span> ilość sesji: ${i.session_count}, id zadania: ${i.task_id}, czas: ${i.total_duration}, ilość przerw: ${i.total_pauses}.`
                containerList.append(list)
            }
        })

        container.append(p, containerList, btnClose)
        document.body.append(container)

        btnClose.addEventListener('click', () =>{
            container.remove()
        }) 
    })
}