-- #region tabele
SELECT name FROM sys.tables ORDER BY name;
-- #endregion

-- #region cont
SELECT UserName, Email, EmailConfirmed FROM AspNetUsers;
-- #endregion

-- #region date
-- 1. categoriile: nu depind de niciun tabel (Id se generează singur: 1, 2, 3)
INSERT INTO Categories (CategoryName)
VALUES (N'Hackathon'), (N'Workshop'), (N'Concert');

-- 2. evenimentele: CategoryId trebuie să existe în Categories
INSERT INTO Events (Title, Description, Date, Location, CategoryId)
VALUES (N'Hackathon FMI 2026', N'Maraton de programare', '2026-11-14T10:00:00', N'FMI', 1),
       (N'Workshop ASP.NET Core MVC', N'EF Core și Identity', '2026-11-05T16:00:00', N'Laboratorul 308, FMI', 2),
       (N'Workshop Git și GitHub', N'Lucrul în echipă', '2026-12-03T16:00:00', N'Laboratorul 308, FMI', 2);

-- 3. recenziile: EventId trebuie să existe în Events
INSERT INTO Reviews (Content, Date, EventId)
VALUES (N'Organizare foarte bună', '2026-11-15T12:00:00', 1),
       (N'Teme interesante', '2026-11-15T18:30:00', 1);
-- #endregion
