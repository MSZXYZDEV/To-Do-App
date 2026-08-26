export function session() {
    document.addEventListener('click', e => {

        const btn = e.target.closest('button');
        
        if(!btn) return;
        
        let timeSessionStart = new Date()

        const formatted = 
        timeSessionStart.getUTCFullYear() + "-" +
        String(timeSessionStart.getUTCMonth() +1).padStart(2, '0') + "-" +
        String(timeSessionStart.getUTCDate()).padStart(2, '0') + " " +
        String(timeSessionStart.getUTCHours()).padStart(2, '0') + ":" +
        String(timeSessionStart.getUTCMinutes()).padStart(2, '0') + ":" +
        String(timeSessionStart.getUTCSeconds()).padStart(2, '0');

        const action = btn.dataset.action;
        const id = btn.dataset.id;
        const APIStartSession = `http://localhost:5000/api/taskStartSession/${id}`
        
        if(action === 'Session Start') {
        fetch(APIStartSession, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                statusType: 'doing',
                start_time: formatted,
                task_id: id,
                dayofweek: timeSessionStart.toLocaleDateString('pl-PL', {weekday: 'long'}),

            })
        })
       .then(res => res.json())
       .then(data => {
        if(data.success) {
            console.log(`${data.message} ${data.id} na ${data.statusType}, czas w którym zacząłeś taska ${data.start_time}`)
        } else {
            console.warn(`${data.message}`)
        }
       })
       .catch(err => console.error("blad polaczenia api", err))
       }
       
       if(action === 'Session Stop') {
        
       let timerStopSession = new Date()
       const ApiStopSession = `http://localhost:5000/api/taskStopSession/${id}`
    
       fetch(ApiStopSession, {
        method: 'POST',
        headers: {
            "Content-Type": 'application/json'
        },
        body: JSON.stringify({
            statusType: 'todo',
            end_time: timerStopSession,
            task_id: id,
        })
       })
       .then(res => res.json())
       .then(data => {
        if(data.success) {
            console.log(`${data.message} ${data.id} na ${data.statusType}, czas w którym zacząłeś taska ${data.end_time}, zatrzymano już ${data.pause_count} razy to zadanie. Czas trawnia sesji ${data.duration}`)
        } else {
            console.warn(`${data.message}`)
        }
       })
       .catch(err => console.error("błąd połączenia api", err))
    }})
}