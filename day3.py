#day3 mathematical operations
total_seconds=86400
seconds_per_minute=60

#1 Standard Division(/):普通除法（结果为float）
average_per_day=100/3
print(f"Avergae result:{average_per_day:.2f}")

#2 Floor Division(//):取整除法（结果为整数，去掉小数部分）
#计算26400秒有多少个完整的分钟
full_minutes=total_seconds//seconds_per_minute
print(f"Full minutes:{full_minutes} minutes ({type(full_minutes).__name__})")

#3 Modulus(%):取模运算（结果为余数）
#计算345s 还剩下多少秒
time_sec=345
remaining_sec=time_sec%seconds_per_minute
print(f"Remaining seconds:{remaining_sec} seconds")

#4 Exponentiation(**):幂运算（结果为乘方）
#计算1.15的三次方
growth_rate=1.15**3
print(f"Growth rate :{growth_rate:.4f} ({type(growth_rate).__name__})")




#day3: String Operations(字符串操作)
first_name="Mike"
last_name="Yamada"
base_salary=350.0

#1.string concatenation(字符串连接)
full_name=first_name+" "+last_name
print(f"Full name:{full_name}({type(full_name).__name__})")

#2.F_string Formation(常用字符格式化)
#用f_string,在大括号{}内直接应用变量
message=f"Candidate{full_name}'s expected salary is {base_salary:.1f}million JPY."
print(f"F_string message:{message}({type(message).__name__})")

#3.Common String Methods(常用字符串方法)
project_title="Python for IT career in Japan"

#len()function:计算字符串长度(字符数)
print(f"Project title length:{len(project_title)} {(type(len(project_title)).__name__)}")

#upper()method:转换为大写
print(f"Project title upter:{project_title.upper()}")

#lower()method:转换为小写
print(f"Project title lower:{project_title.lower()}")

#replace()method:替换字符串内容
modified_title=project_title.replace("Python","pandas")
print(f"Modfied title:{modified_title}")



#pratice exercise

#1.Define variables
total_users=8674
page_size=50
api_key="ABCD-1234-EFGH-5678"

#2.Perform calculations
total_page=total_users//page_size
remaining_users=total_users%page_size

#3.String Operationgs
report_message=f"Remaining_users:xx,Total_page:yy"
# updated_massage=report_message.replace("xx",str(remaining_users).replace("yy",str(total_page)))
updated_massage=f"Remaining_users:{remaining_users},Total_page:{total_page}"
print(f"Report massgae:{updated_massage}")
print(f"API Key length:{len(api_key)}")
print (f"API Key:{api_key.replace('E','X')}")
