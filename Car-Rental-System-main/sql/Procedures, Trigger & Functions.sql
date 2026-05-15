-- ─────────────────────────────────────────────
--  CAR RENTAL MANAGEMENT SYSTEM
--  Procedures, Trigger & Functions (PostgreSQL / Supabase)
-- ─────────────────────────────────────────────


-- ─────────────────────────────────────────────
--  FUNCTIONS
-- ─────────────────────────────────────────────

-- 1) Calculate Rental Days between two dates
CREATE OR REPLACE FUNCTION CalculateRentalDays(start_date DATE, end_date DATE)
RETURNS INT
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN (end_date - start_date);
END;
$$;

-- Call:
-- SELECT CalculateRentalDays('2025-05-05', '2025-05-10') AS total_days;
-- Result: 5


-- ─────────────────────────────────────────────

-- 2) Get Customer Full Name by ID
CREATE OR REPLACE FUNCTION GetCustomerFullName(p_customer_id INT)
RETURNS VARCHAR(150)
LANGUAGE plpgsql
AS $$
DECLARE
    full_name VARCHAR(150);
BEGIN
    SELECT CONCAT(first_name, ' ', last_name) INTO full_name
    FROM Customer
    WHERE customer_id = p_customer_id;
    RETURN full_name;
END;
$$;

-- Call:
-- SELECT GetCustomerFullName(7542) AS full_name;
-- Result: Robert Johnson


-- ─────────────────────────────────────────────
--  PROCEDURES (written as functions in PostgreSQL)
-- ─────────────────────────────────────────────

-- 1) Update Car Status
CREATE OR REPLACE FUNCTION UpdateCarStatus(p_car_id INT, p_status VARCHAR(30))
RETURNS VOID
LANGUAGE plpgsql
AS $$
BEGIN
    UPDATE Car
    SET status = p_status
    WHERE car_id = p_car_id;
END;
$$;

-- Call:
-- SELECT UpdateCarStatus(3921, 'Maintenance');


-- ─────────────────────────────────────────────

-- 2) Create Booking Fast
CREATE OR REPLACE FUNCTION CreateBookingFast(
    p_customer_id  INT,
    p_car_id       INT,
    p_staff_id     INT,
    p_start_date   DATE,
    p_end_date     DATE,
    p_total_amount INT
)
RETURNS VOID
LANGUAGE plpgsql
AS $$
BEGIN
    INSERT INTO Booking (customer_id, car_id, staff_id, start_date, end_date, total_amount)
    VALUES (p_customer_id, p_car_id, p_staff_id, p_start_date, p_end_date, p_total_amount);
END;
$$;

-- Call:
-- SELECT CreateBookingFast(1, 5, 2, '2025-05-05', '2025-05-10', 800);


-- ─────────────────────────────────────────────
--  TRIGGER
-- ─────────────────────────────────────────────

-- Step 1: Create the trigger function
CREATE OR REPLACE FUNCTION trigger_set_car_rented()
RETURNS TRIGGER
LANGUAGE plpgsql
AS $$
BEGIN
    UPDATE Car
    SET status = 'Rented'
    WHERE car_id = NEW.car_id;
    RETURN NEW;
END;
$$;

-- Step 2: Attach the trigger to the Booking table
CREATE TRIGGER after_booking_insert
AFTER INSERT ON Booking
FOR EACH ROW
EXECUTE FUNCTION trigger_set_car_rented();
