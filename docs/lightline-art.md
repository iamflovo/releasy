# Signal Drift – die Kunst hinter Lightline

**Signal Drift** behandelt ein DJ-Set als Lichtspur durch ein unsichtbares Feld. Jeder Track des Sets wird zu einem eigenen Strom aus Licht, der von links nach rechts durch ein Rauschfeld treibt. Nichts wird gezeichnet, alles wird nachgezeichnet: Hunderte Teilchen folgen den Strömungen, und erst ihre Summe ergibt die Linie, so wie ein Set erst durch die Übergänge zu einem Ganzen wird.

Das Feld ist kein Zufall, sondern Erinnerung an das Set. Die Tonart eines Tracks bestimmt die Farbe seines Stroms (Camelot-Farben), seine Energie bestimmt, wie weit der Strom ausschlägt, und das Tempo der Folge setzt die Dichte der Wirbel. Ruhige Tracks fließen fast gerade, Peak-Tracks reißen das Licht nach oben und unten. Wer das Set kennt, liest in der Grafik seinen Verlauf.

Licht addiert sich. Wo Ströme sich kreuzen, entsteht Helligkeit, wie wenn zwei Tracks im Mix übereinanderlaufen. Die Farbe mischt sich additiv auf tiefem Schwarz, mit wenig Deckkraft pro Strich, damit erst die Wiederholung Kraft bekommt. Die Fläche bleibt zum größten Teil dunkel: Ruhe ist Teil des Signals.

Jede Folge hat einen festen Startwert, abgeleitet aus ihrer Nummer. Lightline 001 sieht immer gleich aus und ist doch nur ein Zustand eines Systems, das jede Woche neu ausschlägt. Dieselbe Nummer erzeugt exakt dasselbe Bild, auf dem Handy, als Spotify-Cover und auf dem Poster.

Die Typografie tritt zurück und dient als Messskala: kleine, weit gesperrte Versalien für Absender und Folge, darunter der Name in kräftiger Schrift. Der Titel ist ein Etikett auf einer Aufnahme, kein Plakat über ihr.

**Die Eklipse:** In jeder Folge steht ein dunkler Kreis mit heller Korona im Bild, an einer anderen Stelle. Die Lichtströme werden von ihm angezogen und laufen um ihn herum, wie Tracks, die sich um den Höhepunkt des Sets drehen. Dazu kommen ein leiser Nebel in den Farben des Sets, Sternenstaub, ein weiches Glühen und feines Korn wie auf Film.

**Versteckter Bezug:** Die Anzahl der Lichtströme ist die Anzahl der Tracks, ihre Reihenfolge von oben nach unten ist die Reihenfolge im Set, und die Neigung jedes Stroms folgt dem Tempo-Unterschied zum nächsten Track, also dem Pitch, den der DJ beim Übergang fährt.

## Parameter

| Parameter | Bedeutung |
| --- | --- |
| seed | aus der Folgennummer, z. B. Lightline 001 |
| streams | Anzahl Tracks im Set |
| particles | Teilchen pro Strom |
| fieldScale | Größe der Wirbel, aus dem mittleren BPM |
| swing | Ausschlag pro Strom, aus der Energie des Tracks |
| alpha | Deckkraft pro Strich |
