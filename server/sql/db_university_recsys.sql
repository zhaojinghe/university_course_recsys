-- Database: db_university_recsys (MySQL 8)
-- Password for test users/admin: 123456 -> MD5: e10adc3949ba59abbe56e057f20f883e

CREATE DATABASE IF NOT EXISTS db_university_recsys DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE db_university_recsys;

-- 1. 普通用户表 (用户端登录)
CREATE TABLE db_user (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(64) NOT NULL UNIQUE,
    password VARCHAR(32) NOT NULL COMMENT 'MD5',
    real_name VARCHAR(64) DEFAULT NULL,
    major VARCHAR(128) DEFAULT NULL COMMENT '专业',
    avatar VARCHAR(256) DEFAULT NULL,
    email VARCHAR(128) DEFAULT NULL,
    phone VARCHAR(32) DEFAULT NULL,
    create_time DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    update_time DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
    INDEX idx_username (username),
    INDEX idx_major (major)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO db_user (username, password, real_name, major, email, phone) VALUES
('student1', 'e10adc3949ba59abbe56e057f20f883e', '张三', '计算机科学与技术', 'zhangsan@test.com', '13800001001'),
('student2', 'e10adc3949ba59abbe56e057f20f883e', '李四', '软件工程', 'lisi@test.com', '13800001002'),
('student3', 'e10adc3949ba59abbe56e057f20f883e', '王五', '数据科学', 'wangwu@test.com', '13800001003'),
('student4', 'e10adc3949ba59abbe56e057f20f883e', '赵六', '计算机科学与技术', 'zhaoliu@test.com', '13800001004'),
('student5', 'e10adc3949ba59abbe56e057f20f883e', '钱七', '人工智能', 'qianqi@test.com', '13800001005'),
('student6', 'e10adc3949ba59abbe56e057f20f883e', '孙八', '软件工程', 'sunba@test.com', '13800001006'),
('student7', 'e10adc3949ba59abbe56e057f20f883e', '周九', '网络工程', 'zhoujiu@test.com', '13800001007'),
('student8', 'e10adc3949ba59abbe56e057f20f883e', '吴十', '数据科学', 'wushi@test.com', '13800001008'),
('student9', 'e10adc3949ba59abbe56e057f20f883e', '郑十一', '计算机科学与技术', 'zheng11@test.com', '13800001009'),
('student10', 'e10adc3949ba59abbe56e057f20f883e', '王十二', '人工智能', 'wang12@test.com', '13800001010');

-- 2. 课程类型
CREATE TABLE db_course_type (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(64) NOT NULL,
    sort_order INT NOT NULL DEFAULT 0,
    create_time DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    update_time DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
    INDEX idx_sort (sort_order)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO db_course_type (name, sort_order) VALUES
('程序设计', 1), ('数据结构', 2), ('算法', 3), ('数据库', 4), ('操作系统', 5),
('计算机网络', 6), ('机器学习', 7), ('Web开发', 8), ('移动开发', 9), ('软件工程', 10);

-- 3. 课程
CREATE TABLE db_course (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    type_id BIGINT NOT NULL,
    name VARCHAR(128) NOT NULL,
    cover VARCHAR(256) DEFAULT NULL,
    description TEXT,
    teacher VARCHAR(64) DEFAULT NULL,
    credit DECIMAL(3,1) DEFAULT NULL,
    duration_hours INT DEFAULT NULL COMMENT '学时',
    create_time DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    update_time DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
    INDEX idx_type (type_id),
    INDEX idx_name (name),
    FOREIGN KEY (type_id) REFERENCES db_course_type(id) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO db_course (type_id, name, description, teacher, credit, duration_hours) VALUES
(1, 'Python程序设计', '从零开始学习Python语法与项目实践', '陈老师', 3.0, 48),
(2, '数据结构与算法分析', '线性表、树、图及常用算法', '刘老师', 4.0, 64),
(3, '算法设计与分析', '分治、动态规划、贪心等', '杨老师', 3.0, 48),
(4, 'MySQL数据库原理', 'SQL与数据库设计', '黄老师', 3.0, 48),
(5, 'Linux操作系统', '进程、内存、文件系统', '林老师', 3.0, 48),
(6, '计算机网络原理', 'TCP/IP、HTTP、网络安全', '何老师', 3.0, 48),
(7, '机器学习入门', '监督学习、分类与回归', '吴老师', 3.0, 48),
(8, 'Vue.js前端开发', 'Vue3组合式API与工程化', '郑老师', 2.0, 32),
(9, 'Android应用开发', 'Kotlin与Android SDK', '孙老师', 3.0, 48),
(10, '软件项目管理', '敏捷与Scrum实践', '周老师', 2.0, 32);

-- 4. 学习记录（选课+进度+时长）
CREATE TABLE db_learning_record (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    user_id BIGINT NOT NULL,
    course_id BIGINT NOT NULL,
    progress_percent INT NOT NULL DEFAULT 0 COMMENT '0-100',
    study_minutes INT NOT NULL DEFAULT 0,
    last_study_time DATETIME(6) DEFAULT NULL,
    create_time DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    update_time DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
    UNIQUE KEY uk_user_course (user_id, course_id),
    INDEX idx_user (user_id),
    INDEX idx_course (course_id),
    FOREIGN KEY (user_id) REFERENCES db_user(id) ON DELETE CASCADE,
    FOREIGN KEY (course_id) REFERENCES db_course(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO db_learning_record (user_id, course_id, progress_percent, study_minutes, last_study_time) VALUES
(1, 1, 80, 360, NOW()), (1, 2, 50, 200, NOW()), (2, 1, 100, 480, NOW()), (2, 3, 30, 90, NOW()),
(3, 2, 60, 240, NOW()), (3, 4, 20, 60, NOW()), (4, 1, 40, 120, NOW()), (4, 5, 10, 30, NOW()),
(5, 7, 70, 200, NOW()), (6, 8, 45, 100, NOW());

-- 5. 课程评价
CREATE TABLE db_course_review (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    user_id BIGINT NOT NULL,
    course_id BIGINT NOT NULL,
    rating TINYINT NOT NULL COMMENT '1-5',
    content TEXT,
    create_time DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    INDEX idx_course (course_id),
    INDEX idx_user (user_id),
    FOREIGN KEY (user_id) REFERENCES db_user(id) ON DELETE CASCADE,
    FOREIGN KEY (course_id) REFERENCES db_course(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO db_course_review (user_id, course_id, rating, content) VALUES
(1, 1, 5, '讲得很清晰，适合入门'), (2, 1, 4, '作业量适中'), (1, 2, 5, '数据结构必选'),
(3, 2, 4, '难度适中'), (2, 3, 5, '算法思维提升很大'), (4, 1, 4, '老师很负责'),
(5, 7, 5, '机器学习入门首选'), (6, 8, 4, 'Vue3讲得不错'), (7, 4, 5, '数据库讲得透彻'),
(8, 5, 4, 'Linux实用');

-- 6. 学习资料
CREATE TABLE db_material (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    course_id BIGINT NOT NULL,
    title VARCHAR(128) NOT NULL,
    file_path VARCHAR(256) NOT NULL,
    file_type VARCHAR(32) DEFAULT NULL COMMENT 'pdf, doc, image, video',
    size_kb INT DEFAULT NULL,
    create_time DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    INDEX idx_course (course_id),
    FOREIGN KEY (course_id) REFERENCES db_course(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO db_material (course_id, title, file_path, file_type, size_kb) VALUES
(1, 'Python第1章课件', '/media/materials/python_ch1.pdf', 'pdf', 1200),
(1, 'Python实验指导', '/media/materials/python_lab.pdf', 'pdf', 800),
(2, '数据结构讲义', '/media/materials/ds_lecture.pdf', 'pdf', 2000),
(2, '习题解答', '/media/materials/ds_solutions.pdf', 'pdf', 500),
(3, '算法导论选读', '/media/materials/algo_reading.pdf', 'pdf', 1500),
(4, 'MySQL实验手册', '/media/materials/mysql_lab.pdf', 'pdf', 600),
(5, 'Linux命令速查', '/media/materials/linux_cheat.pdf', 'pdf', 200),
(7, '机器学习笔记', '/media/materials/ml_notes.pdf', 'pdf', 1800),
(8, 'Vue3官方文档摘录', '/media/materials/vue3_doc.pdf', 'pdf', 900),
(10, 'Scrum指南', '/media/materials/scrum_guide.pdf', 'pdf', 400);

-- 7. 社区帖子
CREATE TABLE db_post (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    user_id BIGINT NOT NULL,
    title VARCHAR(128) NOT NULL,
    content TEXT,
    create_time DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    update_time DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
    INDEX idx_user (user_id),
    INDEX idx_create (create_time),
    FOREIGN KEY (user_id) REFERENCES db_user(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO db_post (user_id, title, content) VALUES
(1, 'Python学习路线分享', '本人从零基础到能写小项目，大概用了半年...'),
(2, '数据结构期末复习要点', '重点：二叉树、图、排序算法...'),
(3, '算法竞赛入门建议', '推荐先刷LeetCode简单题...'),
(4, '数据库设计经验', '范式与反范式的权衡...'),
(5, '机器学习入门资源', '吴恩达课程+西瓜书...'),
(6, '前端学习顺序', 'HTML/CSS -> JS -> Vue...'),
(7, 'Linux常用命令整理', 'cd, ls, grep, find...'),
(8, '期末组队做项目', '寻2名同学一起做Web项目...'),
(9, '考研专业课复习', '数据结构与组成原理...'),
(10, '实习面试题汇总', '整理了一些大厂面试题...');

-- 8. 帖子回复
CREATE TABLE db_reply (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    post_id BIGINT NOT NULL,
    user_id BIGINT NOT NULL,
    content TEXT NOT NULL,
    create_time DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    INDEX idx_post (post_id),
    INDEX idx_user (user_id),
    FOREIGN KEY (post_id) REFERENCES db_post(id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES db_user(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO db_reply (post_id, user_id, content) VALUES
(1, 2, '感谢分享！'), (1, 3, '同新手，一起加油'), (2, 1, '已收藏'),
(2, 4, '补充：哈希表也常考'), (3, 5, 'LeetCode 200题足够'), (4, 2, '说得对'),
(5, 6, '西瓜书比较难'), (6, 7, 'Vue3现在很火'), (7, 8, '再加一个 awk'),
(8, 9, '我可以加入');

-- 9. 考试
CREATE TABLE db_exam (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(128) NOT NULL,
    course_id BIGINT DEFAULT NULL,
    total_score INT NOT NULL DEFAULT 100,
    duration_minutes INT NOT NULL DEFAULT 60,
    start_time DATETIME(6) DEFAULT NULL,
    end_time DATETIME(6) DEFAULT NULL,
    create_time DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    update_time DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
    INDEX idx_course (course_id),
    FOREIGN KEY (course_id) REFERENCES db_course(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO db_exam (title, course_id, total_score, duration_minutes, start_time, end_time) VALUES
('Python期中测验', 1, 100, 90, NOW(), DATE_ADD(NOW(), INTERVAL 30 DAY)),
('数据结构单元测试', 2, 100, 60, NOW(), DATE_ADD(NOW(), INTERVAL 30 DAY)),
('算法第一次测验', 3, 100, 90, NOW(), DATE_ADD(NOW(), INTERVAL 30 DAY)),
('数据库SQL测验', 4, 100, 60, NOW(), DATE_ADD(NOW(), INTERVAL 30 DAY)),
('操作系统测验', 5, 100, 90, NOW(), DATE_ADD(NOW(), INTERVAL 30 DAY)),
('网络原理测验', 6, 100, 60, NOW(), DATE_ADD(NOW(), INTERVAL 30 DAY)),
('机器学习测验', 7, 100, 90, NOW(), DATE_ADD(NOW(), INTERVAL 30 DAY)),
('Vue前端测验', 8, 100, 60, NOW(), DATE_ADD(NOW(), INTERVAL 30 DAY)),
('Android测验', 9, 100, 90, NOW(), DATE_ADD(NOW(), INTERVAL 30 DAY)),
('软件工程测验', 10, 100, 60, NOW(), DATE_ADD(NOW(), INTERVAL 30 DAY));

-- 10. 考试题目
CREATE TABLE db_exam_question (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    exam_id BIGINT NOT NULL,
    question_type VARCHAR(16) NOT NULL COMMENT 'choice, judge',
    content TEXT NOT NULL,
    options_json TEXT COMMENT '选择题选项 JSON',
    answer VARCHAR(512) NOT NULL,
    score INT NOT NULL DEFAULT 10,
    sort_order INT NOT NULL DEFAULT 0,
    INDEX idx_exam (exam_id),
    FOREIGN KEY (exam_id) REFERENCES db_exam(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO db_exam_question (exam_id, question_type, content, options_json, answer, score, sort_order) VALUES
(1, 'choice', 'Python中定义函数使用关键字？', '["def","function","func","define"]', 'def', 10, 1),
(1, 'choice', '列表推导式使用什么括号？', '["[]","()","{}","<>"]', '[]', 10, 2),
(2, 'choice', '栈的特点是？', '["LIFO","FIFO","随机","无序"]', 'LIFO', 10, 1),
(2, 'judge', '二叉树可以有多个根节点。', NULL, 'false', 10, 2),
(3, 'choice', '分治法的基本思想是？', '["分解-解决-合并","贪心","动态规划","回溯"]', '分解-解决-合并', 10, 1),
(4, 'choice', 'SQL中查询使用什么语句？', '["SELECT","GET","FETCH","FIND"]', 'SELECT', 10, 1),
(5, 'judge', 'Linux中一切皆文件。', NULL, 'true', 10, 1),
(6, 'choice', 'TCP在OSI中属于？', '["传输层","网络层","应用层","数据链路层"]', '传输层', 10, 1),
(7, 'choice', '监督学习需要？', '["标注数据","无标签数据","半监督","强化"]', '标注数据', 10, 1),
(8, 'choice', 'Vue3组合式API中响应式用？', '["ref/reactive","data","vue2","options"]', 'ref/reactive', 10, 1);

-- 11. 考试记录（用户答题）
CREATE TABLE db_exam_record (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    exam_id BIGINT NOT NULL,
    user_id BIGINT NOT NULL,
    score INT DEFAULT NULL,
    answers_json TEXT COMMENT '用户答案 JSON',
    submit_time DATETIME(6) DEFAULT NULL,
    create_time DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    INDEX idx_exam (exam_id),
    INDEX idx_user (user_id),
    FOREIGN KEY (exam_id) REFERENCES db_exam(id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES db_user(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO db_exam_record (exam_id, user_id, score, submit_time) VALUES
(1, 1, 85, NOW()), (1, 2, 92, NOW()), (2, 1, 78, NOW()), (2, 3, 88, NOW()),
(3, 2, 90, NOW()), (4, 3, 76, NOW()), (5, 4, 82, NOW()), (6, 5, 95, NOW()),
(7, 6, 88, NOW()), (8, 7, 72, NOW());

-- 12. 系统配置（轮播等）
CREATE TABLE db_system_config (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    config_key VARCHAR(64) NOT NULL UNIQUE,
    config_value TEXT,
    remark VARCHAR(128) DEFAULT NULL,
    create_time DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    update_time DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
    INDEX idx_key (config_key)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO db_system_config (config_key, config_value, remark) VALUES
('banner_1', '/media/banners/b1.jpg', '首页轮播图1'),
('banner_2', '/media/banners/b2.jpg', '首页轮播图2'),
('banner_3', '/media/banners/b3.jpg', '首页轮播图3'),
('site_name', '高校课程推荐系统', '站点名称'),
('site_description', '基于协同过滤的智能选课推荐', '站点描述'),
('footer_text', '© 2025 高校课程推荐系统', '页脚文字'),
('max_upload_mb', '10', '上传文件大小限制MB'),
('exam_enabled', '1', '是否开放考试'),
('community_enabled', '1', '是否开放社区'),
('recommend_top_n', '10', '推荐课程数量');
