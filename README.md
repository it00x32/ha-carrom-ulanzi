<p align="center">
  <img src="logo.png" alt="Carrom Ulanzi Display" width="200">
</p>

<h1 align="center">Carrom Ulanzi Display</h1>

<p align="center">
  Home Assistant Integration — Spielstände von Carrom und Scheiß Paris auf dem Ulanzi/Awtrix Pixel-Display
</p>

<p align="center">
  <a href="https://github.com/it00x32/ha-carrom-ulanzi/releases"><img src="https://img.shields.io/github/v/release/it00x32/ha-carrom-ulanzi?style=flat-square" alt="Release"></a>
  <a href="https://github.com/hacs/integration"><img src="https://img.shields.io/badge/HACS-Custom-orange?style=flat-square" alt="HACS"></a>
  <a href="https://github.com/it00x32/ha-carrom-ulanzi/blob/main/LICENSE"><img src="https://img.shields.io/github/license/it00x32/ha-carrom-ulanzi?style=flat-square" alt="License"></a>
</p>

---

## Features

- **Zwei Spiele**: Carrom und [Scheiß Paris](https://github.com/zauberflo/scheiss-paris), automatisch an den Daten erkannt
- **Lauftext** mit aktuellen Spielerständen auf dem Awtrix-Display
- **Farbig**: Führender grün, Spieler mit den wenigsten Punkten konfigurierbar, übrige weiß, Rundeninfo orange
- **Regenbogen-Modus** optional aktivierbar
- **Gewinner-Benachrichtigung** als Awtrix-Notification bei Spielende
- **Pause-Erkennung**: Bei Spielpause erscheint ein konfigurierbarer Text auf dem Display (Standard: „Rauchpause“, in den HA-Optionen änderbar)
- **Lifetime**: App verschwindet nach 120s ohne Update vom Display
- Alle Einstellungen (URL, Farben, Geschwindigkeit, Icon) in der HA-Oberfläche konfigurierbar

## Voraussetzungen

- Home Assistant **2024.1.0+**
- **MQTT-Integration** in HA eingerichtet und verbunden
- **Awtrix 3** Firmware (≥ 0.90) auf dem Ulanzi-Display, per MQTT verbunden
- Live-URL von Carrom oder Scheiß Paris

---

## Installation über HACS

### 1. Repository zu HACS hinzufügen

1. In Home Assistant: **HACS** → **Integrationen** öffnen
2. Oben rechts auf die **drei Punkte** (⋮) klicken → **Benutzerdefinierte Repositories**
3. Im Dialog eintragen:
   - **Repository:** `https://github.com/it00x32/ha-carrom-ulanzi`
   - **Kategorie:** `Integration`
4. **Hinzufügen** klicken

### 2. Integration installieren

1. In HACS → Integrationen nach **"Carrom Ulanzi Display"** suchen
2. **Herunterladen** klicken und die gewünschte Version wählen
3. **Home Assistant neu starten**

### 3. Integration einrichten

1. **Einstellungen** → **Geräte & Dienste** → **Integration hinzufügen**
2. Nach **"Carrom Ulanzi Display"** suchen und auswählen
3. Folgende Felder ausfüllen:

| Feld | Beschreibung |
|------|-------------|
| **Live-URL oder Tischcode** | Carrom-Standard: `https://carrom-scorekeeper-default-rtdb.europe-west1.firebasedatabase.app/live_api.json` |
| **Awtrix MQTT-Prefix** | Der MQTT-Topic-Prefix deines Awtrix-Geräts (z.B. `awtrix_a1b2c3`) |
| **Abfrageintervall** | Wie oft die Daten abgefragt werden (Standard: 30s) |

### Scheiß Paris anzeigen

Einen weiteren Eintrag über **Integration hinzufügen** anlegen und als URL eintragen:

- **Tisch ohne Passwort:** der Tischcode genügt (z. B. `jass-wolfurt-7`)
- **Tisch mit Passwort:** die ganze Adresse aus der App (Tisch → „Live-API für Anzeigen“). Sie ändert sich mit jedem Passwortwechsel.

Carrom und Scheiß Paris können gleichzeitig auf demselben Display laufen.

---

## Manuelle Installation

1. Den Ordner `custom_components/carrom_ulanzi/` in dein HA-Verzeichnis `config/custom_components/` kopieren
2. Home Assistant neu starten
3. Integration wie oben beschrieben einrichten

---

## Optionen

Nach der Einrichtung unter **Einstellungen** → **Geräte & Dienste** → **Carrom Ulanzi Display** → **Konfigurieren**:

| Option | Standard | Beschreibung |
|--------|----------|--------------|
| Live-URL oder Tischcode | `…/live_api.json` | Datenquelle (änderbar) |
| MQTT-Prefix | `awtrix` | Topic-Prefix des Awtrix-Geräts |
| App-Name | `carrom` / `scheissparis` | Name der Custom App auf dem Display |
| Abfrageintervall | 30s | Polling-Frequenz (5–3600s) |
| Scrollgeschwindigkeit | 100% | Awtrix Scroll-Speed |
| Anzeigedauer | 15s | Wie lange die App pro Zyklus angezeigt wird |
| Textfarbe | `FFFFFF` | Hex-Farbe für normale Spieler |
| Farbe Führender | `00FF00` | Hex-Farbe für den führenden Spieler |
| Farbe letzter Spieler | `888888` | Hex für Spieler mit den wenigsten Punkten (bei Punktgleichstand aller: wie Führender) |
| Farbe Runde | `FFAA00` | Hex-Farbe für die Rundenanzeige |
| Regenbogen | Aus | Regenbogen-Textfarben statt Einzelfarben |
| Icon | *(leer)* | Awtrix-Icon-Name oder -ID |
| Text bei Spielpause | `Rauchpause` | Lauftext auf dem Display, solange `is_paused` true ist |

Bei Scheiß Paris kommen Text und Farben fertig aus der App. Die Farboptionen und der Pausentext gelten dort nicht, Regenbogen, Icon und Scrollgeschwindigkeit schon. Die Anzeigedauer richtet sich nach der Textlänge (einmal durchlaufen).

## Entities

| Entity | Typ | Beschreibung |
|--------|-----|-------------|
| `sensor.carrom_display_status` | Sensor | OK / Pausiert / Fehler / Warte auf Daten; bei Scheiß Paris OK / Beendet / Keine Partie / Fehler |
| `sensor.carrom_letztes_update` | Sensor | Timestamp des letzten Daten-Updates |

Der Status-Sensor hat zusätzliche Attribute: `game_id`, `rounds_played`, `target`, `mode`, `source_url`. Bei Scheiß Paris: `game_id`, `round`, `text`, `players`, `winner`, `loser`, `source_url`.

---

## Display-Ausgabe

Beispiel mit Live-Daten:

```
Thomas: 60 | Flo: 77 | Thömse: 29  (Runde 11)
```

- **Flo: 77** → grün (Führender)
- **Thomas: 60** → weiß (Mitte)
- **Thömse: 29** → konfigurierbare „letzter Spieler“-Farbe (wenigste Punkte)
- **(Runde 11)** → orange

Bei Spielende erscheint eine Notification:

```
Flo gewinnt mit 77 Punkten!
```

### Scheiß Paris

```
R7 Anna +2  Dora +1  Ben 0  Chris -3
```

Striche sind grün, Säcke rot. Bei Spielende erscheint eine Notification, das Ergebnis bleibt noch 10 Minuten stehen. Ohne laufende Partie, oder wenn sich 6 Stunden nichts getan hat, verschwindet die App vom Display.

## Datenformat

Das Format von Scheiß Paris steht in [dessen README](https://github.com/zauberflo/scheiss-paris#3-live-api-für-anzeigen-ulanzi--awtrix). Für Carrom muss die URL ein JSON-Objekt in diesem Format liefern:

```json
{
  "game_id": "C-9180",
  "is_paused": false,
  "last_update": 1774379963845,
  "mode": 3,
  "names": ["Thomas", "Flo", "Thömse"],
  "rounds_played": 11,
  "scores": [60, 77, 29],
  "target": "77"
}
```

---

## Versionierung

Die Version wird in `manifest.json` gepflegt. Bei einem neuen Release:

```bash
git tag v1.0.1
git push origin v1.0.1
```

Die GitHub Action erstellt automatisch ein Release mit der korrekten Versionsnummer und einem HACS-kompatiblen ZIP.

## Lizenz

MIT
