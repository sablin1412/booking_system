-- 1. Выборка списков: Получение всех проектов (сортировка по алфавиту)
SELECT id, title, student, supervisor FROM projects ORDER BY title;

-- 2. Выборка списков: Получение всех этапов
SELECT id, project_id, stage_name, status FROM stages;

-- 3. Фильтрация (WHERE): Проекты конкретного руководителя (например, Ящун)
SELECT id, title, student FROM projects WHERE supervisor LIKE '%Ящун%';

-- 4. Фильтрация (WHERE): Завершенные этапы
SELECT id, stage_name, status FROM stages WHERE status = 'Завершено';

-- 5. Соединение (JOIN): Подробная информация об этапах с названием проекта
SELECT stages.id, stages.stage_name, stages.status, projects.title AS project_title 
FROM stages 
JOIN projects ON stages.project_id = projects.id;

-- 6. Соединение (JOIN): Этапы конкретного студента
SELECT stages.stage_name, projects.student 
FROM stages 
JOIN projects ON stages.project_id = projects.id 
WHERE projects.student = 'Саблин И.П.';

-- 7. Агрегация: Общее количество проектов
SELECT COUNT(*) AS total_projects FROM projects;

-- 8. Агрегация: Количество этапов в работе
SELECT COUNT(*) AS active_stages FROM stages WHERE status = 'В работе';

-- 9. Группировка (GROUP BY): Количество этапов по каждому проекту
SELECT projects.title, COUNT(stages.id) AS stages_count 
FROM projects 
LEFT JOIN stages ON projects.id = stages.project_id 
GROUP BY projects.id, projects.title;

-- 10. Группировка и фильтрация (HAVING): Проекты, у которых больше 1 этапа
SELECT projects.title, COUNT(stages.id) AS stages_count 
FROM projects 
JOIN stages ON projects.id = stages.project_id 
GROUP BY projects.id, projects.title 
HAVING COUNT(stages.id) > 1;