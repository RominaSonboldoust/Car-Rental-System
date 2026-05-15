-- Fix car_id to auto-increment
CREATE SEQUENCE IF NOT EXISTS car_car_id_seq;
ALTER TABLE car ALTER COLUMN car_id SET DEFAULT nextval('car_car_id_seq');
SELECT setval('car_car_id_seq', (SELECT MAX(car_id) FROM car));

-- booking
CREATE SEQUENCE IF NOT EXISTS booking_booking_id_seq;
ALTER TABLE booking ALTER COLUMN booking_id SET DEFAULT nextval('booking_booking_id_seq');
SELECT setval('booking_booking_id_seq', (SELECT MAX(booking_id) FROM booking));

-- customer
CREATE SEQUENCE IF NOT EXISTS customer_customer_id_seq;
ALTER TABLE customer ALTER COLUMN customer_id SET DEFAULT nextval('customer_customer_id_seq');
SELECT setval('customer_customer_id_seq', (SELECT MAX(customer_id) FROM customer));

-- insurance
CREATE SEQUENCE IF NOT EXISTS insurance_insurance_id_seq;
ALTER TABLE insurance ALTER COLUMN insurance_id SET DEFAULT nextval('insurance_insurance_id_seq');
SELECT setval('insurance_insurance_id_seq', (SELECT MAX(insurance_id) FROM insurance));

-- payment
CREATE SEQUENCE IF NOT EXISTS payment_payment_id_seq;
ALTER TABLE payment ALTER COLUMN payment_id SET DEFAULT nextval('payment_payment_id_seq');
SELECT setval('payment_payment_id_seq', (SELECT MAX(payment_id) FROM payment));

-- staff
CREATE SEQUENCE IF NOT EXISTS staff_staff_id_seq;
ALTER TABLE staff ALTER COLUMN staff_id SET DEFAULT nextval('staff_staff_id_seq');
SELECT setval('staff_staff_id_seq', (SELECT MAX(staff_id) FROM staff));

-- usergroups
CREATE SEQUENCE IF NOT EXISTS usergroups_group_id_seq;
ALTER TABLE usergroups ALTER COLUMN group_id SET DEFAULT nextval('usergroups_group_id_seq');
SELECT setval('usergroups_group_id_seq', (SELECT MAX(group_id) FROM usergroups));

-- users
CREATE SEQUENCE IF NOT EXISTS users_user_id_seq;
ALTER TABLE users ALTER COLUMN user_id SET DEFAULT nextval('users_user_id_seq');
SELECT setval('users_user_id_seq', (SELECT MAX(user_id) FROM users));