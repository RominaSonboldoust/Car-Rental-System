-- ─────────────────────────────────────────────
--  CAR RENTAL MANAGEMENT SYSTEM
--  Tables' Creation (PostgreSQL / Supabase)
-- ─────────────────────────────────────────────

CREATE TABLE UserGroups (
    group_id   SERIAL PRIMARY KEY,
    group_name VARCHAR(50) UNIQUE NOT NULL
);

CREATE TABLE Users (
    user_id  SERIAL PRIMARY KEY,
    username VARCHAR(50)  UNIQUE NOT NULL,
    password VARCHAR(100) NOT NULL,
    group_id INT          NOT NULL,
    FOREIGN KEY (group_id) REFERENCES UserGroups(group_id)
);

CREATE TABLE Customer (
    customer_id SERIAL PRIMARY KEY,
    user_id     INT REFERENCES Users(user_id),
    first_name  VARCHAR(50)  NOT NULL,
    last_name   VARCHAR(50)  NOT NULL,
    email       VARCHAR(100) UNIQUE NOT NULL,
    phone       VARCHAR(15)  NOT NULL
);

CREATE TABLE Staff (
    staff_id   SERIAL PRIMARY KEY,
    user_id    INT REFERENCES Users(user_id),
    first_name VARCHAR(20) NOT NULL,
    last_name  VARCHAR(20) NOT NULL,
    email      VARCHAR(50) UNIQUE NOT NULL
);

CREATE TABLE Car (
    car_id    SERIAL PRIMARY KEY,
    model     VARCHAR(100) NOT NULL,
    make_year SMALLINT     NOT NULL,
    status    VARCHAR(30)  DEFAULT 'Available',
    mileage   INT,
    CHECK (status IN ('Available', 'Rented', 'Maintenance'))
);

CREATE TABLE Insurance (
    insurance_id  SERIAL PRIMARY KEY,
    provider_name VARCHAR(50) NOT NULL,
    coverage_type VARCHAR(20) NOT NULL,
    expiry_date   DATE        NOT NULL
);

CREATE TABLE Booking (
    booking_id   SERIAL PRIMARY KEY,
    customer_id  INT  NOT NULL,
    car_id       INT  NOT NULL,
    staff_id     INT,
    start_date   DATE NOT NULL,
    end_date     DATE NOT NULL,
    total_amount INT  NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES Customer(customer_id),
    FOREIGN KEY (car_id)      REFERENCES Car(car_id),
    FOREIGN KEY (staff_id)    REFERENCES Staff(staff_id)
);

CREATE TABLE Payment (
    payment_id     SERIAL PRIMARY KEY,
    booking_id     INT              NOT NULL,
    status         VARCHAR(20)      NOT NULL DEFAULT 'Pending',
    payment_method VARCHAR(20)      NOT NULL,
    amount         DOUBLE PRECISION NOT NULL,
    FOREIGN KEY (booking_id) REFERENCES Booking(booking_id),
    CHECK (status         IN ('Pending', 'Completed', 'Failed')),
    CHECK (payment_method IN ('Cash', 'Credit Card', 'Online'))
);
