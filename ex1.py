class StudentManager:

    def __init__(self):
        self.students: list[Student] = []


    def menu(self):

        while True:

            print("""
========== STUDENT MANAGEMENT ==========
1. Thêm sinh viên
2. Hiển thị danh sách
3. Cập nhật điểm sinh viên
4. Xóa sinh viên
5. Tìm kiếm sinh viên
6. Thoát
========================================
""")


            choice = input("Chọn chức năng: ")


            match choice:

                case "1":
                    self.add_student()

                case "2":
                    self.show_all()

                case "3":
                    self.update_student()

                case "4":
                    self.delete_student()

                case "5":
                    self.search_student()

                case "6":
                    print("Thoát chương trình")
                    break

                case _:
                    print("Lựa chọn không hợp lệ")



    # tìm sinh viên theo mã
    def find_student(self, stu_id):

        for stu in self.students:

            if stu.id == stu_id:
                return stu

        return None



    # kiểm tra điểm
    def check_score(self, scores):

        for score in scores:

            if score < 0 or score > 10:
                return False

        return True




    def add_student(self):

        stu_id = input("Nhập mã SV: ").strip()


        if not stu_id:

            print("Không có mã SV")
            return



        if self.find_student(stu_id):

            print("Mã SV đã tồn tại")
            return



        stu_name = input("Nhập tên SV: ").strip()


        if not stu_name:

            print("Không có tên SV")
            return



        try:

            theory = float(input("Nhập điểm lý thuyết: "))
            practice = float(input("Nhập điểm thực hành: "))
            project = float(input("Nhập điểm đồ án: "))


        except ValueError:

            print("Điểm phải là số")
            return



        scores = [
            theory,
            practice,
            project
        ]


        if not self.check_score(scores):

            print("Điểm phải từ 0 - 10")
            return



        student = Student(
            stu_id,
            stu_name,
            theory,
            practice,
            project
        )


        student.calculate_final_score()
        student.classify_academic_rank()


        self.students.append(student)


        print("Thêm sinh viên thành công")





    def show_all(self):


        if not self.students:

            print("Danh sách trống")
            return



        print(
            f"{'Mã':<10}|"
            f"{'Tên':<20}|"
            f"{'LT':<8}|"
            f"{'TH':<8}|"
            f"{'DA':<8}|"
            f"{'Tổng':<8}|"
            f"{'Học lực':<15}"
        )



        for stu in self.students:


            print(
                f"{stu.id:<10}|"
                f"{stu.name:<20}|"
                f"{stu.theory_score:<8.2f}|"
                f"{stu.practice_score:<8.2f}|"
                f"{stu.project_score:<8.2f}|"
                f"{stu.final_score:<8.2f}|"
                f"{stu.academic_rank:<15}"
            )





    def update_student(self):


        stu_id = input("Nhập mã SV cần cập nhật: ").strip()


        stu = self.find_student(stu_id)



        if not stu:

            print("Không tìm thấy sinh viên")
            return



        try:

            theory = float(input("Nhập điểm lý thuyết: "))
            practice = float(input("Nhập điểm thực hành: "))
            project = float(input("Nhập điểm đồ án: "))


        except ValueError:

            print("Điểm phải là số")
            return



        scores = [
            theory,
            practice,
            project
        ]



        if not self.check_score(scores):

            print("Điểm phải từ 0 - 10")
            return




        stu.update_theory_score(theory)
        stu.update_practice_score(practice)
        stu.update_project_score(project)



        stu.calculate_final_score()
        stu.classify_academic_rank()



        print("Cập nhật thành công")







    def delete_student(self):


        stu_id = input("Nhập mã SV cần xóa: ").strip()



        for index, stu in enumerate(self.students):


            if stu.id == stu_id:


                choice = input(
                    "Bạn chắc chắn muốn xóa? (Y/N): "
                )



                if choice.lower() == "y":


                    self.students.pop(index)


                    print("Xóa thành công")


                else:

                    print("Đã hủy")



                return



        print("Không tìm thấy sinh viên")







    def search_student(self):


        keyword = input("Nhập tên cần tìm: ").strip()



        result = []



        for stu in self.students:


            if keyword.lower() in stu.name.lower():

                result.append(stu)




        if not result:


            print("Không tìm thấy")

            return



        print("Kết quả tìm kiếm:")



        for stu in result:


            print(
                f"{stu.id} | "
                f"{stu.name} | "
                f"{stu.final_score:.2f} | "
                f"{stu.academic_rank}"
            )