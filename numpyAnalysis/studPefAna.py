

import numpy as np
students = np.array([
    [75, 80, 65],
    [90, 85, 95],
    [45, 55, 60],
    [88, 92, 85],
    [60, 65, 70]
])
#Rows represent students; columns represent subjects.


#Total marks of each student.
import numpy as np
totals = students.sum(axis=1)
student_avgs = students.mean(axis=1)
top_student = int(np.argmax(totals))
subject_avgs = students.mean(axis=0)
above_80_idx = np.where(student_avgs > 80)[0]
top_subject = int(np.argmax(subject_avgs))
print("1. Totals per student:", totals)
print("2. Avg per student:", np.round(student_avgs, 2))
print(f"3. Highest-scoring student: index {top_student} (Student #{top_student + 1}, total={totals[top_student]})")
print("4. Avg per subject:", np.round(subject_avgs, 2))
print("5. Students > 80 avg (indices):", above_80_idx, "-> Student #s:", above_80_idx + 1)
print(f"6. Highest-avg subject: index {top_subject} (Subject #{top_subject + 1}, avg={subject_avgs[top_subject]:.2f})")