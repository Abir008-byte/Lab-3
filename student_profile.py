def student_profile(**kwargs):
    for key,value in kwargs.items():
        print(f"{key} : {value}")
student_profile(Name="Abir",Age=19,Roll="081BEL008")