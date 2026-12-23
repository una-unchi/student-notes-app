import os
from datetime import date, datetime, timedelta

import click
from dotenv import load_dotenv
from flask import Flask, abort, flash, redirect, render_template, request, session, url_for
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect
from sqlalchemy import URL, text
from sqlalchemy.exc import OperationalError

load_dotenv()

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "samo-za-razvoj")

app.config["SQLALCHEMY_DATABASE_URI"] = URL.create(
    "mysql+pymysql",
    username=os.environ.get("DB_USER", "skisajt"),
    password=os.environ.get("DB_PASSWORD"),
    host=os.environ.get("DB_HOST", "127.0.0.1"),
    port=int(os.environ.get("DB_PORT", "3306")),
    database=os.environ.get("DB_NAME", "bela_staza"),
    query={"charset": "utf8mb4"},
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {"pool_pre_ping": True}

csrf = CSRFProtect(app)
db = SQLAlchemy(app)
migrate = Migrate(app, db)

class Klijenti(db.Model):
    __tablename__ = "klijenti"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"}
    sifra_klijenta = db.Column(db.Integer, primary_key=True)
    ime_klijenta = db.Column(db.String(50), nullable=False)
    prezime_klijenta = db.Column(db.String(50), nullable=False)
    datum_rodjenja = db.Column(db.Date, nullable=True)
    email_klijenta = db.Column(db.String(120), nullable=False)
    telefon_klijenta = db.Column(db.String(120), nullable=False)
    adresa_klijenta = db.Column(db.String(150))

class Instruktori(db.Model):
    __tablename__ = "instruktori"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"}
    JMBG_instruktora = db.Column(db.String(50), primary_key=True)
    ime_instruktora = db.Column(db.String(50), nullable=False)
    prezime_instruktora = db.Column(db.String(50), nullable=False)
    datum_rodjenja = db.Column(db.Date, nullable=False)
    telefon_instruktora = db.Column(db.String(50), nullable=False)
    nivo_licence = db.Column(db.String(50), nullable=False)
    email_instruktora = db.Column(db.String(120), nullable=False)
    biografija = db.Column(db.Text, nullable=False)
    kratka_biografija = db.Column(db.Text, nullable=False)

    @property
    def id(self):  # sabloni koriste i.id
        return self.JMBG_instruktora

    @property
    def ime(self):
        return f"{self.ime_instruktora} {self.prezime_instruktora}"

    @property
    def licenca(self):
        return f"Licenca: {self.nivo_licence}"

    @property
    def slika(self):  # static/slike/instruktor-<JMBG>.jpg
        return f"instruktor-{self.JMBG_instruktora}.jpg"

    @property
    def cene(self):
        redovi = db.session.scalars(db.select(Cenovnik).filter_by(JMBG_instruktora=self.JMBG_instruktora))
        return [podaci_cene(r) for r in redovi if r.nivo_skijasa in NIVOI_CASA]

class Termini(db.Model):
    __tablename__ = "termini"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"}
    sifra_termina = db.Column(db.String(50), primary_key=True)
    datum_termina = db.Column(db.Date, nullable=False)
    vreme_od = db.Column(db.String(50), nullable=False)
    vreme_do = db.Column(db.String(50), nullable=False)

class Cenovnik(db.Model):
    __tablename__ = "cenovnik"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"}
    JMBG_instruktora = db.Column(db.String(50), db.ForeignKey("instruktori.JMBG_instruktora"), primary_key=True)
    nivo_skijasa = db.Column(db.String(50), primary_key=True)  # osnovni / srednji / napredni
    cena_casa = db.Column(db.Integer, nullable=False)

class Slanje_zahteva(db.Model):
    __tablename__ = "slanje_zahteva"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"}
    sifra_zahteva = db.Column(db.Integer, primary_key=True)
    sifra_klijenta = db.Column(db.Integer, db.ForeignKey("klijenti.sifra_klijenta"), nullable=False)
    JMBG_instruktora = db.Column(db.String(50), db.ForeignKey("instruktori.JMBG_instruktora"), nullable=False)
    sifra_termina = db.Column(db.String(50), db.ForeignKey("termini.sifra_termina"))
    nivo = db.Column(db.String(50))
    napomena = db.Column(db.Text)
    status_zahteva = db.Column(db.String(50), nullable=False)

class Uplata_casova(db.Model):
    __tablename__ = "uplata_casova"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"}
    sifra_uplate_casova = db.Column(db.Integer, primary_key=True)
    sifra_klijenta = db.Column(db.Integer, db.ForeignKey("klijenti.sifra_klijenta"), nullable=False)
    JMBG_instruktora = db.Column(db.String(50), db.ForeignKey("instruktori.JMBG_instruktora"), nullable=False)
    status_uplate_casova = db.Column(db.String(50), nullable=False)

class Finansijska_sluzba(db.Model):
    __tablename__ = "finansijska_sluzba"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"}
    JMBG_zaposlenog = db.Column(db.String(50), primary_key=True)
    ime_zaposlenog = db.Column(db.String(50), nullable=False)
    prezime_zaposlenog = db.Column(db.String(50), nullable=False)
    adresa_zaposlenog = db.Column(db.String(150), nullable=False)
    telefon_zaposlenog = db.Column(db.String(50), nullable=False)
    uloga = db.Column(db.String(50), nullable=False)
    email_zaposlenog = db.Column(db.String(120), nullable=False)

class Skije(db.Model):
    __tablename__ = "skije"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"}
    sifra_skija = db.Column(db.String(150), primary_key=True)
    brend = db.Column(db.String(50), nullable=False)
    model = db.Column(db.String(50), nullable=False)
    duzina = db.Column(db.Float, nullable=False)
    tezina = db.Column(db.Float, nullable=False)
    nivo_skijasa = db.Column(db.String(50), nullable=False)
    terenski_tip = db.Column(db.String(50), nullable=False)
    cena = db.Column(db.Integer, nullable=False)
    cena_rezervacija_dan = db.Column(db.Integer, nullable=False)
    radius = db.Column(db.Float, nullable=False)
    talija = db.Column(db.Integer, nullable=False)
    kolicina_na_lageru = db.Column(db.Integer,nullable=False)
    opis = db.Column(db.Text)
    namena = db.Column(db.String(120), nullable=False)

    @property
    def id(self):  # sabloni koriste s.id
        return self.sifra_skija

    @property
    def slika(self):  # static/slike/<sifra_skija>.jpg
        return f"{self.sifra_skija}.jpg"

class Narudzbine(db.Model):
    __tablename__ = "narudzbine"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"}
    sifra_narudzbine = db.Column(db.Integer, primary_key=True)
    sifra_klijenta = db.Column(db.Integer, db.ForeignKey("klijenti.sifra_klijenta"), nullable=False)
    datum_narudzbine = db.Column(db.DateTime, default=datetime.now, nullable=False)
    status_narudzbine = db.Column(db.String(50), nullable=False)
    nacin_placanja = db.Column(db.String(50))


class Stavke_narudzbine(db.Model):
    __tablename__ = "stavke_narudzbine"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"}
    sifra_narudzbine = db.Column(db.Integer, db.ForeignKey("narudzbine.sifra_narudzbine"), primary_key=True)
    sifra_skija = db.Column(db.String(150), db.ForeignKey("skije.sifra_skija"), primary_key=True)
    narucena_kolicina = db.Column(db.Integer, nullable=False)

class Uplate_skija(db.Model):
    __tablename__ = "uplate_skija"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"}
    sifra_uplate_skija = db.Column(db.Integer, primary_key=True)
    sifra_narudzbine = db.Column(db.Integer, db.ForeignKey("narudzbine.sifra_narudzbine"), nullable=False)
    JMBG_zaposlenog = db.Column(db.String(50), db.ForeignKey("finansijska_sluzba.JMBG_zaposlenog"), nullable=False)
    datum_uplate_skija = db.Column(db.DateTime,default=datetime.now, nullable=False)
    status_uplate_skija = db.Column(db.String(50), nullable=False)

class Rezervacija_skija(db.Model):
    __tablename__ = "rezervacija_skija"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"}
    sifra_rezervacije = db.Column(db.Integer, primary_key=True)
    sifra_klijenta = db.Column(db.Integer, db.ForeignKey("klijenti.sifra_klijenta"), nullable=False)
    datum_od = db.Column(db.Date, nullable=False)
    datum_do = db.Column(db.Date, nullable=False)

class Dostupnost_skija(db.Model):
    __tablename__ = "dostupnost_skija"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"}
    sifra_skija = db.Column(db.String(150), db.ForeignKey("skije.sifra_skija"), primary_key=True)
    datum = db.Column(db.Date, primary_key=True)
    status_skija = db.Column(db.String(50), nullable=False)

class Uplata_rezervacije(db.Model):
    __tablename__ = "uplata_rezervacije"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"}
    sifra_uplate_rezervacije = db.Column(db.Integer, primary_key=True)
    sifra_rezervacije = db.Column(db.Integer, db.ForeignKey("rezervacija_skija.sifra_rezervacije"), nullable=False)
    JMBG_zaposlenog = db.Column(db.String(50), db.ForeignKey("finansijska_sluzba.JMBG_zaposlenog"), nullable=False)
    datum_uplate_rezervacije = db.Column(db.DateTime, default=datetime.now, nullable=False)
    status_uplate_rezervacije = db.Column(db.String(50), nullable=False)

class Stavke_rezervacije(db.Model):
    __tablename__ = "stavke_rezervacije"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"}
    sifra_rezervacije = db.Column(db.Integer, db.ForeignKey("rezervacija_skija.sifra_rezervacije"), primary_key=True)
    sifra_skija = db.Column(db.String(150), db.ForeignKey("skije.sifra_skija"), primary_key=True)
    kolicina = db.Column(db.Integer, nullable=False)

class Poruke(db.Model):
    __tablename__ = "poruke"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"}
    sifra_poruke = db.Column(db.Integer, primary_key=True)
    ime = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    poruka = db.Column(db.Text, nullable=False)


@app.cli.command("init-db")
def init_db():
    db.create_all()
    print("Tabele su spremne.")


@app.cli.command("reset-db")
def reset_db():
    click.confirm("Ovo BRIŠE sve podatke u tabelama. Nastaviti?", abort=True)
    db.drop_all()
    db.create_all()
    print("Tabele su ponovo napravljene.")


@app.cli.command("demo")
def demo():
    """Upisuje probne podatke."""
    if not db.session.get(Skije, "SK1"):
        db.session.add(Skije(sifra_skija="SK1", brend="Atomic", model="Redster", duzina=165,
                             tezina=3.5, nivo_skijasa="srednji", terenski_tip="staza", cena=450,
                             cena_rezervacija_dan=20, radius=14.5, talija=68,
                             kolicina_na_lageru=3, opis="Probne skije", namena="karving"))
    if not db.session.get(Instruktori, "1"):
        db.session.add(Instruktori(JMBG_instruktora="1", ime_instruktora="Petar",
                                   prezime_instruktora="Petrović", datum_rodjenja=date(1990, 1, 1),
                                   telefon_instruktora="060000000", nivo_licence="A",
                                   email_instruktora="petar@example.com",
                                   biografija="Probna biografija", kratka_biografija="Instruktor"))
        db.session.flush()
        for nivo, cena in (("osnovni", 3000), ("srednji", 3500), ("napredni", 4000)):
            db.session.add(Cenovnik(JMBG_instruktora="1", nivo_skijasa=nivo, cena_casa=cena))
    db.session.commit()
    print("Probni podaci su upisani.")


@app.cli.command("pripremi-prijavu")
def pripremi_prijavu():
    """Dodaje kolonu za mejl zaposlenih. Ne briše podatke."""
    try:
        db.session.execute(text("ALTER TABLE finansijska_sluzba ADD COLUMN email_zaposlenog VARCHAR(120) NULL"))
        db.session.commit()
        print("Dodata kolona email_zaposlenog.")
    except OperationalError as greska:
        db.session.rollback()
        if greska.orig.args[0] != 1060:  # 1060 = kolona već postoji
            raise
        print("Kolona email_zaposlenog već postoji.")


SAJT = {
    "naziv": "Bela Staza",
    "adresa": "Kneza Miloša 12, 11000 Beograd",
    "telefon": "+381 11 123 4567",
    "email": "info@belastaza.rs",
    "radno_vreme": ["pon–pet: 09–20h", "subota: 09–17h", "nedelja: 09–17h"],
}
NIVOI = {"pocetni": "Početni", "srednji": "Srednji", "napredni": "Napredni"}
NIVOI_CASA = {
    "osnovni": ("Osnovni nivo", "prvi koraci na snegu – zaustavljanje i osnovno skretanje"),
    "srednji": ("Srednji nivo", "sigurna vožnja po plavim stazama – poboljšanje krivine i ravnoteže"),
    "napredni": ("Napredni nivo", "crne staze i teren van staze – usavršavanje tehnike i brzine"),
}
VREMENA = ["09:00", "10:00", "11:00", "12:00", "13:00", "14:00", "15:00"]
VELICINE = {"do150": (0, 150), "150-160": (150, 160), "160-170": (160, 170), "preko170": (170, 99999)}
CENE = {"do40000": (0, 40000), "40000-70000": (40000, 70000), "preko70000": (70000, 10**9)}
OPCIJE = {
    "velicina": [("sve", "Sve veličine"), ("do150", "do 150 cm"), ("150-160", "150–160 cm"),
                 ("160-170", "160–170 cm"), ("preko170", "preko 170 cm")],
    "nivo": [("sve", "Svi nivoi"), ("pocetni", "Početni"), ("srednji", "Srednji"), ("napredni", "Napredni")],
    "cena": [("sve", "Sve cene"), ("do40000", "do 40.000 RSD"), ("40000-70000", "40.000–70.000 RSD"), ("preko70000", "preko 70.000 RSD")],
}


@app.context_processor
def zajednicko():
    brendovi = [b for (b,) in db.session.query(Skije.brend).distinct().order_by(Skije.brend)]
    return dict(SAJT=SAJT, NIVOI=NIVOI, NIVOI_CASA=NIVOI_CASA, OPCIJE=OPCIJE, BRENDOVI=brendovi)


def podaci_cene(red):
    naziv, opis = NIVOI_CASA[red.nivo_skijasa]
    return {"nivo_kljuc": red.nivo_skijasa, "cena": red.cena_casa,
            "nivo": {"naziv": naziv, "opis": opis, "redosled": list(NIVOI_CASA).index(red.nivo_skijasa)}}

def ski_po_id(id):
    return db.session.get(Skije, id) or abort(404)

def instruktor_po_id(id):
    return db.session.get(Instruktori, id) or abort(404)

def parse_datum(tekst):
    if isinstance(tekst, date):
        return tekst
    try:
        return date.fromisoformat(tekst)
    except (ValueError, TypeError):
        return None


def broj_dana(od, do):
    a, b = parse_datum(od), parse_datum(do)
    return (b - a).days + 1 if a and b and b >= a else 0


@app.template_filter("datum")
def datum_filter(tekst):
    d = parse_datum(tekst)
    return d.strftime("%d.%m.%Y.") if d else ""

def iz_forme(*polja):
    """Uzima samo navedena polja iz forme (ostala se ignorišu) i skida razmake."""
    return {k: request.form.get(k, "").strip() for k in polja}

def novi_klijent(p):
    k = Klijenti(
        ime_klijenta=p["ime"], prezime_klijenta=p["prezime"],
        email_klijenta=p["email"], telefon_klijenta=p["telefon"],
        adresa_klijenta=p.get("adresa"),
        datum_rodjenja=parse_datum(request.form.get("datum_rodjenja", "")))
    db.session.add(k)
    db.session.flush()  # dodeljuje sifra_klijenta
    return k


ZAUZETO = "zauzeto"  # vrednost iz kolone status_skija koja znači da skija nije slobodna


def slobodna(s, od, do):
    """Da li postoji bar jedan slobodan par skija u periodu od-do."""
    blokirana = db.session.scalar(db.select(db.func.count()).select_from(Dostupnost_skija).where(
        Dostupnost_skija.sifra_skija == s.sifra_skija,
        Dostupnost_skija.datum.between(od, do),
        Dostupnost_skija.status_skija == ZAUZETO))
    rezervisano = db.session.scalar(
        db.select(db.func.coalesce(db.func.sum(Stavke_rezervacije.kolicina), 0))
        .join(Rezervacija_skija,
              Rezervacija_skija.sifra_rezervacije == Stavke_rezervacije.sifra_rezervacije)
        .where(Stavke_rezervacije.sifra_skija == s.sifra_skija,
               Rezervacija_skija.datum_od <= do,
               Rezervacija_skija.datum_do >= od))
    return not blokirana and rezervisano < s.kolicina_na_lageru


def citaj_filtere():
    a = request.args
    return {
        "brendovi": a.getlist("brend"),
        "velicina": a.get("velicina", "sve"),
        "nivo": a.get("nivo", "sve"),
        "cena": a.get("cena", "sve"),
        "datum_od": a.get("datum_od", ""),
        "datum_do": a.get("datum_do", ""),
    }


def filtriraj(f):
    upit = Skije.query

    if f["brendovi"]:
        upit = upit.filter(Skije.brend.in_(f["brendovi"]))
    if f["nivo"] != "sve":
        upit = upit.filter(Skije.nivo_skijasa == f["nivo"])
    if f["velicina"] in VELICINE:
        mn, mx = VELICINE[f["velicina"]]
        upit = upit.filter(Skije.duzina.between(mn, mx))
    if f["cena"] in CENE:
        mn, mx = CENE[f["cena"]]
        upit = upit.filter(Skije.cena.between(mn, mx))

    # filter po datumu
    od = parse_datum(f["datum_od"])
    do = parse_datum(f["datum_do"]) or od
    if od:
        if do < od:
            od, do = do, od
        return [s for s in upit if slobodna(s, od, do)]
    return upit.all()

@app.route("/")
def index():
    return render_template("index.html", meni=None)


@app.route("/ponuda")
def ponuda():
    f = citaj_filtere()
    return render_template("ponuda.html", meni="ponuda", f=f, skije=filtriraj(f))


@app.route("/skija/<id>")
def skija(id):
    return render_template("skija.html", meni="ponuda", s=ski_po_id(id))


@app.route("/kupovina/<id>", methods=["GET", "POST"])
def kupovina(id):
    s = ski_po_id(id)
    uspeh, p = False, {}
    if request.method == "POST":
        p = iz_forme("ime", "prezime", "adresa", "telefon", "email")
        p["placanje"] = request.form.get("placanje") or "nije izabran"
        if not all(p.values()):
            flash("Popunite sva polja.")
            return redirect(url_for("kupovina", id=id))
        # zakljucava red da dva kupca ne uzmu poslednji par
        s = db.session.get(Skije, id, with_for_update=True, populate_existing=True)
        if s.kolicina_na_lageru < 1:
            flash("Skije trenutno nisu na lageru.")
            return redirect(url_for("skija", id=id))
        k = novi_klijent(p)
        n = Narudzbine(sifra_klijenta=k.sifra_klijenta, status_narudzbine="nova",
                       nacin_placanja=p["placanje"])
        db.session.add(n)
        db.session.flush()
        db.session.add(Stavke_narudzbine(sifra_narudzbine=n.sifra_narudzbine,
                                         sifra_skija=s.sifra_skija, narucena_kolicina=1))
        s.kolicina_na_lageru -= 1
        db.session.commit()
        uspeh = True
    return render_template("kupovina.html", meni="ponuda", s=s, uspeh=uspeh, p=p)


@app.route("/rezervacija")
def rezervacija():
    f = citaj_filtere()
    a, b = parse_datum(f["datum_od"]), parse_datum(f["datum_do"])
    greska = bool(a and b and b < a)
    dani = broj_dana(f["datum_od"], f["datum_do"])
    return render_template("rezervacija.html", meni="rezervacija", f=f,
                           skije=filtriraj(f), greska=greska, dani=dani)


@app.route("/rezervacija/<id>", methods=["GET", "POST"])
def rezervacija_forma(id):
    s = ski_po_id(id)
    od = request.values.get("datum_od", "")
    do = request.values.get("datum_do", "")
    a, b = parse_datum(od), parse_datum(do)
    if a and b and b < a:
        return redirect(url_for("rezervacija", datum_od=od, datum_do=do))
    dani = broj_dana(od, do)
    uspeh, p = False, {}
    if request.method == "POST":
        p = iz_forme("ime", "prezime", "adresa", "telefon", "email")
        if not dani:
            flash("Izaberite datum od i datum do.")
            return redirect(url_for("rezervacija"))
        if not all(p.values()):
            flash("Popunite sva polja.")
            return redirect(url_for("rezervacija_forma", id=id, datum_od=od, datum_do=do))
        s = db.session.get(Skije, id, with_for_update=True, populate_existing=True)
        if not slobodna(s, a, b):
            flash("Skije su zauzete u izabranom terminu.")
            return redirect(url_for("rezervacija", datum_od=od, datum_do=do))
        k = novi_klijent(p)
        r = Rezervacija_skija(sifra_klijenta=k.sifra_klijenta, datum_od=a, datum_do=b)
        db.session.add(r)
        db.session.flush()
        db.session.add(Stavke_rezervacije(sifra_rezervacije=r.sifra_rezervacije,
                                          sifra_skija=s.sifra_skija, kolicina=1))
        db.session.commit()
        uspeh = True
    return render_template("rezervacija_forma.html", meni="rezervacija", s=s,
                           od=od, do=do, dani=dani, uspeh=uspeh, p=p)


@app.route("/casovi")
def casovi():
    instruktori = db.session.scalars(db.select(Instruktori).order_by(Instruktori.ime_instruktora)).all()
    return render_template("casovi.html", meni="casovi", instruktori=instruktori)


@app.route("/instruktor/<id>")
def instruktor(id):
    return render_template("instruktor.html", meni="casovi", i=instruktor_po_id(id))


def nadji_ili_dodaj_termin(datum, vreme_od):
    """Vraća šifru termina; ako termin ne postoji u tabeli termini, upisuje ga."""
    red = db.session.execute(text("""
        SELECT sifra_termina FROM termini
        WHERE datum_termina = :datum AND vreme_od = :vreme_od
    """), {"datum": datum, "vreme_od": vreme_od}).mappings().first()
    if red:
        return red["sifra_termina"]
    sifra = f"{datum}-{vreme_od}"
    vreme_do = (datetime.strptime(vreme_od, "%H:%M") + timedelta(hours=1)).strftime("%H:%M")
    db.session.execute(text("""
        INSERT INTO termini (sifra_termina, datum_termina, vreme_od, vreme_do)
        VALUES (:sifra, :datum, :vreme_od, :vreme_do)
    """), {"sifra": sifra, "datum": datum, "vreme_od": vreme_od, "vreme_do": vreme_do})
    return sifra


def instruktor_zauzet(jmbg, sifra_termina):
    """Da li instruktor već ima prihvaćen čas u tom terminu."""
    return db.session.execute(text("""
        SELECT sifra_zahteva FROM slanje_zahteva
        WHERE JMBG_instruktora = :jmbg AND sifra_termina = :termin
          AND status_zahteva = 'prihvacen'
    """), {"jmbg": jmbg, "termin": sifra_termina}).mappings().first() is not None


@app.route("/cas/<id>/<nivo>", methods=["GET", "POST"])
def cas_forma(id, nivo):
    i = instruktor_po_id(id)
    if nivo not in NIVOI_CASA:
        abort(404)
    red = db.session.get(Cenovnik, (id, nivo)) or abort(404)
    uspeh, p = False, {}
    if request.method == "POST":
        p = iz_forme("ime", "prezime", "telefon", "email", "napomena", "datum", "vreme")
        datum = parse_datum(p["datum"])
        if not all(p[x] for x in ("ime", "prezime", "telefon", "email")):
            flash("Popunite sva obavezna polja.")
            return redirect(url_for("cas_forma", id=id, nivo=nivo))
        if not datum or datum < date.today() or p["vreme"] not in VREMENA:
            flash("Izaberite ispravan datum i vreme časa.")
            return redirect(url_for("cas_forma", id=id, nivo=nivo))
        termin = nadji_ili_dodaj_termin(datum, p["vreme"])
        if instruktor_zauzet(id, termin):
            flash("Instruktor je zauzet u tom terminu. Izaberite drugi.")
            return redirect(url_for("cas_forma", id=id, nivo=nivo))
        k = novi_klijent(p)
        db.session.add(Slanje_zahteva(sifra_klijenta=k.sifra_klijenta,
                                      JMBG_instruktora=i.JMBG_instruktora, nivo=nivo,
                                      sifra_termina=termin,
                                      napomena=p["napomena"], status_zahteva="na cekanju"))
        db.session.commit()
        uspeh = True
    return render_template("cas_forma.html", meni="casovi", i=i, c=podaci_cene(red), uspeh=uspeh, p=p,
                           VREMENA=VREMENA, danas=date.today().isoformat())


@app.route("/kontakt", methods=["GET", "POST"])
def kontakt():
    poslato = False
    if request.method == "POST":
        p = iz_forme("ime", "email", "poruka")
        if not all(p.values()):
            flash("Popunite sva polja.")
            return redirect(url_for("kontakt"))
        db.session.add(Poruke(**p))
        db.session.commit()
        poslato = True
    return render_template("kontakt.html", meni="kontakt", poslato=poslato)


@app.route("/o-nama")
def o_nama():
    return render_template("o_nama.html", meni="onama")


# ---------- Prijava i stranice za zaposlene ----------

# uloga: (tabela, kolona sa mejlom, kolona sa JMBG-om koji služi kao šifra)
KORISNICI = {
    "instruktor": ("instruktori", "email_instruktora", "JMBG_instruktora"),
    "zaposleni": ("finansijska_sluzba", "email_zaposlenog", "JMBG_zaposlenog"),
}


def nadji_korisnika(uloga, email):
    tabela, kolona, _ = KORISNICI[uloga]
    return db.session.execute(text(f"SELECT * FROM {tabela} WHERE {kolona} = :email"),
                              {"email": email}).mappings().first()


def prijavljen(uloga):
    """Vraća prijavljenog korisnika, ili None ako niko nije prijavljen u toj ulozi."""
    if session.get("uloga") != uloga:
        return None
    return nadji_korisnika(uloga, session["email"])


def sifra_tacna(uloga, korisnik, sifra):
    """Šifra je JMBG korisnika iz baze."""
    return sifra == str(korisnik[KORISNICI[uloga][2]]).strip()


@app.route("/prijava", methods=["GET", "POST"])
def prijava():
    if request.method == "POST":
        uloga = request.form.get("uloga")
        if uloga not in KORISNICI:
            abort(400)
        email = request.form.get("email", "").strip()
        korisnik = nadji_korisnika(uloga, email)
        if korisnik and sifra_tacna(uloga, korisnik, request.form.get("sifra", "").strip()):
            session.clear()
            session["uloga"] = uloga
            session["email"] = email
            return redirect(url_for(f"panel_{uloga}"))
        flash("Pogrešan email ili šifra.")
        return redirect(url_for("prijava"))
    return render_template("prijava.html", meni="onama")


@app.route("/odjava", methods=["POST"])
def odjava():
    session.clear()
    return redirect(url_for("prijava"))


@app.route("/panel/instruktor")
def panel_instruktor():
    ja = prijavljen("instruktor")
    if not ja:
        return redirect(url_for("prijava"))
    upit = text("""
        SELECT z.sifra_zahteva, z.nivo, z.napomena,
               k.ime_klijenta, k.prezime_klijenta, k.telefon_klijenta, k.email_klijenta,
               t.datum_termina, t.vreme_od, t.vreme_do
        FROM slanje_zahteva z
        JOIN klijenti k ON k.sifra_klijenta = z.sifra_klijenta
        LEFT JOIN termini t ON t.sifra_termina = z.sifra_termina
        WHERE z.JMBG_instruktora = :jmbg AND z.status_zahteva = :status
        ORDER BY t.datum_termina IS NULL, t.datum_termina, t.vreme_od
    """)
    jmbg = ja["JMBG_instruktora"]
    zahtevi = db.session.execute(upit, {"jmbg": jmbg, "status": "na cekanju"}).mappings().all()
    casovi = db.session.execute(upit, {"jmbg": jmbg, "status": "prihvacen"}).mappings().all()
    return render_template("panel_instruktor.html", meni=None, ja=ja, zahtevi=zahtevi, casovi=casovi)


@app.route("/panel/instruktor/zahtev/<int:sifra>", methods=["POST"])
def odgovori_na_zahtev(sifra):
    ja = prijavljen("instruktor")
    if not ja:
        return redirect(url_for("prijava"))
    odgovor = request.form.get("odgovor")
    if odgovor not in ("prihvacen", "odbijen"):
        abort(400)
    jmbg = ja["JMBG_instruktora"]
    # instruktor može da odgovori samo na zahtev koji je poslat njemu
    zahtev = db.session.execute(text("""
        SELECT sifra_termina FROM slanje_zahteva
        WHERE sifra_zahteva = :sifra AND JMBG_instruktora = :jmbg AND status_zahteva = 'na cekanju'
    """), {"sifra": sifra, "jmbg": jmbg}).mappings().first()
    if not zahtev:
        abort(404)
    if odgovor == "prihvacen" and instruktor_zauzet(jmbg, zahtev["sifra_termina"]):
        flash("Već imate prihvaćen čas u tom terminu.")
        return redirect(url_for("panel_instruktor"))
    db.session.execute(text("""
        UPDATE slanje_zahteva SET status_zahteva = :odgovor WHERE sifra_zahteva = :sifra
    """), {"odgovor": odgovor, "sifra": sifra})
    db.session.commit()
    return redirect(url_for("panel_instruktor"))


@app.route("/panel/zaposleni")
def panel_zaposleni():
    ja = prijavljen("zaposleni")
    if not ja:
        return redirect(url_for("prijava"))
    kupovine = db.session.execute(text("""
        SELECT n.datum_narudzbine, n.nacin_placanja,
               k.ime_klijenta, k.prezime_klijenta, k.telefon_klijenta, k.email_klijenta,
               s.brend, s.model, st.narucena_kolicina,
               s.cena * st.narucena_kolicina AS iznos,
               EXISTS (SELECT 1 FROM uplate_skija u
                       WHERE u.sifra_narudzbine = n.sifra_narudzbine
                         AND u.status_uplate_skija IN ('placeno', 'plaćeno')) AS placeno
        FROM narudzbine n
        JOIN klijenti k ON k.sifra_klijenta = n.sifra_klijenta
        JOIN stavke_narudzbine st ON st.sifra_narudzbine = n.sifra_narudzbine
        JOIN skije s ON s.sifra_skija = st.sifra_skija
        ORDER BY n.datum_narudzbine DESC
    """)).mappings().all()
    rezervacije = db.session.execute(text("""
        SELECT r.datum_od, r.datum_do,
               k.ime_klijenta, k.prezime_klijenta, k.telefon_klijenta, k.email_klijenta,
               s.brend, s.model, st.kolicina
        FROM rezervacija_skija r
        JOIN klijenti k ON k.sifra_klijenta = r.sifra_klijenta
        JOIN stavke_rezervacije st ON st.sifra_rezervacije = r.sifra_rezervacije
        JOIN skije s ON s.sifra_skija = st.sifra_skija
        ORDER BY r.datum_od DESC
    """)).mappings().all()
    return render_template("panel_zaposleni.html", meni=None, ja=ja,
                           kupovine=kupovine, rezervacije=rezervacije)


if __name__ == "__main__":
    app.run(debug=True)