# -*- coding: utf-8 -*-
import os
import sys
import psycopg2
from psycopg2 import Error

class JDMRepository:
    def __init__(self):
        self.connection = None
        self.cursor = None

    def connect(self):
        try:
            # Конфигурация подключения к PostgreSQL
            self.connection = psycopg2.connect(
                dbname="postgres",      
                user="postgres",        
                password="root",        
                host="localhost",       
                port="5432"             
            )
            self.cursor = self.connection.cursor()
            return True
        except (Exception, Error) as error:
            print(f"\n[ОШИБКА СУБД] Не удалось подключиться к PostgreSQL: {error}")
            return False

    def close(self):
        if self.cursor: self.cursor.close()
        if self.connection: self.connection.close()

    def get_all_cars(self):
        query = """
            SELECT c.car_id, c.brand, c.model, c.chassis_code, c.production_year, c.drive_type, e.engine_name 
            FROM cars c LEFT JOIN engines e ON c.engine_id = e.engine_id ORDER BY c.car_id;
        """
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def get_all_engines(self):
        self.cursor.execute("SELECT engine_id, engine_name, max_power FROM engines;")
        return self.cursor.fetchall()

    def add_car(self, brand, model, chassis, year, drive, engine_id):
        query = """
            INSERT INTO cars (brand, model, chassis_code, production_year, drive_type, engine_id)
            VALUES (%s, %s, %s, %s, %s, %s);
        """
        try:
            self.cursor.execute(query, (brand, model, chassis, year, drive, engine_id if engine_id != 0 else None))
            self.connection.commit()
            print(f"\n[УСПЕХ] Машина {brand} {model} успешно добавлена!")
        except Error as e:
            self.connection.rollback()
            print(f"\n[ОШИБКА] База данных отклонила запись: {e}")

    def delete_car(self, car_id):
        query = "DELETE FROM cars WHERE car_id = %s;"
        try:
            self.cursor.execute(query, (car_id,))
            self.connection.commit()
            print(f"\n[УСПЕХ] Запись с ID {car_id} удалена.")
        except Error as e:
            self.connection.rollback()
            print(f"\n[ОШИБКА] Не удалось удалить: {e}")

def main():
    repo = JDMRepository()
    if not repo.connect():
        sys.exit(1)

    while True:
        print("\n" + "="*50)
        print(" ИС УЧЕТА ЯПОНСКИХ АВТОМОБИЛЕЙ (JDM)")
        print("="*50)
        print("1. Показать список автомобилей")
        print("2. Добавить новый автомобиль")
        print("3. Удалить автомобиль по ID")
        print("4. Показать список двигателей")
        print("5. Выход")
        
        choice = input("Выбери пункт (1-5): ").strip()
        
        if choice == '1':
            cars = repo.get_all_cars()
            print(f"\n{'ID':<4} | {'Марка':<10} | {'Модель':<18} | {'Кузов':<8} | {'Год':<5} | {'Привод':<5} | {'Мотор':<8}")
            print("-" * 75)
            for c in cars:
                eng = c[6] if c[6] else "Нет"
                print(f"{c[0]:<4} | {c[1]:<10} | {c[2]:<18} | {c[3]:<8} | {c[4]:<5} | {c[5]:<5} | {eng:<8}")
        elif choice == '2':
            brand = input("Марка: ")
            model = input("Модель: ")
            chassis = input("Кузов: ")
            year = int(input("Год: "))
            drive = input("Привод (RWD/AWD): ").upper()
            engine_id = int(input("ID мотора (1-3, или 0 если нет): "))
            repo.add_car(brand, model, chassis, year, drive, engine_id)
        elif choice == '3':
            car_id = int(input("Введите ID для удаления: "))
            repo.delete_car(car_id)
        elif choice == '4':
            engines = repo.get_all_engines()
            for e in engines:
                print(f"ID: {e[0]} | Мотор: {e[1]} | Мощность: {e[2]} л.с.")
        elif choice == '5':
            repo.close()
            break

if __name__ == "__main__":
    main()
