# Bela Staza

Veb sajt ski prodavnice na kome mogu da se obavljaju funkcije kao što su: prodaja i rezervacija skija, zakazivanje časova skijanja i pregled kupljenih i rezervisanih skija jedino od strane zaposlenih, kao i pregled zakazanih časova od strane instruktora.

Napravljen je u Python-u (Flask), sa bazom podataka napravljenom u MariaDB.

## Mogućnosti

**Kupci**

- pregled ponude skija i filtriranje po brendu, dužini, nivou i ceni
- kupovina skija, uz automatsko smanjenje količine na lageru
- rezervacija skija za izabrani period, uz proveru da li su slobodne
- pregled instruktora, njihovih biografija i cena časova
- slanje zahteva za čas, sa izborom datuma i vremena
- slanje poruke preko kontakt forme

**Instruktori** 

- pregled zahteva za časove i njihovo prihvatanje ili odbijanje
- pregled prihvaćenih časova po datumima

**Zaposleni u finansijskoj službi** 

- pregled kupovina: ko je kupio koje skije i da li su plaćene
- pregled rezervacija: ko je rezervisao koje skije i za koji period

## Tehnologije

- Python 3 i Flask
- MySQL, preko Flask-SQLAlchemy i PyMySQL
- Flask-WTF (CSRF zaštita formi)
- Flask-Migrate
- HTML (Jinja šabloni), CSS i JavaScript

## Pokretanje

Potrebni su Python 3 i MariaDB server. Komande se kucaju u folderu gde je `app.py`.

### 1. Instaliranje paketa

```
python -m pip install Flask Flask-SQLAlchemy Flask-Migrate Flask-WTF PyMySQL cryptography
```

### 2. Pravljenje baze i korisnika

U MariaDB-u, kao administrator:

```sql
CREATE DATABASE IF NOT EXISTS bela_staza CHARACTER SET utf8mb4;
CREATE USER IF NOT EXISTS 'skisajt'@'localhost' IDENTIFIED BY 'LOZINKA';
GRANT ALL PRIVILEGES ON bela_staza.* TO 'skisajt'@'localhost';
```


### 3. Pravljenje tabela

```
python -m flask --app app init-db
```


### 4. Pokretanje sajta

```
python -m flask --app app run --debug
```

Sajt se otvara na adresi <http://127.0.0.1:5000>.

## Prijava za zaposlene

Na stranici **O nama** kliknuti na dugme **Za zaposlene**.

| Ko se prijavljuje | Email | Šifra |
|---|---|---|
| Instruktor | `email_instruktora` iz tabele `instruktori` | `JMBG_instruktora` |
| Zaposleni | `email_zaposlenog` iz tabele `finansijska_sluzba` | `JMBG_zaposlenog` |



## Podešavanja

Aplikacija čita sledeće promenljive okruženja. Ako nisu zadate, koriste se podrazumevane vrednosti iz `app.py`.

| Promenljiva | Značenje | Podrazumevano |
|---|---|---|
| `DB_USER` | korisnik baze | `skisajt` |
| `DB_PASSWORD` | lozinka baze | `LOZINKA` |
| `DB_HOST` | adresa servera | `127.0.0.1` |
| `DB_PORT` | port | `3306` |
| `DB_NAME` | naziv baze | `bela_staza` |
| `SECRET_KEY` | ključ za sesije i CSRF zaštitu | vidi `app.py` |


## Ograničenja

Projekat je napravljen u obrazovne svrhe i nije spreman za javno objavljivanje:

- plaćanje se ne obrađuje, čuva se samo izabrani način plaćanja
- uplate se ne unose preko sajta, nego direktno u bazu
- potvrde se ne šalju na email
