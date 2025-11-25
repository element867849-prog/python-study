#  #day4 conditional Logic(条件逻辑)
# japanese_leve="N2"
# gpa_score=2.0
# min_gpa_required=3.0

# #The IF structure(If结构)
# if japanese_leve=="N1":
#     print("Status:Top Candidate(N1).")

# #2 The ELIF(Else If)structure(Elif结构)
# #如果if条件不满足，检查下一个条件
# elif gpa_score>=min_gpa_required:
#     print("Status:Good Candidate,Meets GPA requirement.")

# #3 The ELSE structure(Else结构)
# #如果以上条件都不满足，则执行else
# else:
#     print("Status:Review Required.")#进一步审查




# #Logical Operators(逻辑运算符)
# has_python_skill=True
# has_sql_skill=False
# has_internet_eli=True

# #AND 两边都为True，结果才为True
# if has_python_skill and has_sql_skill:
#     print("Skill:Ready for Data Engineer role.")

# else:
#     print("Skill Stuatus:Needs SQL training.")

# #2 OR 只要有一边为True，结果就为True
# if has_python_skill or has_internet_eli:
#     print("Entry Status:Eligible for interview.")
# #NOT 取反
# if not has_python_skill:
#     print("Skill tatus:Needs Python study.")

coding_score=99
japanese_level="N1"
has_data_exp=False

if coding_score>=90:
    print("Result:Immediate Senior Interview.")
elif coding_score>=75 and japanese_level=="N2":
    print("Result:Immediate Senior Interview.")
else:
    if has_data_exp:
        print("Result:Internship or Junior Role Considered.")
    else:
        print("Result:Skillsset Insufficient for Entry level.")