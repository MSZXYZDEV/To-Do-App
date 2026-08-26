export function finishtask() {
    document.addEventListener('click', (e) => {
        const endtask = e.target.closest('button');
        if(!endtask) return;

        const action = endtask.dataset.action;
        if(action != 'endtask') return;

        const id = endtask.dataset.id        
        if(!id) return;

        const API = `http://localhost:5000/api/endTask/${id}`;

        fetch(API, {
            method: "POST",
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                statusType: 'done',
                task_id: id,
            })
        }).then(res => res.json())
        .then(data => {
            if(data.success) {
                console.log(`${data.message}, ${data.id}`)
            } else {
                console.warn(`${data.message}`)
            }
        })
    })
}