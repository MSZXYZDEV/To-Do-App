from datetime import datetime

# algorithm for api form.py, if you create a new task, task was automaticly sorted from the earliest date 
def selection_sort(newData):
        for i in range(len(newData) -1):
            min_index = i
            for j in range(i + 1, len(newData)):
                if datetime.fromisoformat(newData[j]['timetoend']) < datetime.fromisoformat(newData[min_index]['timetoend']):
                    min_index = j
            newData[i], newData[min_index] = newData[min_index], newData[i]