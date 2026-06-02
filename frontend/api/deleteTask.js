export function initDeleteTask(loadTasks) {
    const list = document.getElementById('result')

    if(!list) return;

    list.addEventListener('click', async (e) => {
    
        const btn = e.target.closest('button');

        if(!btn) return;
        
        const id = btn.dataset.id;
        if(!id) return;

        try {
            const res = await fetch(`http://localhost:5000/api/delete/${id}`, {
                method: 'DELETE'
            });

            const data = await res.json();

            if (data.status === "ok") {
                btn.closest('li')?.remove();
            }
        } catch (err) {
            console.log(err)
        }
    }
)};