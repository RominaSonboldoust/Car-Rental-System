-- ─────────────────────────────────────────────
--  CAR RENTAL MANAGEMENT SYSTEM
--  DML - Insert Data (PostgreSQL / Supabase)
-- ─────────────────────────────────────────────

-- UserGroups
INSERT INTO UserGroups (group_id, group_name) VALUES
(1, 'Administrator'),
(2, 'Employee'),
(3, 'Customer'),
(4, 'Technical Staff');


-- Users
INSERT INTO Users (user_id, username, password, group_id) VALUES
(1,  'admin',            'admin@123',     1),
(2,  'alice.miller',     'amiller123',    2),
(3,  'bob.garcia',       'bgarcia123',    2),
(4,  'charlie.martinez', 'cmartinez123',  2),
(5,  'john.doe',         'johnd123',      3),
(6,  'jane.smith',       'janes123',      3),
(7,  'robert.johnson',   'robertj123',    3),
(8,  'emily.davis',      'emilyd123',     3),
(9,  'michael.brown',    'michaelb123',   3),
(10, 'sarah.williams',   'sarahw123',     3),
(11, 'tech_staff',       'techstaff@123', 4);


-- Customer
INSERT INTO Customer (customer_id, user_id, first_name, last_name, email, phone) VALUES
(1201, 5,  'John',    'Doe',      'john.doe@gmail.com',         '202-555-0101'),
(4389, 6,  'Jane',    'Smith',    'jane.smith@yahoo.com',       '305-555-0264'),
(7542, 7,  'Robert',  'Johnson',  'robert.johnson@hotmail.com', '415-555-0421'),
(8673, 8,  'Emily',   'Davis',    'emily.davis@outlook.com',    '646-555-0533'),
(9451, 9,  'Michael', 'Brown',    'michael.brown@aol.com',      '818-555-0678'),
(1110, 10, 'Sarah',   'Williams', 'sarah.williams@icloud.com',  '212-555-0789');


-- Staff
INSERT INTO Staff (staff_id, user_id, first_name, last_name, email) VALUES
(5123, 2, 'Alice',   'Miller',   'alice.miller@carrentals.com'),
(6578, 3, 'Bob',     'Garcia',   'bob.garcia@carrentals.com'),
(7290, 4, 'Charlie', 'Martinez', 'charlie.martinez@carrentals.com');


-- Car
INSERT INTO Car (car_id, model, make_year, status, mileage) VALUES
(2053, 'Toyota Camry',     2020, 'Available',   15000),
(3921, 'Honda Accord',     2019, 'Rented',       12000),
(6148, 'Ford Mustang',     2021, 'Available',    8000),
(7430, 'Chevrolet Malibu', 2020, 'Maintenance',  18000),
(8563, 'BMW 3 Series',     2022, 'Available',    5000),
(9524, 'Audi A4',          2021, 'Rented',       4000);


-- Insurance
INSERT INTO Insurance (insurance_id, provider_name, coverage_type, expiry_date) VALUES
(5921, 'AllState Insurance',    'Comprehensive', '2025-12-31'),
(7304, 'Progressive Insurance', 'Collision',     '2025-06-30'),
(8109, 'Geico Insurance',       'Liability',     '2025-09-15'),
(9073, 'State Farm',            'Comprehensive', '2026-01-20'),
(1024, 'AAA Insurance',         'Collision',     '2025-11-25'),
(2067, 'Farmers Insurance',     'Liability',     '2025-07-10');


-- Booking
INSERT INTO Booking (booking_id, customer_id, car_id, staff_id, start_date, end_date, total_amount) VALUES
(3307, 1201, 3921, 5123, '2024-12-01', '2024-12-07', 350),
(4135, 4389, 6148, 6578, '2024-12-05', '2024-12-12', 420),
(5083, 7542, 7430, 6578, '2024-12-03', '2024-12-10', 500),
(6192, 8673, 8563, 6578, '2024-12-07', '2024-12-14', 600),
(7341, 9451, 9524, 7290, '2024-12-10', '2024-12-17', 650),
(8629, 1110, 2053, 7290, '2024-12-15', '2024-12-22', 700);


-- Payment
INSERT INTO Payment (payment_id, booking_id, status, payment_method, amount) VALUES
(6312, 3307, 'Completed', 'Credit Card', 350.00),
(7415, 4135, 'Pending',   'Online',      420.50),
(8503, 5083, 'Completed', 'Cash',        500.00),
(9237, 6192, 'Completed', 'Online',      600.75),
(1154, 7341, 'Failed',    'Credit Card', 650.99),
(2103, 8629, 'Completed', 'Credit Card', 700.00);
