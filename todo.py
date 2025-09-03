from abc import ABC, abstractmethod

# --------------------------
# S - Single Responsibility
# --------------------------
class Task:
    def __init__(self, title: str):
        self.title = title
        self.is_done = False

    def mark_done(self):
        self.is_done = True

    def __str__(self):
        return f"[{'X' if self.is_done else ' '}] {self.title}"


class TaskRepository:
    def __init__(self):
        self.tasks = []

    def add(self, task: Task):
        self.tasks.append(task)

    def list_all(self):
        return self.tasks


# --------------------------
# O - Open/Closed Principle
# --------------------------
class TaskFilter(ABC):
    @abstractmethod
    def filter(self, tasks: list[Task]) -> list[Task]:
        pass


class DoneTaskFilter(TaskFilter):
    def filter(self, tasks: list[Task]):
        return [t for t in tasks if t.is_done]


class NotDoneTaskFilter(TaskFilter):
    def filter(self, tasks: list[Task]):
        return [t for t in tasks if not t.is_done]


# --------------------------
# L - Liskov Substitution
# --------------------------
class BasePrinter(ABC):
    @abstractmethod
    def print_tasks(self, tasks: list[Task]):
        pass


class ConsolePrinter(BasePrinter):
    def print_tasks(self, tasks: list[Task]):
        for t in tasks:
            print(t)


class FilePrinter(BasePrinter):
    def __init__(self, filename: str):
        self.filename = filename

    def print_tasks(self, tasks: list[Task]):
        with open(self.filename, "w", encoding="utf-8") as f:
            for t in tasks:
                f.write(str(t) + "\n")


# --------------------------
# I - Interface Segregation
# --------------------------
class Workable(ABC):
    @abstractmethod
    def do_work(self, task: Task):
        pass


class HumanWorker(Workable):
    def do_work(self, task: Task):
        print(f"İnsan görevi yapıyor: {task.title}")
        task.mark_done()


class RobotWorker(Workable):
    def do_work(self, task: Task):
        print(f"Robot görevi yapıyor: {task.title}")
        task.mark_done()


# --------------------------
# D - Dependency Inversion
# --------------------------
class TaskManager:
    def __init__(self, repo: TaskRepository, printer: BasePrinter):
        self.repo = repo
        self.printer = printer

    def add_task(self, title: str):
        task = Task(title)
        self.repo.add(task)

    def show_tasks(self, task_filter: TaskFilter = None):
        tasks = self.repo.list_all()
        if task_filter:
            tasks = task_filter.filter(tasks)
        self.printer.print_tasks(tasks)


# --------------------------
# ÖRNEK KULLANIM
# --------------------------
if __name__ == "__main__":
    repo = TaskRepository()
    printer = ConsolePrinter()
    manager = TaskManager(repo, printer)

    # Görev ekle
    manager.add_task("Alışveriş yap")
    manager.add_task("Ders çalış")
    manager.add_task("Spor yap")

    # İşçi (ISP örneği)
    worker = HumanWorker()
    worker.do_work(repo.tasks[0])  # İlk görevi tamamlar

    # Tüm görevleri yazdır
    print("\n--- TÜM GÖREVLER ---")
    manager.show_tasks()

    # Tamamlanan görevleri yazdır
    print("\n--- TAMAMLANAN GÖREVLER ---")
    manager.show_tasks(DoneTaskFilter())

    # Tamamlanmayan görevleri yazdır
    print("\n--- YAPILMAYAN GÖREVLER ---")
    manager.show_tasks(NotDoneTaskFilter())

    # Dosyaya yazdırma (LSP)
    file_printer = FilePrinter("tasks.txt")
    manager_file = TaskManager(repo, file_printer)
    manager_file.show_tasks()
    print("\nGörevler 'tasks.txt' dosyasına yazıldı.")