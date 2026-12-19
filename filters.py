# Funciones

def should_delete(email, limit_date, keyword=None):
    keyword_matches = True

    # Lógica para las keywords 
    if keyword is not None:

        keyword = keyword.strip()

        if keyword.lower() not in email["subject"].lower():
            keyword_matches = False

    # Lo demás
    if email["starred"] == True:
        return False
    
    elif email["category"] == "promotions" and email["date"] <= limit_date and keyword_matches:
        return True
    
    else:
        return False

def filter_emails(emails, limit_date, keyword=None):
    results = []

    for email in emails:
        if should_delete(email, limit_date, keyword):
            results.append(email)

    return results


