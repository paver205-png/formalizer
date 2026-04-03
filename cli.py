import os
import json
import argparse
import csv
from tqdm import tqdm
from formalizer_v11 import run_formalizer

def process_batch(input_dir, output_dir):
    # Создаем папку для результатов, если её нет
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Список всех текстовых файлов
    files = [f for f in os.listdir(input_dir) if f.endswith('.txt')]
    if not files:
        print(f"⚠️ В папке {input_dir} нет .txt файлов!")
        return

    report_data = []

    print(f"🚀 Запуск INTEGRITY EDITION (v12.1): Обработка {len(files)} файлов.")
    
    # Основной цикл обработки с прогресс-баром
    for filename in tqdm(files, desc="Анализ текстов", unit="file"):
        input_path = os.path.join(input_dir, filename)
        
        try:
            with open(input_path, 'r', encoding='utf-8') as f:
                text = f.read()

            # Запуск ядра
            result = run_formalizer(text)
            
            # Извлечение метрик из результата
            total_ev = result["stats"]["events"]
            total_sent = result["stats"]["sentences"]
            unk = sum(1 for e in result["events"] if e["agent"] == "unknown")
            ratio = round(unk / total_ev, 3) if total_ev > 0 else 0
            dtype = result["type"]
            
            # Сохранение индивидуального JSON
            output_filename = filename.replace('.txt', '.json')
            output_path = os.path.join(output_dir, output_filename)
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(result, f, ensure_ascii=False, indent=2)
                
            # Сбор данных для итогового отчета
            report_data.append([output_filename, total_ev, unk, ratio, dtype])
            
        except Exception as e:
            print(f"❌ Ошибка в файле {filename}: {e}")

    # Генерируем сводный CSV-отчет
    report_path = os.path.join(output_dir, "report_summary.csv")
    with open(report_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(["FILE", "EVENTS", "UNK", "RATIO", "TYPE"])
        writer.writerows(report_data)

    # Вывод красивой финальной таблицы в консоль
    print("\n" + "="*80)
    print(f"{'ФАЙЛ (JSON)':<25} | {'EV':<4} | {'UNK':<4} | {'RATIO':<6} | {'TYPE'}")
    print("-" * 80)
    for r in report_data:
        # Пометка типа данных для наглядности
        type_label = f"[{r[4].upper()}]"
        print(f"{r[0]:<25} | {r[1]:<4} | {r[2]:<4} | {r[3]:<6} | {type_label}")
    print("="*80)
    print(f"✅ Готово! Сводный отчет обновлен: {report_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Formalizer v12.1 Integrity Edition")
    parser.add_argument("--input", default="input/", help="Папка с текстами")
    parser.add_argument("--output", default="output/", help="Папка для JSON")
    
    args = parser.parse_args()
    process_batch(args.input, args.output)