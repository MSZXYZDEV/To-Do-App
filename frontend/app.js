import {loadTasks} from './api/serverloaddata.js';
console.log("serverloaddata.js load OK");
import {initDeleteTask} from './api/deleteTask.js';
console.log('deleteTask.js load ok')
import {initCreateTask}  from './api/createTask.js';
console.log('createTask.js load ok')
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
});
