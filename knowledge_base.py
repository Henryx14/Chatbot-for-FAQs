def get_local_answer(query):
    # Convert query to lowercase to ensure we catch keywords regardless of typing
    query = query.lower()

    # 1. CGPA Logic
    if "cgpa" in query or "calculate gpa" in query:
        return "**📊 FUTO CGPA Calculation Guide:**\n\nTo calculate your CGPA at FUTO, follow this standard NUC formula:\n1. Multiply your course **Credit Units** by your **Grade Points** (A=5, B=4, C=3, D=2, E=1, F=0) to get your Total Quality Points (TQP).\n2. Divide your TQP by the Total Credit Registered (TCR).\n\n*Formula: CGPA = TQP / TCR*"

    # 2. Portal Payment Logic
    elif "portal" in query and ("payment" in query or "issue" in query or "resolve" in query):
        return "**🌐 FUTO Portal Payment Resolution:**\n\nIf you are experiencing payment issues on the official portal (portal.futo.edu.ng):\n* **Debited but no receipt:** Do not pay again. Wait 24 hours for the Remita network to sync or auto-reverse.\n* **Browser issues:** Clear your browser cache or use Google Chrome in Incognito mode.\n* **Escalation:** Visit the ICT Center (FUTO FIMS) with your Remita RRR printout and bank statement."

    # 3. Vice Chancellor Logic
    elif "vice-chancellor" in query or " vc " in query or "who is the vc" in query:
        return "**👨‍🏫 University Leadership:**\n\nThe current Vice-Chancellor of the Federal University of Technology Owerri (FUTO) is **Prof. Nnenna Nnannaya Oti**. She assumed office in 2021 as the 8th substantive and 1st female Vice-Chancellor of the institution."

    # 4. NYSC Logic
    elif "nysc" in query or "mobilization" in query:
        return "**🟢 NYSC Mobilization:**\n\nEnsure your name is on the JAMB matriculation list. Check the Student Affairs division notice board for the internal mobilization list before the official Senate upload."

    # If no keywords match, return None to trigger the web search (agent_brain.py)
    return None
