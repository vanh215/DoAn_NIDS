import pandas as pd
import numpy as np
import time
import os
import joblib
import requests
import warnings

# Tắt cảnh báo
warnings.filterwarnings("ignore", category=UserWarning)

print("="*60)
print("🛡️ NIDS WATCHDOG V2 - READY & STABLE 🛡️")
print("="*60)

# 1. TẢI TOÀN BỘ KIẾN TRÚC STACKING
weights_dir = '../ai_model/stacking_weights/'
scaler = joblib.load(weights_dir + 'scaler.pkl')
le = joblib.load(weights_dir + 'label_encoder.pkl')

base_models = []
for i in range(1, 6):
    base_models.append(joblib.load(weights_dir + f'base_model_{i}.pkl'))
meta_model = joblib.load(weights_dir + 'meta_model.pkl')

print("[+] Đã nạp thành công bộ não AI.")

# 2. CẤU HÌNH TELEGRAM CẢI TIẾN
TELEGRAM_TOKEN = "8603900899:AAG9wNhyC7vDPwbaTAEH6Z_O1LtfNruxSOU" 
CHAT_ID = "8667056054"

def send_telegram_alert(malware_type):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    msg = f"🚨 CẢNH BÁO NIDS (STACKING V2) 🚨\nPhát hiện: {malware_type}\nTrạng thái: Đang chặn!"
    try:
        response = requests.post(url, data={'chat_id': CHAT_ID, 'text': msg}, timeout=5)
        if response.status_code == 200:
            print(f"[+] Telegram đã nhận cảnh báo: {malware_type}")
        else:
            print(f"[-] Telegram từ chối (Code {response.status_code}): {response.text}")
    except Exception as e:
        print(f"[-] Lỗi gửi Telegram: {e}")

# 3. GIÁM SÁT
log_file = 'live_traffic.csv'
if os.path.exists(log_file):
    os.remove(log_file) # Xóa log cũ để sạch dữ liệu
open(log_file, 'w').close()

print(f"[+] Đang túc trực tại: {log_file}")
last_size = 0

try:
    while True:
        if os.path.getsize(log_file) > last_size:
            with open(log_file, 'r') as f:
                lines = f.readlines()
                new_line = lines[-1].strip()
            
            last_size = os.path.getsize(log_file)
            
            if new_line:
                # Xử lý dữ liệu
                raw_features = np.array(new_line.split(','), dtype=float).reshape(1, -1)
                scaled_features = scaler.transform(raw_features)
                
                meta_features = np.zeros((1, 5))
                for i, model in enumerate(base_models):
                    meta_features[0, i] = model.predict(scaled_features)[0]
                
                final_pred = meta_model.predict(meta_features)
                final_label = le.inverse_transform([final_pred[0]])[0]
                
                if final_label.lower() not in ['benign', 'normal']:
                    print(f" 🚨 [BÁO ĐỘNG] Phát hiện: {final_label.upper()}!")
                    send_telegram_alert(final_label.upper())
                else:
                    print(" [✓] Gói tin an toàn.")
        
        time.sleep(1)
except KeyboardInterrupt:
    print("\n[!] Hệ thống đã dừng.")