export function initCreateCalenderUi (e) {
    const calendar = document.getElementById('calendary')
    const calendaryOpen = document.getElementById('calendaryOpen')

    let year = 2026 //default date
    yearDays = []
    
    if(!calendar) return;
    if(!calendaryOpen) return;

    function createCalenderUi () {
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
        calendar.innerHTML = '';

        for(let month = 0; month < yearDays.length; month++) {
            const monthObj = yearDays[month];
            const calendarMonth = document.createElement('p');
            calendarMonth.textContent = monthList[monthObj.month];
            calendarMonth.style.color = 'white';
            calendar.appendChild(calendarMonth);

            const monthDaysContainer = document.createElement('div');
            monthDaysContainer.id = "selectDayContainer";
            for (let d = 1; d <= yearDays[month].days; d++) {
                const dd = document.createElement('button');
                dd.textContent = d;
                dd.className = "selectDay"
                monthDaysContainer.appendChild(dd);
            }
            calendar.appendChild(monthDaysContainer);
        }
    }

    function changeYear() {
        let changeYearNext = document.createElement('button');
        let changeYearPrev = document.createElement('button');
        const closeCalendary = document.createElement('button');
        let currentYear = document.createElement('p')
        
        changeYearNext.textContent = 'Nastepny rok';
        changeYearPrev.textContent = 'Poprzedni rok';
        currentYear.textContent = year;
        closeCalendary.textContent = 'Zamknij kalendarz';


        changeYearNext.id = 'btnNextYear';
        changeYearPrev.id = 'btnPrevYear';
        currentYear.id = 'currentYear';
        closeCalendary.id = 'calendaryClose';

        calendar.prepend(changeYearNext);
        calendar.prepend(changeYearPrev);
        calendar.prepend(currentYear);
        calendar.prepend(closeCalendary)


        nextYear = document.getElementById('btnNextYear');
        prevYear = document.getElementById('btnPrevYear');
    
        changeYearNext.addEventListener('click', () => {
            year += 1;
            createYearDays(year);
            createCalenderUi();
            changeYear();
        })
        
        changeYearPrev.addEventListener('click', () => {
            year -= 1;
            createYearDays(year);
            createCalenderUi();
            changeYear();
        })
        
        closeCalendary.addEventListener('click', () => {
        // e.preventDefault();
        window.location.reload()
        calendar.innerHTML = '';

        const createBtnOpen = document.createElement('button');
        createBtnOpen.textContent = 'Otwórz kalendarz';
        createBtnOpen.id = 'calendaryOpen';
        calendar.prepend(createBtnOpen);
        
        }) //nie działa naprawić coś. 
    }


    function createYearDays(year) {
        yearDays = []
        for (let i = 0; i < 12; i++) {
            let month = i;
            let firstDayMonth = new Date(year, month, 1).getDay();
            days = new Date(year, month + 1, 0).getDate()
            yearDays.push({
                month: i, 
                days: days,
                firstDayMonth: firstDayMonth
            });
        }
    }

    function calendarClose() {

    }


    calendaryOpen.addEventListener('click', (e) => {
        e.preventDefault();
        createYearDays(year);
        createCalenderUi();
        changeYear()
    })  
}