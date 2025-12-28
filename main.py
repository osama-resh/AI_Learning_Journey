# user_name = input("Please enter your name: ")
# user_age = input("How old are you? ")
# favorite_language = input("What is your favorite programming language (Python, Java...)?")

# print("\n--- Summary of Your Input ---")

# print(f"Name: {user_name}")
# print(f"Age: {user_age}")
# print(f"Favorite Language: {favorite_language}")
    
# print("\nThank you for using this program.") 

import pandas as pd

# نسوي جدول بيانات صغير وهمي
data = {
    'الاسم': ['Osama', 'Ali'],
    'التخصص': ['AI', 'CS'],
    'الحالة': ['Ready 🚀', 'Loading...']
}

# نحول البيانات لجدول باستخدام مكتبة pandas اللي تو نزلناها
df = pd.DataFrame(data)

print("--- نتيجة الاختبار ---")
print(df)
