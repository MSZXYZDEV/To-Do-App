const list = document.getElementById('result')

list.addEventListener('click', function(e) {
    let t = e.target;
    // console.log(t.id)
    if(t.tagName === 'BUTTON') {
        const uid = t.id
        fetch(`http://localhost:5000/api/delete/${uid}`, {
            method: 'DELETE',
            headers: {
                "Content-Type": "application/json"
            }
        })
        .then(res => res.json())
        .then(data => {
            if (data.status === 'ok') {
                t.parentElement.remove();
            } else {
                alert(data.message)
            }
        })
        .catch(err => console.error(err));
    }
});