import json
import os


def get_pure_unmatched(rt_path, un_path):
    if not os.path.exists(rt_path) or not os.path.exists(un_path):
        print(f"Ошибка: Файлы {rt_path} или {un_path} не найдены.")
        return []

    with open(rt_path, 'r', encoding='utf-8') as f:
        room_types_data = json.load(f)

    with open(un_path, 'r', encoding='utf-8') as f:
        redis_data = json.load(f)

    already_matched_names = set()
    for room in room_types_data:
        for matching in room.get('matchings', []):
            supplier_name = str(matching[0]).strip().lower()
            already_matched_names.add(supplier_name)

    results = []

    for item in redis_data:
        first_comma = item.find(',')
        last_comma = item.rfind(',')

        if first_comma == -1:
            continue

        op_id = item[:first_comma]

        if first_comma == last_comma:
            room_name_raw = item[first_comma + 1:]
        else:
            room_name_raw = item[first_comma + 1: last_comma]

        room_name_clean = room_name_raw.strip().lower()

        if room_name_clean not in already_matched_names:
            results.append(f"{op_id},{room_name_raw}")

    return results


def write_to_file(hotel_id, final_list, output_file='results.txt'):
    with open(output_file, 'a', encoding='utf-8') as f:
        f.write(f"{hotel_id}:\n")
        for line in final_list:
            f.write(f"    {line}\n")
        f.write("\n")


if __name__ == "__main__":
    FILE_ROOM_TYPES = 'room_types.json'
    FILE_UNMATCHED = 'unmatched.json'

    target_hotel_id = input("Введите ID отеля: ").strip()

    if target_hotel_id:
        final_list = get_pure_unmatched(FILE_ROOM_TYPES, FILE_UNMATCHED)

        if final_list:
            write_to_file(target_hotel_id, final_list)

            for line in final_list:
                print(line)
            print(f"\nДанные успешно добавлены в файл для отеля {target_hotel_id}")
        else:
            print("Список несметченных номеров пуст.")
    else:
        print("Ошибка: ID отеля не введен.")