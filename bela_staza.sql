-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Dec 23, 2026 at 11:47 PM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `bela_staza`
--

-- --------------------------------------------------------

--
-- Table structure for table `cenovnik`
--

CREATE TABLE `cenovnik` (
  `JMBG_instruktora` varchar(50) NOT NULL,
  `nivo_skijasa` varchar(50) NOT NULL,
  `cena_casa` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `cenovnik`
--

INSERT INTO `cenovnik` (`JMBG_instruktora`, `nivo_skijasa`, `cena_casa`) VALUES
('2586937512049', 'napredni', 5200),
('2586937512049', 'osnovni', 3100),
('2586937512049', 'srednji', 4150),
('3129784065892', 'napredni', 4700),
('3129784065892', 'osnovni', 2500),
('3129784065892', 'srednji', 3300),
('4578231659234', 'napredni', 6200),
('4578231659234', 'osnovni', 3200),
('4578231659234', 'srednji', 4800),
('5122347950126', 'napredni', 4600),
('5122347950126', 'osnovni', 3000),
('5122347950126', 'srednji', 3800);

-- --------------------------------------------------------

--
-- Table structure for table `dostupnost_skija`
--

CREATE TABLE `dostupnost_skija` (
  `sifra_skija` varchar(150) NOT NULL,
  `datum` date NOT NULL,
  `status_skija` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `finansijska_sluzba`
--

CREATE TABLE `finansijska_sluzba` (
  `JMBG_zaposlenog` varchar(50) NOT NULL,
  `ime_zaposlenog` varchar(50) NOT NULL,
  `prezime_zaposlenog` varchar(50) NOT NULL,
  `adresa_zaposlenog` varchar(150) NOT NULL,
  `telefon_zaposlenog` varchar(50) NOT NULL,
  `uloga` varchar(50) NOT NULL,
  `email_zaposlenog` varchar(120) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `finansijska_sluzba`
--

INSERT INTO `finansijska_sluzba` (`JMBG_zaposlenog`, `ime_zaposlenog`, `prezime_zaposlenog`, `adresa_zaposlenog`, `telefon_zaposlenog`, `uloga`, `email_zaposlenog`) VALUES
('1567892305149', 'Aleksa', 'Mitrović', 'Beogradska 20', '0623781502', 'prodavac', 'aleksa.mitrovic@gmail.com'),
('4831602982103', 'Mira', 'Mikić', 'Molerova 12', '0645896123', 'administrator', 'mira.mikic@gmail.com');

-- --------------------------------------------------------

--
-- Table structure for table `instruktori`
--

CREATE TABLE `instruktori` (
  `JMBG_instruktora` varchar(50) NOT NULL,
  `ime_instruktora` varchar(50) NOT NULL,
  `prezime_instruktora` varchar(50) NOT NULL,
  `datum_rodjenja` date NOT NULL,
  `telefon_instruktora` varchar(50) NOT NULL,
  `nivo_licence` varchar(50) NOT NULL,
  `email_instruktora` varchar(120) NOT NULL,
  `biografija` text NOT NULL,
  `kratka_biografija` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `instruktori`
--

INSERT INTO `instruktori` (`JMBG_instruktora`, `ime_instruktora`, `prezime_instruktora`, `datum_rodjenja`, `telefon_instruktora`, `nivo_licence`, `email_instruktora`, `biografija`, `kratka_biografija`) VALUES
('2586937512049', 'Marko', 'Petrović', '1989-03-01', '0645831278', 'ISIA licenca – internacionalni nivo 2', 'marko.petrovic@gmail.com', 'Marko je bivši član juniorske reprezentacije Srbije, a posle takmičarske karijere posvetio se pedagoškom radu. Više od 12 godina radi kao instruktor i trener skijanja u zemlji i inostranstvu (Austrija i Italija), gde je stekao ISIA licencu. Posebno ga raduju kursevi za početnike, jer kaže da je najveće zadovoljstvo kada klijent prvi put samostalno spusti stazu. Vodi i napredne tehničke treninge: skretanje po ivici, vožnju po zaleđenoj podlozi i uvod u freeride.', 'Skijaški trener sa 12 godina iskustva. Specijalizovan za rad sa decom i početnicima, a podjednako uživa i u usavršavanju skijaša naprednog nivoa.'),
('3129784065892', 'Stefan', 'Ilić', '1997-05-29', '0672593184', 'Licenca instruktora skijanja (nacionalna)', 'stefan.ilic@gmail.com', 'Stefan je instruktor sa nacionalnom licencom i takmičar u disciplini skiercross. Rođen je na Kopaoniku, gde i danas živi i radi tokom cele zime. Njegova specijalnost je prebacivanje skijaša sa pripremljenih staza na prve freeride terene: čitanje terena, bezbednost i pravilno raspoređivanje težine u dubokom snegu. Časove prilagođava tempu klijenta i prvo snima vožnju kako bi zajedno analizirali greške.', 'Mladi instruktor sa 5 godina iskustva i velikom strašću prema freeride-u. Najviše voli da radi sa rekreativcima srednjeg nivoa.'),
('4578231659234', 'Ana', 'Nikolić', '1985-10-17', '0629567182', 'ITR licenca – trener skijanja', 'ana.nikolic@gmail.com', 'Ana je magistar fizičke kulture i trener skijanja sa ITR licencom. Petnaest godina vodi mlade takmičare u skijaškom klubu, a rekreativcima drži intenzivne tehničke treninge posle kojih većina klijenata napreduje, prelaskom na viši nivo. Poseban fokus stavlja na fizičku pripremu za skijanje, korektan stav i rad ivicom skije. Časove drži na srpskom i engleskom jeziku.', 'Trener sa 15 godina iskustva u radu sa takmičarima i rekreativcima koji žele brz napredak u tehnici.'),
('5122347950126', 'Jelena', 'Jovanović', '1989-08-15', '0632794015', 'ISIA licenca – internacionalni nivo 2', 'jelena.jovanovic@gmail.com', 'Jelena je dugogodišnji član Ski kluba „Bela staza“, sa ISIA licencom i metodom rada kroz igru, posebno prilagođenom deci od 4 do 10 godina. Radila je u ski školama u Srbiji i Bugarskoj, a pored nastave organizuje i vikend-seminare skijanja za žene. Njeni časovi su poznati po smirenoj atmosferi bez pritiska i jasnim objašnjenjima korak po korak.', 'Instruktorka sa 9 godina iskustva i strpljivim pristupom. Poznata po radu sa ženama i decom koja prvi put staju na skije.');

-- --------------------------------------------------------

--
-- Table structure for table `klijenti`
--

CREATE TABLE `klijenti` (
  `sifra_klijenta` int(11) NOT NULL,
  `ime_klijenta` varchar(50) NOT NULL,
  `prezime_klijenta` varchar(50) NOT NULL,
  `datum_rodjenja` date DEFAULT NULL,
  `email_klijenta` varchar(120) NOT NULL,
  `telefon_klijenta` varchar(120) NOT NULL,
  `adresa_klijenta` varchar(150) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `klijenti`
--

INSERT INTO `klijenti` (`sifra_klijenta`, `ime_klijenta`, `prezime_klijenta`, `datum_rodjenja`, `email_klijenta`, `telefon_klijenta`, `adresa_klijenta`) VALUES
(1, 'bla', 'bla', NULL, 'bla@info.com', '25689855635', NULL),
(2, 'fuala', 'la', NULL, 'bla@info.com', '025145858', 'tral'),
(3, 'bla', 'bla', NULL, 'bla@info.com', '25689855635', NULL);

-- --------------------------------------------------------

--
-- Table structure for table `narudzbine`
--

CREATE TABLE `narudzbine` (
  `sifra_narudzbine` int(11) NOT NULL,
  `sifra_klijenta` int(11) NOT NULL,
  `datum_narudzbine` datetime NOT NULL,
  `status_narudzbine` varchar(50) NOT NULL,
  `nacin_placanja` varchar(50) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `narudzbine`
--

INSERT INTO `narudzbine` (`sifra_narudzbine`, `sifra_klijenta`, `datum_narudzbine`, `status_narudzbine`, `nacin_placanja`) VALUES
(1, 2, '2026-12-22 23:42:01', 'nova', 'Gotovinom pri preuzimanju');

-- --------------------------------------------------------

--
-- Table structure for table `poruke`
--

CREATE TABLE `poruke` (
  `sifra_poruke` int(11) NOT NULL,
  `ime` varchar(100) NOT NULL,
  `email` varchar(120) NOT NULL,
  `poruka` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `rezervacija_skija`
--

CREATE TABLE `rezervacija_skija` (
  `sifra_rezervacije` int(11) NOT NULL,
  `sifra_klijenta` int(11) NOT NULL,
  `datum_od` date NOT NULL,
  `datum_do` date NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `skije`
--

CREATE TABLE `skije` (
  `sifra_skija` varchar(150) NOT NULL,
  `brend` varchar(50) NOT NULL,
  `model` varchar(50) NOT NULL,
  `duzina` float NOT NULL,
  `tezina` float NOT NULL,
  `nivo_skijasa` varchar(50) NOT NULL,
  `terenski_tip` varchar(50) NOT NULL,
  `cena` int(11) NOT NULL,
  `cena_rezervacija_dan` int(11) NOT NULL,
  `radius` float NOT NULL,
  `talija` int(11) NOT NULL,
  `kolicina_na_lageru` int(11) NOT NULL,
  `opis` text DEFAULT NULL,
  `namena` varchar(120) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `skije`
--

INSERT INTO `skije` (`sifra_skija`, `brend`, `model`, `duzina`, `tezina`, `nivo_skijasa`, `terenski_tip`, `cena`, `cena_rezervacija_dan`, `radius`, `talija`, `kolicina_na_lageru`, `opis`, `namena`) VALUES
('atomic-cloud-q9', 'Atomic', 'Cloud Q9 + vez M 10 GW', 155, 2.7, 'srednji', 'Pista', 57050, 2900, 13, 72, 4, 'Lagane ženske skije sa lakim ulaskom u krivinu. Idealne za rekreativne skijaše srednjeg nivoa koji žele sigurnu i bezbrižnu vožnju po pripremljenim stazama.', 'Ženske skije – pripremljene staze'),
('atomic-redster-x9', 'Atomic', 'Redster X9 Revoshock S', 156, 3.1, 'napredni', 'Pista', 105850, 5100, 12.1, 68, 11, 'Trkački slalomski par skija za skijaše koji traže maksimalnu preciznost i agresivan ulazak u krivinu. Revoshock amortizeri apsorbuju vibracije, tako da skije ostaju stabilne i na zaleđenim stazama.', 'Slalom i krive staze'),
('elan-explore-8', 'Elan', 'Explore 8', 150, 2.6, 'pocetni', 'Pista', 38900, 1920, 14, 72, 10, 'Pouzdane i tolerantne početničke skije sa mekim i predvidljivim ponašanjem. Idealne za prve dane na snegu i nesigurne korake na stazi.', 'Početničke skije – pripremljene staze'),
('elan-wingman-78-c', 'Elan', 'Wingman 78 C', 166, 3, 'srednji', 'Pista', 63000, 3200, 14.5, 78, 8, 'Energične stazaške skije sa Amphibio profilom koji lakše izvodi krivinu. Odlične za skijaše srednjeg nivoa koji vole duge, ravnomerne krivine.', 'Pripremljene staze'),
('fischer-my-curv-dti', 'Fischer', 'My Curv DTI', 154, 2.9, 'srednji', 'Pista', 70200, 3500, 13.5, 76, 7, 'Ženske skije visokih performansi koje lako kontrolišu tempo vožnje. Odličan izbor za skijaše srednjeg nivoa koji žele da unaprede tehniku krivine.', 'Ženske skije – pripremljene staze'),
('fischer-rc-one-82-gt', 'Fischer', 'RC One 82 GT', 170, 3.4, 'napredni', 'All-mountain', 83690, 4000, 15, 82, 5, 'Svestran all-mountain par skija koji odlično drži krivinu na tvrdoj podlozi, a uz širu taliju sigurno vozi i kroz trave i po mekom snegu.', 'Sve staze (all-mountain)'),
('head-kore-87', 'Head', 'Kore 87', 170, 3.3, 'srednji', 'All-mountain ', 75860, 4150, 17.6, 87, 15, 'Lagane Kore skije za vožnju po stazama i van njih. Odličan izbor za skijaše srednjeg nivoa koji žele jedan par za sve uslove.', 'All-mountain i freeride'),
('head-supershape-e-magnum', 'Head', 'Supershape e-Magnum', 170, 3.2, 'napredni', 'All-mountain', 93540, 4530, 14.5, 72, 5, 'Čuveni veliki-model iz Supershape porodice. Graciozno klizi kroz duge krivine, a uz GRAVITY frajm ostaje stabilan i na velikim brzinama.', 'Sve staze');

-- --------------------------------------------------------

--
-- Table structure for table `slanje_zahteva`
--

CREATE TABLE `slanje_zahteva` (
  `sifra_zahteva` int(11) NOT NULL,
  `sifra_klijenta` int(11) NOT NULL,
  `JMBG_instruktora` varchar(50) NOT NULL,
  `sifra_termina` varchar(50) DEFAULT NULL,
  `nivo` varchar(50) DEFAULT NULL,
  `napomena` text DEFAULT NULL,
  `status_zahteva` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `slanje_zahteva`
--

INSERT INTO `slanje_zahteva` (`sifra_zahteva`, `sifra_klijenta`, `JMBG_instruktora`, `sifra_termina`, `nivo`, `napomena`, `status_zahteva`) VALUES
(1, 1, '2586937512049', '2027-01-01-09:00', 'osnovni', '', 'prihvacen'),
(2, 3, '4578231659234', '2026-12-31-09:00', 'osnovni', 'jdnfyur', 'prihvacen');

-- --------------------------------------------------------

--
-- Table structure for table `stavke_narudzbine`
--

CREATE TABLE `stavke_narudzbine` (
  `sifra_narudzbine` int(11) NOT NULL,
  `sifra_skija` varchar(150) NOT NULL,
  `narucena_kolicina` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `stavke_narudzbine`
--

INSERT INTO `stavke_narudzbine` (`sifra_narudzbine`, `sifra_skija`, `narucena_kolicina`) VALUES
(1, 'atomic-redster-x9', 1);

-- --------------------------------------------------------

--
-- Table structure for table `stavke_rezervacije`
--

CREATE TABLE `stavke_rezervacije` (
  `sifra_rezervacije` int(11) NOT NULL,
  `sifra_skija` varchar(150) NOT NULL,
  `kolicina` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `termini`
--

CREATE TABLE `termini` (
  `sifra_termina` varchar(50) NOT NULL,
  `datum_termina` date NOT NULL,
  `vreme_od` varchar(50) NOT NULL,
  `vreme_do` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `termini`
--

INSERT INTO `termini` (`sifra_termina`, `datum_termina`, `vreme_od`, `vreme_do`) VALUES
('2026-12-31-09:00', '2026-12-31', '09:00', '10:00'),
('2027-01-01-09:00', '2027-01-01', '09:00', '10:00');

-- --------------------------------------------------------

--
-- Table structure for table `uplata_casova`
--

CREATE TABLE `uplata_casova` (
  `sifra_uplate_casova` int(11) NOT NULL,
  `sifra_klijenta` int(11) NOT NULL,
  `JMBG_instruktora` varchar(50) NOT NULL,
  `status_uplate_casova` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `uplata_rezervacije`
--

CREATE TABLE `uplata_rezervacije` (
  `sifra_uplate_rezervacije` int(11) NOT NULL,
  `sifra_rezervacije` int(11) NOT NULL,
  `JMBG_zaposlenog` varchar(50) NOT NULL,
  `datum_uplate_rezervacije` datetime NOT NULL,
  `status_uplate_rezervacije` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `uplate_skija`
--

CREATE TABLE `uplate_skija` (
  `sifra_uplate_skija` int(11) NOT NULL,
  `sifra_narudzbine` int(11) NOT NULL,
  `JMBG_zaposlenog` varchar(50) NOT NULL,
  `datum_uplate_skija` datetime NOT NULL,
  `status_uplate_skija` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Indexes for dumped tables
--

--
-- Indexes for table `cenovnik`
--
ALTER TABLE `cenovnik`
  ADD PRIMARY KEY (`JMBG_instruktora`,`nivo_skijasa`);

--
-- Indexes for table `dostupnost_skija`
--
ALTER TABLE `dostupnost_skija`
  ADD PRIMARY KEY (`sifra_skija`,`datum`);

--
-- Indexes for table `finansijska_sluzba`
--
ALTER TABLE `finansijska_sluzba`
  ADD PRIMARY KEY (`JMBG_zaposlenog`);

--
-- Indexes for table `instruktori`
--
ALTER TABLE `instruktori`
  ADD PRIMARY KEY (`JMBG_instruktora`);

--
-- Indexes for table `klijenti`
--
ALTER TABLE `klijenti`
  ADD PRIMARY KEY (`sifra_klijenta`);

--
-- Indexes for table `narudzbine`
--
ALTER TABLE `narudzbine`
  ADD PRIMARY KEY (`sifra_narudzbine`),
  ADD KEY `sifra_klijenta` (`sifra_klijenta`);

--
-- Indexes for table `poruke`
--
ALTER TABLE `poruke`
  ADD PRIMARY KEY (`sifra_poruke`);

--
-- Indexes for table `rezervacija_skija`
--
ALTER TABLE `rezervacija_skija`
  ADD PRIMARY KEY (`sifra_rezervacije`),
  ADD KEY `sifra_klijenta` (`sifra_klijenta`);

--
-- Indexes for table `skije`
--
ALTER TABLE `skije`
  ADD PRIMARY KEY (`sifra_skija`);

--
-- Indexes for table `slanje_zahteva`
--
ALTER TABLE `slanje_zahteva`
  ADD PRIMARY KEY (`sifra_zahteva`),
  ADD KEY `sifra_klijenta` (`sifra_klijenta`),
  ADD KEY `JMBG_instruktora` (`JMBG_instruktora`),
  ADD KEY `sifra_termina` (`sifra_termina`);

--
-- Indexes for table `stavke_narudzbine`
--
ALTER TABLE `stavke_narudzbine`
  ADD PRIMARY KEY (`sifra_narudzbine`,`sifra_skija`),
  ADD KEY `sifra_skija` (`sifra_skija`);

--
-- Indexes for table `stavke_rezervacije`
--
ALTER TABLE `stavke_rezervacije`
  ADD PRIMARY KEY (`sifra_rezervacije`,`sifra_skija`),
  ADD KEY `sifra_skija` (`sifra_skija`);

--
-- Indexes for table `termini`
--
ALTER TABLE `termini`
  ADD PRIMARY KEY (`sifra_termina`);

--
-- Indexes for table `uplata_casova`
--
ALTER TABLE `uplata_casova`
  ADD PRIMARY KEY (`sifra_uplate_casova`),
  ADD KEY `sifra_klijenta` (`sifra_klijenta`),
  ADD KEY `JMBG_instruktora` (`JMBG_instruktora`);

--
-- Indexes for table `uplata_rezervacije`
--
ALTER TABLE `uplata_rezervacije`
  ADD PRIMARY KEY (`sifra_uplate_rezervacije`),
  ADD KEY `sifra_rezervacije` (`sifra_rezervacije`),
  ADD KEY `JMBG_zaposlenog` (`JMBG_zaposlenog`);

--
-- Indexes for table `uplate_skija`
--
ALTER TABLE `uplate_skija`
  ADD PRIMARY KEY (`sifra_uplate_skija`),
  ADD KEY `sifra_narudzbine` (`sifra_narudzbine`),
  ADD KEY `JMBG_zaposlenog` (`JMBG_zaposlenog`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `klijenti`
--
ALTER TABLE `klijenti`
  MODIFY `sifra_klijenta` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `narudzbine`
--
ALTER TABLE `narudzbine`
  MODIFY `sifra_narudzbine` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `poruke`
--
ALTER TABLE `poruke`
  MODIFY `sifra_poruke` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `rezervacija_skija`
--
ALTER TABLE `rezervacija_skija`
  MODIFY `sifra_rezervacije` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `slanje_zahteva`
--
ALTER TABLE `slanje_zahteva`
  MODIFY `sifra_zahteva` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `uplata_casova`
--
ALTER TABLE `uplata_casova`
  MODIFY `sifra_uplate_casova` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `uplata_rezervacije`
--
ALTER TABLE `uplata_rezervacije`
  MODIFY `sifra_uplate_rezervacije` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `uplate_skija`
--
ALTER TABLE `uplate_skija`
  MODIFY `sifra_uplate_skija` int(11) NOT NULL AUTO_INCREMENT;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `cenovnik`
--
ALTER TABLE `cenovnik`
  ADD CONSTRAINT `cenovnik_ibfk_1` FOREIGN KEY (`JMBG_instruktora`) REFERENCES `instruktori` (`JMBG_instruktora`);

--
-- Constraints for table `dostupnost_skija`
--
ALTER TABLE `dostupnost_skija`
  ADD CONSTRAINT `dostupnost_skija_ibfk_1` FOREIGN KEY (`sifra_skija`) REFERENCES `skije` (`sifra_skija`);

--
-- Constraints for table `narudzbine`
--
ALTER TABLE `narudzbine`
  ADD CONSTRAINT `narudzbine_ibfk_1` FOREIGN KEY (`sifra_klijenta`) REFERENCES `klijenti` (`sifra_klijenta`);

--
-- Constraints for table `rezervacija_skija`
--
ALTER TABLE `rezervacija_skija`
  ADD CONSTRAINT `rezervacija_skija_ibfk_1` FOREIGN KEY (`sifra_klijenta`) REFERENCES `klijenti` (`sifra_klijenta`);

--
-- Constraints for table `slanje_zahteva`
--
ALTER TABLE `slanje_zahteva`
  ADD CONSTRAINT `slanje_zahteva_ibfk_1` FOREIGN KEY (`sifra_klijenta`) REFERENCES `klijenti` (`sifra_klijenta`),
  ADD CONSTRAINT `slanje_zahteva_ibfk_2` FOREIGN KEY (`JMBG_instruktora`) REFERENCES `instruktori` (`JMBG_instruktora`),
  ADD CONSTRAINT `slanje_zahteva_ibfk_3` FOREIGN KEY (`sifra_termina`) REFERENCES `termini` (`sifra_termina`);

--
-- Constraints for table `stavke_narudzbine`
--
ALTER TABLE `stavke_narudzbine`
  ADD CONSTRAINT `stavke_narudzbine_ibfk_1` FOREIGN KEY (`sifra_narudzbine`) REFERENCES `narudzbine` (`sifra_narudzbine`),
  ADD CONSTRAINT `stavke_narudzbine_ibfk_2` FOREIGN KEY (`sifra_skija`) REFERENCES `skije` (`sifra_skija`);

--
-- Constraints for table `stavke_rezervacije`
--
ALTER TABLE `stavke_rezervacije`
  ADD CONSTRAINT `stavke_rezervacije_ibfk_1` FOREIGN KEY (`sifra_rezervacije`) REFERENCES `rezervacija_skija` (`sifra_rezervacije`),
  ADD CONSTRAINT `stavke_rezervacije_ibfk_2` FOREIGN KEY (`sifra_skija`) REFERENCES `skije` (`sifra_skija`);

--
-- Constraints for table `uplata_casova`
--
ALTER TABLE `uplata_casova`
  ADD CONSTRAINT `uplata_casova_ibfk_1` FOREIGN KEY (`sifra_klijenta`) REFERENCES `klijenti` (`sifra_klijenta`),
  ADD CONSTRAINT `uplata_casova_ibfk_2` FOREIGN KEY (`JMBG_instruktora`) REFERENCES `instruktori` (`JMBG_instruktora`);

--
-- Constraints for table `uplata_rezervacije`
--
ALTER TABLE `uplata_rezervacije`
  ADD CONSTRAINT `uplata_rezervacije_ibfk_1` FOREIGN KEY (`sifra_rezervacije`) REFERENCES `rezervacija_skija` (`sifra_rezervacije`),
  ADD CONSTRAINT `uplata_rezervacije_ibfk_2` FOREIGN KEY (`JMBG_zaposlenog`) REFERENCES `finansijska_sluzba` (`JMBG_zaposlenog`);

--
-- Constraints for table `uplate_skija`
--
ALTER TABLE `uplate_skija`
  ADD CONSTRAINT `uplate_skija_ibfk_1` FOREIGN KEY (`sifra_narudzbine`) REFERENCES `narudzbine` (`sifra_narudzbine`),
  ADD CONSTRAINT `uplate_skija_ibfk_2` FOREIGN KEY (`JMBG_zaposlenog`) REFERENCES `finansijska_sluzba` (`JMBG_zaposlenog`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
