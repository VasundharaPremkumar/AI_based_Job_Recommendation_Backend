def heuristic_score(job, user):
    score = 0

    job_skills = set(job['skills'].lower().split(','))
    user_skills = set(user['skills'])

    # Skills weight = 4
    score += 4 * len(job_skills & user_skills)

    # Experience weight = 3
    if user['experience'] >= job['experience']:
        score += 3

    # Location weight = 2
    if user['location'].lower() == job['location'].lower():
        score += 2

    # Salary weight = 1
    if job['salary'] >= user['expected_salary']:
        score += 1

    return score
