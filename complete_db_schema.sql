-- Room Booking System Complete Database Schema

-- Database Creation
CREATE DATABASE IF NOT EXISTS room_booking;
USE room_booking;

-- Users Table (Enhanced version of your existing accounts_user)
CREATE TABLE IF NOT EXISTS accounts_user (
    id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(254) NOT NULL UNIQUE,
    student_id VARCHAR(20) NOT NULL UNIQUE,
    phone_number VARCHAR(15) NOT NULL,
    first_name VARCHAR(150),
    last_name VARCHAR(150),
    password VARCHAR(128) NOT NULL,
    department VARCHAR(100),
    role ENUM('student', 'faculty', 'staff', 'admin') DEFAULT 'student',
    is_staff BOOLEAN NOT NULL DEFAULT FALSE,
    is_superuser BOOLEAN NOT NULL DEFAULT FALSE,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    google_calendar_token TEXT,
    profile_image VARCHAR(255),
    last_login DATETIME,
    date_joined DATETIME NOT NULL,
    created_at DATETIME NOT NULL,
    updated_at DATETIME NOT NULL,
    INDEX idx_user_role (role),
    INDEX idx_user_student_id (student_id)
);

-- Buildings Table
CREATE TABLE IF NOT EXISTS buildings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    code VARCHAR(20) NOT NULL UNIQUE,
    location VARCHAR(255),
    floors INT,
    description TEXT,
    status ENUM('active', 'maintenance', 'closed') DEFAULT 'active',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_building_status (status)
);

-- Rooms Table
CREATE TABLE IF NOT EXISTS rooms (
    id INT AUTO_INCREMENT PRIMARY KEY,
    building_id INT,
    name VARCHAR(100) NOT NULL,
    room_number VARCHAR(20) NOT NULL,
    floor INT,
    room_type ENUM('conference', 'classroom', 'lab', 'auditorium') NOT NULL,
    capacity INT NOT NULL,
    equipment TEXT,
    facilities TEXT,
    description TEXT,
    image_url VARCHAR(255),
    status ENUM('available', 'maintenance', 'booked', 'unavailable') DEFAULT 'available',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (building_id) REFERENCES buildings(id),
    UNIQUE KEY unique_room_number (building_id, room_number),
    INDEX idx_room_status (status),
    INDEX idx_room_type (room_type)
);

-- Room Images Table
CREATE TABLE IF NOT EXISTS room_images (
    id INT AUTO_INCREMENT PRIMARY KEY,
    room_id INT NOT NULL,
    image_url VARCHAR(255) NOT NULL,
    is_primary BOOLEAN DEFAULT FALSE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (room_id) REFERENCES rooms(id) ON DELETE CASCADE,
    INDEX idx_room_images (room_id)
);

-- Bookings Table
CREATE TABLE IF NOT EXISTS bookings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    room_id INT NOT NULL,
    user_id INT NOT NULL,
    start_time DATETIME NOT NULL,
    end_time DATETIME NOT NULL,
    purpose TEXT NOT NULL,
    attendees INT,
    status ENUM('pending', 'approved', 'rejected', 'cancelled') DEFAULT 'pending',
    recurring BOOLEAN DEFAULT FALSE,
    recurring_pattern VARCHAR(50),
    google_calendar_event_id VARCHAR(255),
    approved_by INT,
    approval_time DATETIME,
    notes TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (room_id) REFERENCES rooms(id),
    FOREIGN KEY (user_id) REFERENCES accounts_user(id),
    FOREIGN KEY (approved_by) REFERENCES accounts_user(id),
    INDEX idx_booking_status (status),
    INDEX idx_booking_date (start_time, end_time)
);

-- Announcements Table
CREATE TABLE IF NOT EXISTS announcements (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    content TEXT NOT NULL,
    priority ENUM('low', 'normal', 'high', 'urgent') DEFAULT 'normal',
    announcement_type ENUM('general', 'maintenance', 'emergency', 'event') NOT NULL,
    created_by INT,
    show_until DATETIME,
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (created_by) REFERENCES accounts_user(id),
    INDEX idx_announcement_active (is_active),
    INDEX idx_announcement_priority (priority)
);

-- Room Availability View
CREATE OR REPLACE VIEW room_availability AS
SELECT 
    r.id AS room_id,
    r.name AS room_name,
    r.room_number,
    b.name AS building_name,
    r.capacity,
    r.room_type,
    r.status,
    NOT EXISTS (
        SELECT 1 
        FROM bookings bk 
        WHERE bk.room_id = r.id 
        AND bk.status = 'approved'
        AND CURRENT_TIMESTAMP BETWEEN bk.start_time AND bk.end_time
    ) AS is_currently_available
FROM rooms r
JOIN buildings b ON r.building_id = b.id
WHERE r.status = 'available';

-- Upcoming Bookings View
CREATE OR REPLACE VIEW upcoming_bookings AS
SELECT 
    b.id AS booking_id,
    r.name AS room_name,
    r.room_number,
    bg.name AS building_name,
    CONCAT(u.first_name, ' ', u.last_name) AS booked_by,
    u.student_id,
    b.start_time,
    b.end_time,
    b.status,
    b.purpose
FROM bookings b
JOIN rooms r ON b.room_id = r.id
JOIN buildings bg ON r.building_id = bg.id
JOIN accounts_user u ON b.user_id = u.id
WHERE b.start_time > CURRENT_TIMESTAMP
AND b.status = 'approved'
ORDER BY b.start_time;

-- Trigger to prevent double bookings
DELIMITER //
CREATE TRIGGER prevent_double_booking
BEFORE INSERT ON bookings
FOR EACH ROW
BEGIN
    IF EXISTS (
        SELECT 1 FROM bookings 
        WHERE room_id = NEW.room_id 
        AND status = 'approved'
        AND ((NEW.start_time BETWEEN start_time AND end_time)
        OR (NEW.end_time BETWEEN start_time AND end_time)
        OR (start_time BETWEEN NEW.start_time AND NEW.end_time))
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'This time slot is already booked';
    END IF;
END //
DELIMITER ;

-- Trigger to update room status when booking is approved
DELIMITER //
CREATE TRIGGER update_room_status_on_booking
AFTER UPDATE ON bookings
FOR EACH ROW
BEGIN
    IF NEW.status = 'approved' AND OLD.status != 'approved' THEN
        UPDATE rooms 
        SET status = 'booked'
        WHERE id = NEW.room_id;
    END IF;
END //
DELIMITER ;

-- Insert sample data for testing
INSERT INTO buildings (name, code, location, floors) VALUES
('Main Building', 'MAIN', 'Central Campus', 4),
('Science Building', 'SCI', 'North Campus', 3),
('Engineering Building', 'ENG', 'South Campus', 5);

INSERT INTO rooms (building_id, name, room_number, room_type, capacity, floor, equipment) VALUES
(1, 'Conference Room A', 'CR-101', 'conference', 20, 1, 'Projector, Whiteboard, Video Conference System'),
(1, 'Classroom 102', 'CR-102', 'classroom', 40, 1, 'Projector, Whiteboard'),
(2, 'Laboratory 201', 'LAB-201', 'lab', 30, 2, 'Lab Equipment, Computers'),
(3, 'Auditorium', 'AUD-101', 'auditorium', 200, 1, 'Sound System, Projector, Stage');

-- Create indexes for better performance
CREATE INDEX idx_booking_room_time ON bookings(room_id, start_time, end_time);
CREATE INDEX idx_user_email ON accounts_user(email);
CREATE INDEX idx_room_building ON rooms(building_id);