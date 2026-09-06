import {loadTasks} from './api/serverloaddata.js';
console.log("serverloaddata.js load OK");
import {initDeleteTask} from './api/deleteTask.js';
console.log('deleteTask.js load ok')
import {initCreateTask}  from './api/createTask.js';
console.log('createTask.js load ok')
import { moreInformation } from './scripts/moreinfo.js';
console.log('moreInformation.js load ok')
import { session } from './scripts/session.js';
console.log('session.js is load ok')
import { doneTasks } from './scripts/doneTasks.js';
console.log('doneTasks.js load ok')
import { dashboard } from './scripts/dashboard.js';
console.log('dashboard is load ok')
import {finishtask} from './scripts/endtask.js';
console.log('finishtask is load ok')
import {upcomingTime} from './scripts/upcomingTime.js';
console.log('upcomingTime is load ok')
// import './api/completeTask.js';
// console.log('completetask ok')
// import './api/searchTask.js';

// import {initCreateCalenderUi} from './scripts/calendar.js';
// console.log('calendar.js ok')

window.addEventListener("DOMContentLoaded", () => {
    loadTasks();
    initDeleteTask();
    initCreateTask();
    // initCreateCalenderUi(); 
    moreInformation()
    session();
    doneTasks();
    dashboard();
    finishtask();
    upcomingTime();
});
