-- ─────────────────────────────────────────────
--  CAR RENTAL MANAGEMENT SYSTEM
--  Roles and Permissions (PostgreSQL / Supabase)
-- ─────────────────────────────────────────────

-- Roles Creation
CREATE ROLE customer;
CREATE ROLE employee;
CREATE ROLE administrator;
CREATE ROLE technical_staff;


-- ─────────────────────────────────────────────
--  ADMIN (full access)
-- ─────────────────────────────────────────────

GRANT SELECT, INSERT, UPDATE, DELETE ON Car        TO administrator;
GRANT SELECT, INSERT, UPDATE, DELETE ON Customer   TO administrator;
GRANT SELECT, INSERT, UPDATE, DELETE ON Booking    TO administrator;
GRANT SELECT, INSERT, UPDATE, DELETE ON Payment    TO administrator;
GRANT SELECT, INSERT, UPDATE, DELETE ON Staff      TO administrator;
GRANT SELECT, INSERT, UPDATE, DELETE ON Insurance  TO administrator;
GRANT SELECT, INSERT, UPDATE, DELETE ON Users      TO administrator;
GRANT SELECT, INSERT, UPDATE, DELETE ON UserGroups TO administrator;


-- ─────────────────────────────────────────────
--  EMPLOYEE (staff users)
-- ─────────────────────────────────────────────

GRANT SELECT, INSERT, UPDATE ON Car      TO employee;
GRANT SELECT, INSERT, UPDATE ON Booking  TO employee;
GRANT SELECT                 ON Customer TO employee;


-- ─────────────────────────────────────────────
--  CUSTOMER
-- ─────────────────────────────────────────────

GRANT SELECT ON Car     TO customer;
GRANT SELECT ON Booking TO customer;
GRANT SELECT ON Payment TO customer;


-- ─────────────────────────────────────────────
--  TECHNICAL STAFF
-- ─────────────────────────────────────────────

GRANT SELECT, UPDATE ON Car TO technical_staff;
