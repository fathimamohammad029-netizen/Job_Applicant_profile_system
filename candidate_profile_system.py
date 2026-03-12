class PersonalInfo:
    def __init__(self, name, dob, phone, email):
        self.name = name
        self.dob = dob
        self.phone = phone
        self.email = email

    def display_personal(self):
        print("Name:", self.name)
        print("DOB:", self.dob)
        print("Phone:", self.phone)
        print("Email:", self.email)


class Education(PersonalInfo):
    def __init__(self, name, dob, phone, email, degree, university, year, cgpa):
        super().__init__(name, dob, phone, email)
        self.degree = degree
        self.university = university
        self.year = year
        self.cgpa = cgpa

    def display_education(self):
        print("Degree:", self.degree)
        print("University:", self.university)
        print("Graduation Year:", self.year)
        print("CGPA:", self.cgpa)


class Experience(Education):
    def __init__(self, name, dob, phone, email, degree, university, year, cgpa,
                 company, role, years, skills):
        super().__init__(name, dob, phone, email, degree, university, year, cgpa)
        self.company = company
        self.role = role
        self.years = years
        self.skills = skills

    def display_experience(self):
        print("Company:", self.company)
        print("Role:", self.role)
        print("Experience:", self.years, "years")
        print("Skills:", self.skills)


class CandidateProfile(Experience):
    def display_profile(self):
        self.display_personal()
        self.display_education()
        self.display_experience()

        if self.years > 5:
            print("Eligible for Senior Role")
        else:
            print("Eligible for Junior Role")


c1 = CandidateProfile("Ali", "10-05-2000", "9876543210", "ali@email.com",
                      "B.Tech", "JNTU", 2022, 8.5,
                      "TCS", "Developer", 6, "Python")

c2 = CandidateProfile("Ravi", "12-08-2001", "9876500000", "ravi@email.com",
                      "B.Tech", "JNTU", 2023, 8.0,
                      "Infosys", "Tester", 2, "Java")

print("Candidate 1")
c1.display_profile()

print("\nCandidate 2")
c2.display_profile()
