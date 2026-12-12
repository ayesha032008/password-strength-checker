class Pasword_checker:
    def __init__(self,password:str):
        self.password=password
    
    def check_strenght(self) -> dict:
        score = 0
        missing = []


        if len(self.password) >= 8:
            score += 1
        else:
            missing.append("at least 8 charcter")

        if any(ch.isupper() for ch in self.password):
            score +=1
        else:
            missing.append("an uppercase letter")

        if any(ch.islower() for ch in self.password):
            score += 1
        else:
            missing.append("a lowercase letter")

        if any(ch.isdigit() for ch in self.password):
            score += 1
        else:
            missing.append("a number")

        if any(not ch.isalnum() for ch in self.password):
            score +=1
        else:
            missing.append("a special character")


        if score <=2:
            strenght = "weak"
        elif score <=4:
            strenght = "Medium"
        else:
            strenght = "strong"

        return {
            "score" : f"{score}/5",
            "strenght" : strenght,
            "missing" : missing
            }
if __name__ == "__main__":
    user_pwd=input("Enter a test password")
    checker= Pasword_checker(user_pwd)
    result=checker.check_strenght()

    print("Strenght", result["strenght"],f"({result['score']})")
    if result["missing"]:
        print("Add",",".join(result["missing"]))

