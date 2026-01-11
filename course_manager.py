# Course class
class Course:
    def __init__(self, course_id, name):
        self.course_id = course_id      # course ID
        self.name = name                # course name
        self.prerequisites = set()      # prerequisites


# Manager class
class CourseManager:
    def __init__(self):
        self.all_courses = {}           # store courses

    def add_course(self, course_id, name):
        if course_id in self.all_courses:
            print("This course already exists.")
            return
        self.all_courses[course_id] = Course(course_id, name)
        print("Course added.")

    def add_prerequisite(self, course_id, prereq_id):
        if course_id == prereq_id:
            print("A course cannot depend on itself.")
            return
        if course_id not in self.all_courses or prereq_id not in self.all_courses:
            print("Course or prerequisite not found.")
            return
        if self._will_create_cycle(course_id, prereq_id):
            print("This will create a cycle.")
            return
        self.all_courses[course_id].prerequisites.add(prereq_id)
        print("Prerequisite added.")

    def remove_course(self, course_id):
        if course_id not in self.all_courses:
            print("Course not found.")
            return
        del self.all_courses[course_id]
        for c in self.all_courses.values():
            c.prerequisites.discard(course_id)
        print("Course removed.")

    def show_prerequisites(self, course_id):
        if course_id not in self.all_courses:
            print("Course not found.")
            return
        prereqs = self._get_all_prerequisites(course_id)
        print("Prerequisites:", prereqs if prereqs else "None")

    def check_enrollment(self, course_id, completed_courses):
        if course_id not in self.all_courses:
            print("Course not found.")
            return
        required = set(self._get_all_prerequisites(course_id))
        if required.issubset(set(completed_courses)):
            print("You can enroll.")
        else:
            print("Missing:", list(required - set(completed_courses)))

    def _get_all_prerequisites(self, course_id):
        result = []
        visited = set()

        def dfs(current):
            for p in self.all_courses[current].prerequisites:
                if p not in visited:
                    visited.add(p)
                    result.append(p)
                    dfs(p)

        dfs(course_id)
        return result

    def _will_create_cycle(self, course_id, prereq_id):
        visited = set()

        def dfs(current):
            if current == course_id:
                return True
            for p in self.all_courses[current].prerequisites:
                if p not in visited:
                    visited.add(p)
                    if dfs(p):
                        return True
            return False

        return dfs(prereq_id)


def main():
    manager = CourseManager()

    while True:
        print("\n1. Add Course")
        print("2. Add Prerequisite")
        print("3. Remove Course")
        print("4. Show Prerequisites")
        print("5. Check Enrollment")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            cid = input("Course ID: ")
            name = input("Course name: ")
            manager.add_course(cid, name)

        elif choice == "2":
            cid = input("Course ID: ")
            pid = input("Prerequisite ID: ")
            manager.add_prerequisite(cid, pid)

        elif choice == "3":
            cid = input("Course ID to remove: ")
            manager.remove_course(cid)

        elif choice == "4":
            cid = input("Course ID: ")
            manager.show_prerequisites(cid)

        elif choice == "5":
            cid = input("Course ID: ")
            completed = input("Completed courses (comma separated): ")
            completed_list = [c.strip() for c in completed.split(",") if c.strip()]
            manager.check_enrollment(cid, completed_list)

        elif choice == "6":
            print("Exiting.")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
