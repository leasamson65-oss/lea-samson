import sys

class StudentManager:
    def __init__(self):
        # Main data structure: List (Array) of student dictionaries
        # Each student: {'id': int, 'name': str, 'grade': float}
        # Kept sorted by ID for binary search
        self.students = []
        
        # Dictionary for quick lookup by ID (integrates Dictionary data structure)
        self.student_dict = {}
        
        # Queue for pending operations (e.g., recent additions, integrates Queue)
        # Using a list as a simple queue (FIFO)
        self.pending_queue = []

    def add_student(self, student_id, name, grade):
        if student_id in self.student_dict:
            print("Student ID already exists.")
            return
        student = {'id': student_id, 'name': name, 'grade': grade}
        # Insert into sorted list (using binary search to find position)
        pos = self._binary_search_insert(student_id)
        self.students.insert(pos, student)
        self.student_dict[student_id] = student
        # Add to pending queue (for demonstration)
        self.pending_queue.append(f"Added student {student_id}")
        print("Student added successfully.")

    def edit_student(self, student_id, name=None, grade=None):
        if student_id not in self.student_dict:
            print("Student not found.")
            return
        student = self.student_dict[student_id]
        if name:
            student['name'] = name
        if grade is not None:
            student['grade'] = grade
        # Since list is sorted by ID, no need to re-sort
        print("Student updated successfully.")

    def delete_student(self, student_id):
        if student_id not in self.student_dict:
            print("Student not found.")
            return
        # Remove from list (find index)
        index = self._binary_search_index(student_id)
        if index != -1:
            del self.students[index]
        del self.student_dict[student_id]
        print("Student deleted successfully.")

    def search_student(self, student_id):
        # Binary search on the sorted list
        index = self._binary_search_index(student_id)
        if index != -1:
            student = self.students[index]
            print(f"ID: {student['id']}, Name: {student['name']}, Grade: {student['grade']}")
        else:
            print("Student not found.")

    def display_sorted(self, sort_by='name'):
        if not self.students:
            print("No students to display.")
            return
        # Create a copy to sort
        sorted_students = self.students.copy()
        # Use Quick Sort (implemented below)
        self._quick_sort(sorted_students, 0, len(sorted_students) - 1, key=lambda s: s[sort_by])
        print(f"Sorted by {sort_by}:")
        for student in sorted_students:
            print(f"ID: {student['id']}, Name: {student['name']}, Grade: {student['grade']}")

    def _binary_search_index(self, student_id):
        # Binary search for index
        left, right = 0, len(self.students) - 1
        while left <= right:
            mid = (left + right) // 2
            if self.students[mid]['id'] == student_id:
                return mid
            elif self.students[mid]['id'] < student_id:
                left = mid + 1
            else:
                right = mid - 1
        return -1

    def _binary_search_insert(self, student_id):
        # Find insertion point for sorted list
        left, right = 0, len(self.students)
        while left < right:
            mid = (left + right) // 2
            if self.students[mid]['id'] < student_id:
                left = mid + 1
            else:
                right = mid
        return left

    def _quick_sort(self, arr, low, high, key):
        if low < high:
            pi = self._partition(arr, low, high, key)
            self._quick_sort(arr, low, pi - 1, key)
            self._quick_sort(arr, pi + 1, high, key)

    def _partition(self, arr, low, high, key):
        pivot = key(arr[high])
        i = low - 1
        for j in range(low, high):
            if key(arr[j]) <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        return i + 1

    def show_pending(self):
        # Display queue contents
        if not self.pending_queue:
            print("No pending operations.")
        else:
            print("Pending operations:")
            for op in self.pending_queue:
                print(op)
            # Clear queue after showing (FIFO)
            self.pending_queue.clear()

def main():
    manager = StudentManager()
    while True:
        print("\nStudent Record Manager")
        print("1. Add Student")
        print("2. Edit Student")
        print("3. Delete Student")
        print("4. Search Student by ID")
        print("5. Display Sorted by Name")
        print("6. Display Sorted by Grade")
        print("7. Show Pending Operations")
        print("8. Exit")
        choice = input("Enter choice: ")
        
        if choice == '1':
            try:
                student_id = int(input("Enter ID: "))
                name = input("Enter Name: ")
                grade = float(input("Enter Grade: "))
                manager.add_student(student_id, name, grade)
            except ValueError:
                print("Invalid input.")
        elif choice == '2':
            try:
                student_id = int(input("Enter ID: "))
                name = input("Enter new Name (leave blank to skip): ")
                grade_input = input("Enter new Grade (leave blank to skip): ")
                grade = float(grade_input) if grade_input else None
                manager.edit_student(student_id, name if name else None, grade)
            except ValueError:
                print("Invalid input.")
        elif choice == '3':
            try:
                student_id = int(input("Enter ID: "))
                manager.delete_student(student_id)
            except ValueError:
                print("Invalid input.")
        elif choice == '4':
            try:
                student_id = int(input("Enter ID: "))
                manager.search_student(student_id)
            except ValueError:
                print("Invalid input.")
        elif choice == '5':
            manager.display_sorted('name')
        elif choice == '6':
            manager.display_sorted('grade')
        elif choice == '7':
            manager.show_pending()
        elif choice == '8':
            print("Exiting...")
            sys.exit()
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()