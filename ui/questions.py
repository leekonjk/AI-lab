"""
SmartEd Quiz Questions
======================
This module contains all quiz questions for the student assessment.

Question Types:
- choice: Multiple choice buttons with emoji icons
- slider: Numeric slider for ranges

Question Categories:
1. Basic Info (gender, age, address, travel time)
2. Family (size, parents, education, jobs, guardian, relationships)
3. Study & School (reason, study time, failures, absences)
4. Support & Resources (school support, family support, tutoring, internet, goals)
5. Grades (G1, G2)
"""

# Total number of questions in the quiz
NUM_QUESTIONS = 23

# All quiz questions with their configurations
QUESTIONS = [
    # =========================================================================
    # SECTION 1: BASIC INFO
    # Questions about student's basic demographic information
    # =========================================================================
    {
        "id": "sex",
        "q": "What is the student's gender?",
        "hint": "Select gender",
        "type": "choice",
        "opts": [
            {"e": "👨", "t": "Male", "v": "M"},
            {"e": "👩", "t": "Female", "v": "F"}
        ]
    },
    {
        "id": "age",
        "q": "How old is the student?",
        "hint": "Age in years (15-22)",
        "type": "number",
        "min": 15,
        "max": 22,
        "default": 17
    },
    {
        "id": "address",
        "q": "Where does the student live?",
        "hint": "Urban or rural area",
        "type": "choice",
        "opts": [
            {"e": "🏙️", "t": "Urban", "v": "U"},
            {"e": "🌳", "t": "Rural", "v": "R"}
        ]
    },
    {
        "id": "traveltime",
        "q": "Travel time to school?",
        "hint": "How long to get to school",
        "type": "choice",
        "opts": [
            {"e": "🚶", "t": "<15 min", "v": 1},
            {"e": "🚌", "t": "15-30 min", "v": 2},
            {"e": "🚗", "t": "30-60 min", "v": 3},
            {"e": "🚂", "t": ">1 hour", "v": 4}
        ]
    },
    
    # =========================================================================
    # SECTION 2: FAMILY
    # Questions about family structure and parental background
    # =========================================================================
    {
        "id": "famsize",
        "q": "What is the family size?",
        "hint": "Number of family members",
        "type": "choice",
        "opts": [
            {"e": "👨‍👩‍👦", "t": "≤3 members", "v": "LE3"},
            {"e": "👨‍👩‍👧‍👦", "t": ">3 members", "v": "GT3"}
        ]
    },
    {
        "id": "Pstatus",
        "q": "Parents living together?",
        "hint": "Parent's cohabitation status",
        "type": "choice",
        "opts": [
            {"e": "💑", "t": "Together", "v": "T"},
            {"e": "💔", "t": "Apart", "v": "A"}
        ]
    },
    {
        "id": "Medu",
        "q": "Mother's education level?",
        "hint": "Highest education completed",
        "type": "choice",
        "opts": [
            {"e": "🚫", "t": "None", "v": 0},
            {"e": "🎒", "t": "Primary (4th)", "v": 1},
            {"e": "📚", "t": "Middle (9th)", "v": 2},
            {"e": "🎓", "t": "Secondary", "v": 3},
            {"e": "👩‍🎓", "t": "Higher Edu", "v": 4}
        ]
    },
    {
        "id": "Fedu",
        "q": "Father's education level?",
        "hint": "Highest education completed",
        "type": "choice",
        "opts": [
            {"e": "🚫", "t": "None", "v": 0},
            {"e": "🎒", "t": "Primary (4th)", "v": 1},
            {"e": "📚", "t": "Middle (9th)", "v": 2},
            {"e": "🎓", "t": "Secondary", "v": 3},
            {"e": "👨‍🎓", "t": "Higher Edu", "v": 4}
        ]
    },
    {
        "id": "Mjob",
        "q": "Mother's job?",
        "hint": "Mother's occupation",
        "type": "choice",
        "opts": [
            {"e": "🏠", "t": "Home", "v": "at_home"},
            {"e": "🏥", "t": "Health", "v": "health"},
            {"e": "👩‍🏫", "t": "Teacher", "v": "teacher"},
            {"e": "💼", "t": "Services", "v": "services"},
            {"e": "🔧", "t": "Other", "v": "other"}
        ]
    },
    {
        "id": "Fjob",
        "q": "Father's job?",
        "hint": "Father's occupation",
        "type": "choice",
        "opts": [
            {"e": "🏠", "t": "Home", "v": "at_home"},
            {"e": "🏥", "t": "Health", "v": "health"},
            {"e": "👨‍🏫", "t": "Teacher", "v": "teacher"},
            {"e": "💼", "t": "Services", "v": "services"},
            {"e": "🔧", "t": "Other", "v": "other"}
        ]
    },
    {
        "id": "guardian",
        "q": "Who is the student's guardian?",
        "hint": "Primary guardian",
        "type": "choice",
        "opts": [
            {"e": "👩", "t": "Mother", "v": "mother"},
            {"e": "👨", "t": "Father", "v": "father"},
            {"e": "👤", "t": "Other", "v": "other"}
        ]
    },
    {
        "id": "famrel",
        "q": "Quality of family relationships?",
        "hint": "How is the relationship with family?",
        "type": "choice",
        "opts": [
            {"e": "😠", "t": "Very Bad", "v": 1},
            {"e": "🙁", "t": "Bad", "v": 2},
            {"e": "😐", "t": "Neutral", "v": 3},
            {"e": "🙂", "t": "Good", "v": 4},
            {"e": "🥰", "t": "Excellent", "v": 5}
        ]
    },
    
    # =========================================================================
    # SECTION 3: STUDY & SCHOOL
    # Questions about academic behavior and school-related factors
    # =========================================================================
    {
        "id": "reason",
        "q": "Reason for choosing this school?",
        "hint": "Main reason for school choice",
        "type": "choice",
        "opts": [
            {"e": "🏠", "t": "Close to home", "v": "home"},
            {"e": "🏆", "t": "Reputation", "v": "reputation"},
            {"e": "📚", "t": "Course", "v": "course"},
            {"e": "🤷", "t": "Other", "v": "other"}
        ]
    },
    {
        "id": "studytime",
        "q": "Weekly study time?",
        "hint": "Hours spent studying per week",
        "type": "choice",
        "opts": [
            {"e": "😴", "t": "<2 hours", "v": 1},
            {"e": "📖", "t": "2-5 hours", "v": 2},
            {"e": "📚", "t": "5-10 hours", "v": 3},
            {"e": "🤓", "t": ">10 hours", "v": 4}
        ]
    },
    {
        "id": "failures",
        "q": "Number of past class failures?",
        "hint": "How many classes failed before",
        "type": "choice",
        "opts": [
            {"e": "✅", "t": "None", "v": 0},
            {"e": "1️⃣", "t": "One", "v": 1},
            {"e": "2️⃣", "t": "Two", "v": 2},
            {"e": "😰", "t": "Three+", "v": 3}
        ]
    },
    {
        "id": "absences",
        "q": "Number of school absences?",
        "hint": "Total absences this year (0-93)",
        "type": "number",
        "min": 0,
        "max": 93,
        "default": 4
    },
    
    # =========================================================================
    # SECTION 4: SUPPORT & RESOURCES
    # Questions about educational support and resources available
    # =========================================================================
    {
        "id": "schoolsup",
        "q": "Extra educational support from school?",
        "hint": "Does school provide extra help?",
        "type": "choice",
        "opts": [
            {"e": "✅", "t": "Yes", "v": "yes"},
            {"e": "❌", "t": "No", "v": "no"}
        ]
    },
    {
        "id": "famsup",
        "q": "Family educational support?",
        "hint": "Does family help with studies?",
        "type": "choice",
        "opts": [
            {"e": "✅", "t": "Yes", "v": "yes"},
            {"e": "❌", "t": "No", "v": "no"}
        ]
    },
    {
        "id": "paid",
        "q": "Extra paid classes?",
        "hint": "Attending paid tutoring/classes?",
        "type": "choice",
        "opts": [
            {"e": "✅", "t": "Yes", "v": "yes"},
            {"e": "❌", "t": "No", "v": "no"}
        ]
    },
    {
        "id": "internet",
        "q": "Internet access at home?",
        "hint": "Do they have internet?",
        "type": "choice",
        "opts": [
            {"e": "🌐", "t": "Yes", "v": "yes"},
            {"e": "❌", "t": "No", "v": "no"}
        ]
    },
    {
        "id": "higher",
        "q": "Wants to pursue higher education?",
        "hint": "Plans to attend university",
        "type": "choice",
        "opts": [
            {"e": "🎓", "t": "Yes", "v": "yes"},
            {"e": "🚫", "t": "No", "v": "no"}
        ]
    },
    
    # =========================================================================
    # SECTION 5: GRADES
    # Previous period grades (G1 and G2) used for prediction
    # =========================================================================
    {
        "id": "G1",
        "q": "First period grade (G1)?",
        "hint": "Grade from first evaluation (0-20)",
        "type": "number",
        "min": 0,
        "max": 20,
        "default": 12
    },
    {
        "id": "G2",
        "q": "Second period grade (G2)?",
        "hint": "Grade from second evaluation (0-20)",
        "type": "number",
        "min": 0,
        "max": 20,
        "default": 12
    },
]

# Add question labels dynamically (Question X of Y)
for i, q in enumerate(QUESTIONS):
    q['label'] = f"Question {i+1} of {NUM_QUESTIONS}"


def get_default_answers():
    """
    Get default values for all answers.
    Used to initialize session state.
    
    Returns:
        dict: Default values for all question IDs
    """
    return {
        'school': 'GP', 'sex': 'M', 'age': 17, 'address': 'U', 'famsize': 'GT3',
        'Pstatus': 'T', 'Medu': 2, 'Fedu': 2, 'Mjob': 'other', 'Fjob': 'other',
        'reason': 'course', 'guardian': 'mother', 'traveltime': 2, 'studytime': 2,
        'failures': 0, 'schoolsup': 'no', 'famsup': 'yes', 'paid': 'no',
        'activities': 'yes', 'nursery': 'yes', 'higher': 'yes', 'internet': 'yes',
        'romantic': 'no', 'famrel': 4, 'freetime': 3, 'goout': 3,
        'Dalc': 1, 'Walc': 1, 'health': 3, 'absences': 5, 'G1': 12, 'G2': 12
    }
