CREATE TABLE `prisoner` (
  `Case_id` varchar(45) NOT NULL,
  `Prisoner_no` int NOT NULL,
  `Prisoner_name` varchar(45) NOT NULL,
  `Nick_name` varchar(45) NOT NULL,
  `arrest_date` varchar(45) NOT NULL,
  `dateOfcrime` varchar(45) NOT NULL,
  `address` varchar(45) NOT NULL,
  `age` int NOT NULL,
  `occupation` varchar(45) NOT NULL,
  `BirthMark` varchar(45) NOT NULL,
  `crimeType` varchar(45) NOT NULL,
  `fatherName` varchar(45) NOT NULL,
  `gender` varchar(45) NOT NULL,
  `wanted` varchar(45) NOT NULL,
  PRIMARY KEY (`Prisoner_no`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;