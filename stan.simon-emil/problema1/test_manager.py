from employee import Employee
from manager import Manager, manageri, nr_manageri, nr_taskuri


def test_manageri():
    """Bucla creeaza nr_manageri manageri, toti Team Lead, primul cu salariul 7250."""
    assert len(manageri) == nr_manageri
    for m in manageri:
        assert m.position == "Team Lead"
        assert m.department == "E07_Stan_Comsa"
    assert manageri[0].salary == 7250


def test_taskuri():
    """Fiecare manager are nr_taskuri taskuri, toate cu statusul New."""
    for m in manageri:
        assert len(m.tasks) == nr_taskuri
        assert m.tasks["Task1"] == "New"


def test_mostenire_si_metoda_mostenita():
    """Manager mosteneste Employee si poate folosi update_salary din Employee."""
    m = Manager("Test", 1500, {}, "Team Lead", "E07_Stan_Comsa")
    assert isinstance(m, Employee)
    m.update_salary(2500)
    assert m.salary == 2500


def test_constructor():
    """Constructorul salveaza datele din Employee (prin super) si pe cele noi."""
    m = Manager("Test", 1000, {"Task1": "New"}, "Team Lead", "E07_Stan_Comsa")
    assert m.name == "Test"
    assert m.salary == 1000
    assert m.position == "Team Lead"
    assert m.department == "E07_Stan_Comsa"
    assert m.tasks == {"Task1": "New"}


def test_contoare_cresc():
    """La un manager nou cresc ambele contoare: mgr_count si empCount."""
    inainte_mgr = Manager.mgr_count
    inainte_emp = Employee.empCount
    m = Manager("Test", 1000, {"Task1": "New"}, "Team Lead", "E07_Stan_Comsa")
    assert Manager.mgr_count == inainte_mgr + 1
    assert Employee.empCount == inainte_emp + 1


def test_destructor():
    """La stergerea unui manager, ambele contoare scad cu 1."""
    m = Manager("Test", 1000, {"Task1": "New"}, "Team Lead", "E07_Stan_Comsa")
    dupa_mgr = Manager.mgr_count
    dupa_emp = Employee.empCount
    del m
    assert Manager.mgr_count == dupa_mgr - 1
    assert Employee.empCount == dupa_emp - 1
