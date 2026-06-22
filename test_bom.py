import pandas as pd
import random
import time

print("="*50)
print("😈 CÔNG CỤ RED TEAM V2.0 - KHO VŨ KHÍ ĐA DẠNG 😈")
print("="*50)

print("[*] Đang kết nối vào kho dữ liệu (dataset_ddos.csv)...")
df = pd.read_csv('ai_model/dataset_ddos.csv')

# Lọc bỏ các dòng mạng bình thường (Normal/BENIGN)
attack_df = df[(df.iloc[:, -1] != 'BENIGN') & (df.iloc[:, -1] != 'normal')]

# BỐC THĂM NGẪU NHIÊN 1 dòng mã độc (Code chống trùng lặp)
random_attack = attack_df.sample(n=1)

# Trích xuất 78 cột số (để ném) và Cột tên nhãn (để in ra màn hình)
features_only = random_attack.iloc[:, :-1].values[0]
true_label = random_attack.iloc[:, -1].values[0] 

payload = ','.join(map(str, features_only)) + '\n'

print(f"\n[!] Đã chọn ngẫu nhiên vũ khí: {str(true_label).upper()} (Tấn công từ chối dịch vụ / Ping Flood v.v...)")
print("[*] 3... 2... 1...")
time.sleep(1)

with open('live_traffic.csv', 'a') as f:
    f.write(payload)
    
print("[+] BÙM! Bom đã nổ. Hãy kiểm tra màn hình Watchdog và Telegram!")