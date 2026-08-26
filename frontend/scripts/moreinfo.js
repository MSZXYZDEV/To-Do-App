export function moreInformation () {
    document.addEventListener('click', (e) => {
        const buttoninformation = e.target.closest('button');
        if(!buttoninformation) return;
        

        const action = buttoninformation.dataset.action
        if(action !== 'information') return;

        const id = buttoninformation.dataset.id        
        if(!id) return;
        
        fetch(`http://localhost:5000/api/task/${id}`, {
            method: 'GET',
            headers: {
                "Content-Type": "application/json"
            },
            })
            .then(res => res.json())
            .then(data => {
                console.log(data)
                //Strona wyświetlajaca informacje o tasku z danym id
                for (let i of data.tasks){

                const lessInfo = document.createElement('button');
                
                const container = document.createElement('div');
                
                const containerList = document.createElement('ul');
                
                const startsession = document.createElement('button');
                const stopsession = document.createElement('button');
                const endtask = document.createElement('button');

                const list = document.createElement('li');
                lessInfo.textContent = 'Mniej informacji'
                list.textContent = `Id: ${i.id}, Nazwa zadania: ${i.nameTask}, Opis zadania: ${i.descriptionTask} Priorytet Zadania: ${i.priorityType}, Czas do zakończenia zadania: ${i.timetoend}, typ zadania: ${i.typeOfTask}, Status Zadania: ${i.status}, Czas utworzenia zadania: ${i.createtime}`
                
                startsession.textContent = 'Zacznij sesje';
                stopsession.textContent = 'Zatrzymaj sesje';
                
                endtask.textContent = 'Zakończ zadanie';

                startsession.dataset.id = i.id;
                stopsession.dataset.id = i.id;

                endtask.dataset.id = i.id;

                startsession.dataset.action = 'Session Start'
                stopsession.dataset.action = 'Session Stop'

                endtask.dataset.action = 'endtask'

                containerList.append(list)
                container.append(lessInfo, startsession, stopsession, endtask, containerList)
                document.body.append(container)

                lessInfo.addEventListener('click', () => {
                    container.remove();
                })
                }
            })
        }
    )
}
