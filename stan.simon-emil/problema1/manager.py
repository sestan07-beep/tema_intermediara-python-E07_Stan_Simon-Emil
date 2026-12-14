import math
from employee import Employee, emp1

X = len("Simon-Emil")
Y = len("Stan")


class Manager(Employee):
    mgr_count = 0

    def __init__(self, name, salary, task, position, department):
        super().__init__(name, salary)
        self.tasks = task
        self.position = position
        self.department = department
        Manager.mgr_count += 1

    def __del__(self):
        super().__del__()
        Manager.mgr_count -= 1

    def display_employee(self):
        print("Position:", self.position)


nr_manageri = math.ceil(Y / 5)
nr_taskuri = math.ceil(Y / 6)

manageri = []
for i in range(nr_manageri):
    taskuri = {}
    for j in range(nr_taskuri):
        taskuri["Task" + str(j + 1)] = "New"
    m = Manager("Manager" + str(i + 1), 7250 + 500 * i, taskuri, "Team Lead", "E07_Stan_Comsa")
    manageri += [m]

emp2 = Employee("Ioana", 6000)

emp1.display_employee()
emp2.display_employee()
for m in manageri:
    m.display_employee()

print("emp_count prin Employee:", emp1.empCount)
print("emp_count prin Manager:", manageri[0].empCount)
