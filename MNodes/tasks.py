import json
import readline

class TaskNode:
    def __init__(self, title, content="", tags=None):
        self.title = title
        self.content = content
        self.tags = set(tags) if tags else set()
        self.parents = set()  # Tasks that must be done before this one
        self.children = set() # Tasks that depend on this one

    def add_parent(self, parent_node):
        self.parents.add(parent_node)
        parent_node.children.add(self)

    def add_tag(self, tag):
        self.tags.add(tag)

    def mark_done(self):
        self.tags.add("done")

    def is_done(self):
        return "done" in self.tags

    def is_accessible(self):
        # A task is accessible if all its parents are done
        return all(parent.is_done() for parent in self.parents)

    def to_dict(self):
        return {
            "title": self.title,
            "content": self.content,
            "tags": list(self.tags),
            "parents": [parent.title for parent in self.parents],
        }

    @classmethod
    def from_dict(cls, node_dict, tasks):
        node = cls(node_dict["title"], node_dict["content"], node_dict["tags"])
        for parent_title in node_dict["parents"]:
            if parent_title in tasks:
                node.add_parent(tasks[parent_title])
        return node

### gpt'd till here
class TaskManager:
    def __init__(self):
        self.tasks = {}  # title -> TaskNode

    def add_task(self, title, content="", tags=None):
        if title not in self.tasks:
            self.tasks[title] = TaskNode(title, content, tags)
        return self.tasks[title]

    def set_dependency(self, child_title, parent_title):
        child = self.tasks.get(child_title)
        parent = self.tasks.get(parent_title)
        if child and parent:
            child.add_parent(parent)

    def filter_by_tag(self, tag):
        return [task for task in self.tasks.values() if tag in task.tags]

    def get_accessible_tasks(self):
        return [task for task in self.tasks.values() if task.is_accessible() and not task.is_done()]

    def save_to_json(self, filename="tasks.json"):
        data = {title: node.to_dict() for title, node in self.tasks.items()}
        with open(filename, "w") as f:
            json.dump(data, f, indent=4)

    def load_from_json(self, filename="tasks.json"):
        try:
            with open(filename, "r") as f:
                data = json.load(f)
            self.tasks = {}
            # First, create all nodes without dependencies
            for title, node_data in data.items():
                self.tasks[title] = TaskNode.from_dict(node_data, self.tasks)
            # Now, set dependencies
            for title, node_data in data.items():
                node = self.tasks[title]
                for parent_title in node_data["parents"]:
                    if parent_title in self.tasks:
                        node.add_parent(self.tasks[parent_title])
        except FileNotFoundError:
            print("No saved tasks found.")

    def get_task_titles(self):
        return list(self.tasks.keys())

    def setup_tab_completion(self):
        def completer(text, state):
            options = [title for title in self.get_task_titles() if text in title]
            try:
                return options[state]
            except IndexError:
                return None

        readline.set_completer(completer)
        readline.parse_and_bind("tab: complete")


def main():
    manager = TaskManager()
    manager.load_from_json()  # Load tasks at startup
    manager.setup_tab_completion()  # enables tab-complete
    while True:
        print("\nOptions:")
        print("1. Add Task")
        print("2. Set Dependency")
        print("3. Mark Task as Done")
        print("4. View Accessible Tasks")
        print("5. View Tasks by Tag")
        print("6. Save Tasks to JSON")
        print("7. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            title = input("Enter task title: ")
            content = input("Enter task content (optional): ")
            tags = input("Enter tags (comma-separated, optional): ").split(",")
            manager.add_task(title, content, tags)
        elif choice == "2":
            child = input("Enter child task title: ")
            # child = manager.find_task_by_partial_name(child) or child     # LMAO a full-on hallucination. this is the first time I see it!
            parent = input("Enter parent task title: ")
            # parent = manager.find_task_by_partial_name(parent) or parent
            if child in manager.tasks and parent in manager.tasks:
                manager.set_dependency(child, parent)
            else:
                print("Task not found. Check spelling or add the task first.")
        elif choice == "3":
            title = input("Enter task title to mark as done: ")
            # title = manager.find_task_by_partial_name(title) or title
            if title in manager.tasks:
                manager.tasks[title].mark_done()
            else:
                print("Task not found. Check spelling or add the task first.")
        # elif choice == "2":
        #     child = input("Enter child task title: ")
        #     parent = input("Enter parent task title: ")
        #     manager.set_dependency(child, parent)
        # elif choice == "3":
        #     title = input("Enter task title to mark as done: ")
        #     if title in manager.tasks:
        #         manager.tasks[title].mark_done()
        elif choice == "4":
            accessible = manager.get_accessible_tasks()
            print("\nAccessible Tasks:")
            for task in accessible:
                print(f"- {task.title}")
        elif choice == "5":
            tag = input("Enter tag to filter by: ")
            filtered = manager.filter_by_tag(tag)
            print(f"\nTasks with tag '{tag}':")
            for task in filtered:
                print(f"- {task.title}")
        elif choice == "6":
            manager.save_to_json()
            print("Tasks saved to tasks.json")
        elif choice == "7":
            manager.save_to_json()  # Auto-save on exit
            break

if __name__ == "__main__":
    main()
