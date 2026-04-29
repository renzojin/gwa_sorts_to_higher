class StudentGWAProcessor:
    """Process student records and find highest GWA"""

    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def read_students(self):
        """Read students from file (format: name GWA or name,GWA)"""
        try:
            with open(self.filename, 'r') as file:
                for line in file:
                    line = line.strip()
                    if not line:
                        continue

                    if ',' in line:
                        name, gwa = line.split(',')
                    else:
                        name, gwa = line.rsplit(' ', 1)

                    self.students.append((name.strip(), float(gwa)))
            return True
        except FileNotFoundError:
            print(f"Error: {self.filename} not found!")
            return False

    def find_highest_gwa(self):
        """Find student with lowest GWA (highest performance)"""
        if not self.students:
            return None
        return min(self.students, key=lambda x: x[1])

    def process(self):  # This line was incorrectly indented
        """Display student with highest GWA"""
        if not self.read_students():
            return
        name, gwa = self.find_highest_gwa()
        print(f"\nStudent with Highest GWA:")
        print(f"Name: {name}")
        print(f"GWA: {gwa:.2f}")


if __name__ == "__main__":
    StudentGWAProcessor("students.txt").process()