import re
from datetime import datetime

# Regex desenleri
entry_pattern = re.compile(r"GİRİŞ TARİHİ : (\d{2}/\d{2}/\d{4} \d{2}.\d{2})")
close_pattern_tp = re.compile(r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) UTC tarihinde TP tetiklendi")
close_pattern_sl = re.compile(r"(\d{2}/\d{2}/\d{4} \d{2}.\d{2}) tarihinde SL tetiklendi")

# İşlem detaylarını bir listeye kaydet
trades = []

# input.txt dosyasını oku
with open('input.txt', 'r', encoding='utf-8') as file:
    input_text = file.read()
    for line in input_text.strip().split('\n'):
        entry_date_match = entry_pattern.search(line)
        close_date_tp_match = close_pattern_tp.search(line)
        close_date_sl_match = close_pattern_sl.search(line)
        
        if entry_date_match:
            entry_date = datetime.strptime(entry_date_match.group(1), '%d/%m/%Y %H.%M')
            if close_date_tp_match:
                close_date = datetime.strptime(close_date_tp_match.group(1), '%Y-%m-%d %H:%M:%S')
            elif close_date_sl_match:
                close_date = datetime.strptime(close_date_sl_match.group(1), '%d/%m/%Y %H.%M')
            else:
                close_date = None
            
            trades.append({
                'line': line,
                'entry_date': entry_date,
                'close_date': close_date,
                'status': 'pending'  # Başlangıç durumu
            })

# İşlem sayısını kontrol etmek ve durumu güncellemek için bir liste tut
open_trades = []
completed_trades = []

for trade in trades:
    entry_date = trade['entry_date']
    
    # Kapanan işlemleri kontrol et ve listeden çıkar
    open_trades = [t for t in open_trades if t['close_date'] is None or t['close_date'] > entry_date]
    
    # Eğer açık işlem sayısı 10 veya daha az ise bu işlemi aç
    if len(open_trades) < 10:
        trade['status'] = 'GİRİLDİ'
        open_trades.append(trade)
    else:
        trade['status'] = 'GİRİLMEDİ'
    
    completed_trades.append(trade)

# Sonuçları output.txt dosyasına yaz
with open('output.txt', 'w', encoding='utf-8') as file:
    for trade in completed_trades:
        line = trade['line']
        status = trade['status']
        file.write(f"{line} | {status}\n")

print("Sonuçlar output.txt dosyasına yazıldı.")
