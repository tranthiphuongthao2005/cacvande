# ERD nguồn đầy đủ

Mermaid source liệt kê 33 entity vật lý từ 31 CREATE TABLE declaration, trong đó records được dùng ở ba PostgreSQL database. Các cạnh chỉ là REFERENCES có trong SQL; trường tham chiếu logic không tự chuyển thành FK.

Khóa composite/UNIQUE/CHECK và view/trigger được giữ đầy đủ trong evidence/schema_complete.sql và T14. Không thực thi file SQL này vì chứa schema của database riêng và placeholder trigger. Diagram D13 là overview; D30–D33 là các panel đọc trên A4. database_schema_complete.mmd là nguồn chỉnh sửa phụ trợ, chưa render PNG/PDF vì toàn schema trên một trang A4 sẽ không đọc được.
