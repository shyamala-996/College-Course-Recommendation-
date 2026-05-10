'''
College Course Recommendation
Objective
Recommend courses based on student interests.
Requirements
    Skill assessment
    Interest survey
    Previous academic performance
    Similar student matching
    Recommended course list
'''

# Student Interest Dataset Creation
import pandas as pd

data = {
    "student_id": [1, 2, 3, 4, 5, 6],
    "skill": [
        "Programming",
        "Mathematics",
        "Biology",
        "Design",
        "Programming",
        "Physics"
    ],
    "interest": [
        "AI",
        "Data Science",
        "Medical",
        "Animation",
        "Web Development",
        "Engineering"
    ],
    "academic_score": [
        88,
        92,
        85,
        75,
        90,
        87
    ],
    "recommended_course": [
        "B.Tech AI",
        "B.Sc Data Science",
        "MBBS",
        "B.Des Animation",
        "BCA",
        "B.Tech Mechanical"
    ]
}

df = pd.DataFrame(data)

df.to_csv(
    "college_course_dataset.csv",
    index=False
)

print("Dataset Created Successfully")
print(df)

# Skill Assessment Analysis
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------------
# Load Dataset
# -----------------------------------
data = pd.read_csv(
    "college_course_dataset.csv"
)

# -----------------------------------
# Skill Count
# -----------------------------------
skill_count = data['skill'].value_counts()

print(skill_count)

# -----------------------------------
# Graph
# -----------------------------------
skill_count.plot(kind='bar')
plt.xlabel("Skills")
plt.ylabel("Student Count")
plt.title("Skill Assessment Analysis")
plt.show()

# Interest Survey Analysis
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------------
# Load Dataset
# -----------------------------------
data = pd.read_csv(
    "college_course_dataset.csv"
)

# -----------------------------------
# Interest Count
# -----------------------------------
interest_count = data[
    'interest'
].value_counts()

print(interest_count)

# -----------------------------------
# Pie Chart
# -----------------------------------
plt.figure(figsize=(7, 7))

plt.pie(
    interest_count,
    labels=interest_count.index,
    autopct='%1.1f%%'
)

plt.title("Interest Survey")

plt.show()

# Academic Performance Analysis
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------------
# Load Dataset
# -----------------------------------
data = pd.read_csv(
    "college_course_dataset.csv"
)

# -----------------------------------
# Graph
# -----------------------------------
plt.figure(figsize=(8, 5))

plt.bar(
    data['student_id'].astype(str),
    data['academic_score']
)

plt.xlabel("Student ID")
plt.ylabel("Academic Score")
plt.title("Academic Performance")
plt.show()

# Similar Student Matching
import pandas as pd

# -----------------------------------
# Load Dataset
# -----------------------------------
data = pd.read_csv(
    "college_course_dataset.csv"
)

# -----------------------------------
# User Input
# -----------------------------------
skill = input(
    "Enter Your Skill: "
)

interest = input(
    "Enter Your Interest: "
)

# -----------------------------------
# Similar Students
# -----------------------------------
similar_students = data[
    (data['skill'] == skill) &
    (data['interest'] == interest)
]

print("\nSimilar Students Found")

print(similar_students)

# Course Recommendation System
import pandas as pd

# -----------------------------------
# Load Dataset
# -----------------------------------
data = pd.read_csv(
    "college_course_dataset.csv"
)

# -----------------------------------
# User Input
# -----------------------------------
skill = input(
    "Enter Your Skill: "
)

interest = input(
    "Enter Your Interest: "
)

academic_score = float(
    input("Enter Academic Score: ")
)

# -----------------------------------
# Recommendation Logic
# -----------------------------------
recommendations = data[
    (data['skill'] == skill) &
    (data['interest'] == interest)
]

# -----------------------------------
# Output
# -----------------------------------
if len(recommendations) > 0:

    print("\nRecommended Courses")

    print(
        recommendations[
            ['recommended_course']
        ].drop_duplicates()
    )

else:

    print(
        "\nNo Exact Match Found"
    )

    # Alternative Recommendation
    alternative = data[
        data['academic_score']
        <= academic_score
    ]

    print("\nAlternative Courses")

    print(
        alternative[
            ['recommended_course']
        ].drop_duplicates()
    )

# Recommended Course Dashboard
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------------
# Load Dataset
# -----------------------------------
data = pd.read_csv(
    "college_course_dataset.csv"
)

# -----------------------------------
# Course Count
# -----------------------------------
course_count = data[
    'recommended_course'
].value_counts()

# -----------------------------------
# Graph
# -----------------------------------
plt.figure(figsize=(10, 5))

plt.bar(
    course_count.index,
    course_count.values
)

plt.xticks(rotation=30)
plt.xlabel("Courses")
plt.ylabel("Recommendation Count")
plt.title("Recommended Course Dashboard")
plt.show()

# Search Course System
import pandas as pd

# -----------------------------------
# Load Dataset
# -----------------------------------
data = pd.read_csv(
    "college_course_dataset.csv"
)

# -----------------------------------
# Search Input
# -----------------------------------
course = input(
    "Enter Course Name: "
)

# -----------------------------------
# Search
# -----------------------------------
results = data[
    data['recommended_course']
    .str.contains(
        course,
        case=False
    )
]

print("\nSearch Results")

print(results)