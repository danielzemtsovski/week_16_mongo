from connection import Collection


def get_engineering_high_salary_employees():
    Query = list(Collection.find(
        {"job_role.department": "Engineering","salary": {"$gt": 60000}},
        {"_id": 0,"employee_id": 1,"name": 1,"salary": 1}))
    return Query

def get_employees_by_age_and_role():
    Query = list(Collection.find(
        {"age": {"$gte": 30, "$lte": 45}, 
        "job_role.title": {"$in": ["Engineer", "Specialist"]}},
        {"_id": 0,"employee_id": 1,"name": 1,"age": 1,"years_at_company": 1,"salary": 1,"job_role": 1}))
    return Query


def get_top_seniority_employees_excluding_hr():
    Query = list(Collection.find(
        {"job_role.department": {"$ne": "HR"}},
        {"_id": 0,"employee_id": 1,"name": 1,"age": 1,"years_at_company": 1,"salary": 1,"job_role": 1}
             ).sort("years_at_company", -1).limit(7))
    return Query


def get_employees_by_age_or_seniority():
    Query = list(Collection.find(
        {"$or": [{"age": {"$gt": 50}},{"years_at_company": {"$lt": 3}}]},
        {"_id": 0, "employee_id": 1, "name": 1, "age": 1, "years_at_company": 1}))
    return Query


def get_managers_excluding_departments():
    Query = list(Collection.find(
        {"job_role.title": "Manager","job_role.department": {"$nin": ["Sales", "Marketing"]}},
        {"_id": 0,"employee_id": 1,"name": 1,"age": 1,"years_at_company": 1,"salary": 1,"job_role": 1}))
    return Query

def get_employees_by_lastname_and_age():
    Query = list(Collection.find(
        {"$and": [{"name": {"$regex": "(Nelson|Wright)$"}},{"age": {"$lt": 30}}]},
        {"_id": 0,"name": 1,"age": 1,"salary": 1,"job_role.department": 1}))
    return Query




