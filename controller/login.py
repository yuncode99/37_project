def login(id, pw):
    if id == "admin" and pw == "1234":
        return "로그인 성공"
    return "로그인 실패"