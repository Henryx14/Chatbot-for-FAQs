# knowledge_base.py
# The Local FUTO Database for the Academic FAQ Agent

FUTO_FAQS = {
    "futo portal issues": "For portal login, school fees payment, and course registration, ensure you are using the official FUTO portal at portal.futo.edu.ng. If you experience 'Invalid Registration Number' or payment generation errors, visit the FUTO ICT Center for manual resolution.",
    
    "calculate cgpa (5.0 scale)": "FUTO operates strictly on a 5.0 grading scale: A=5, B=4, C=3, D=2, E=1, F=0. To calculate your CGPA: Multiply the credit units of each course by your grade point to get your Quality Points. Sum all Quality Points and divide by your Total Registered Units.",
    
    "gst & carryover rules": "In FUTO, GST courses are compulsory for graduation. If you fail a GST or core departmental course, it becomes a carryover. You MUST register carryover courses first before adding any new semester courses. Failure to clear them will delay your graduation.",
    
    "nysc senate list & clearance": "For NYSC mobilization, FUTO requires your final results to be approved by the University Senate. You must complete your final departmental and library clearance. Ensure your name and details match exactly on your JAMB Admission Letter and the FUTO portal. The Student Affairs division handles the final list compilation.",
    
    "academic calendar / deadlines": "Always refer to the latest revised academic calendar released by the FUTO Senate. Check the official website (futo.edu.ng) or your Class Rep for exact dates regarding matriculation, mid-semester tests, exam commencement, and portal closure deadlines.",
    
    "hostel allocation guide": "FUTO hostel allocation (including NDDC and standard hostels) is done strictly online via portal.futo.edu.ng. It is on a first-come, first-served basis. You MUST have fully paid your school fees for the current session to access the hostel allocation menu."
}

def get_local_answer(user_query):
    query_lower = user_query.lower()
    for keyword, answer in FUTO_FAQS.items():
        if keyword in query_lower:
            return answer
    return None