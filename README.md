# Запрос для получения списка отелей с несметченными комнатами
```sql
SELECT DISTINCT hr.hotel_id
FROM hotel_rooms hr
JOIN room_types rt ON hr.room_type_id = rt.id
LEFT JOIN matchings m ON m.right_id = hr.room_type_id 
                      AND m.ext_id = hr.hotel_id 
                      AND m.collection = 'rt_matchings'
WHERE m.id IS NULL
LIMIT 100;
```
---

# Список сметченных комнат от ТО на наши (room_types.json)
```commandline
https://level.travel/admin/hotel_editor/{HOTEL_ID}/room_types.json
```
---

# Список всех типов комнат от ТО (unmatched.json)
```commandline
https://level.travel/admin/hotel_editor/{HOTEL_ID}/room_types/unmatched.json
```

# Работа программы
- Скопировать данные из ссылок выше в соответствующие файлы
- Запустить
- Ввести id отеля, для которого собирается список
- Данные записываются в файл result.txt, старые данные сохраняются, новые дописываются в конец