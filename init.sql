-- 医疗设备管理系统建表脚本 测试版本
CREATE DATABASE IF NOT EXISTS medical_equipment_db DEFAULT CHARACTER SET utf8mb4;
USE medical_equipment_db;

-- 用户表
CREATE TABLE tb_user (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    real_name VARCHAR(100),
    role VARCHAR(20) NOT NULL COMMENT 'admin / operator',
    last_login DATETIME
);

-- 设备信息表
CREATE TABLE tb_device (
    device_no VARCHAR(50) PRIMARY KEY COMMENT '设备编号',
    device_name VARCHAR(100) NOT NULL,
    model VARCHAR(100),
    device_category VARCHAR(50),
    dept_name VARCHAR(50),
    purchase_price DECIMAL(12,2),
    purchase_date DATE,
    maintain_cycle INT COMMENT '维保周期(月)',
    status VARCHAR(20) COMMENT 'using / repairing / scrap',
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- 维保记录表
CREATE TABLE tb_maintenance (
    record_id INT PRIMARY KEY AUTO_INCREMENT,
    device_no VARCHAR(50),
    maintain_type VARCHAR(50),
    maintain_date DATE,
    operator VARCHAR(100),
    content TEXT,
    conclusion VARCHAR(100),
    next_maintain_date DATE,
    FOREIGN KEY (device_no) REFERENCES tb_device(device_no)
);

-- 故障报修记录表
CREATE TABLE tb_fault (
    fault_id INT PRIMARY KEY AUTO_INCREMENT,
    fault_no VARCHAR(30) UNIQUE,
    device_no VARCHAR(50),
    report_dept VARCHAR(50),
    reporter VARCHAR(50),
    fault_desc TEXT,
    report_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(20) COMMENT 'pending / repairing / finished / scrap',
    repair_method TEXT,
    finish_time DATETIME,
    FOREIGN KEY (device_no) REFERENCES tb_device(device_no)
);

-- 测试管理员账号 密码: admin123
INSERT INTO tb_user(username,password_hash,real_name,role)
VALUES('admin','pbkdf2:sha256:260000$xxxx$9c7b4f78ac62ed143xxxx','Admin','admin');
