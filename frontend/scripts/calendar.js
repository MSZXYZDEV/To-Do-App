const calendar = document.getElementById('calendary')
const calendaryOpen = document.getElementById('calendaryOpen')

calendaryOpen.addEventListener('click', (e) => {
    e.preventDefault()
    // let i = 0
    console.log(new Date().getMonth() + 1)
    arr = []
    let monthList = {
        0: 'Styczeń',
        1: 'Luty',
        2: 'Marzec',
        3: 'Kwiecień',
        4: 'Maj',
        5: 'Czerwiec',
        6: 'Lipiec',
        7: 'Sierpień',
        8: 'Wrzesień',
        9: 'Pazdziernik',
        10: 'Listopad',
        11: 'Grudzień',
    }
    for(let i = 0; i < 11; i++) {
        year = 2026
        month = i
        firstDayMonth = new Date(year, month, 1).getDay()
        days = new Date(year, month + 1, 0).getDate() // 0 is last day in month, 1,0 -> 31 first month, 2, 0 -> 28 sec month....
        // console.log(`Miesiac: ${i + 1} ma ${days} dni, pierwszy dzień miesiąca ${firstDayMonth}`)
        // console.log(`Miesiac: ${i} ma ${days} pierwszy dzień miesiąca ${firstDayMonth}`)
        arr.push({
            month: i + 1,
            days: days,
            firstDayMonth: firstDayMonth,
        })        
    }
    // for (let i = 0; i < arr.length, i++) {
    //     if (arr[i].days) 
    // }
    console.log(arr)
})  