# Der Prozess, den du zu haben glaubst, und der, den du wirklich hast

> Dein Prozess hat ein Diagramm und Dutzende Varianten. Mit Process Mining siehst du sie alle und damit das Geld, das in Nacharbeit und vor allem im Warten verloren geht. Ein Beispiel aus der Luftfahrt-Instandhaltung und was die KI beiträgt.

- URL: https://luisarevalo.es/de/blog/process-mining/
- Idioma / Language: Deutsch
- Autor / Author: Luis Arévalo
- Fecha / Date: 2026-12-05

5. Dezember 2026 · 6 Min. Lesezeit

Dein Prozess hat ein Diagramm. In deinen Systemen hat er Dutzende Varianten, manchmal Hunderte.

Das habe ich in fast jedem Unternehmen gesehen, in dem ich gearbeitet habe. Das offizielle Verfahren zeigt einen sauberen Weg aus fünf oder sechs Schritten. Dann schaust du dir an, wie die letzten paar Tausend Fälle tatsächlich bearbeitet wurden, und es zeigt sich etwas anderes: Schritte, die sich wiederholen, Freigaben, die zurückgehen, Fälle, die tagelang liegen bleiben, weil sie auf jemanden oder etwas warten. Und fast immer gilt dieselbe Regel: Die meisten Fälle folgen einer Handvoll Wege, und der Rest, eine Minderheit, verursacht einen großen Teil der Kosten.

![Zwei Diagramme nebeneinander. Links der offizielle Prozess: Eingang, Befundung, Reparatur, Prüfung und Freigabe in einer geraden Linie. Rechts der tatsächliche Prozess mit denselben Schritten, verbunden durch viele Pfeile: Schleifen von der Prüfung zurück zur Reparatur, wiederholte Befundungen und tagelanges Warten auf Teile und Freigaben.](https://luisarevalo.es/img/process-mining-de.png)

_Der Weg, den wir zeichnen, und der Weg, den wir leben. Das Teure liegt selten in den Schritten, sondern dazwischen._

## Was Process Mining ist, in zwei Sätzen

Jedes System im Unternehmen (das ERP, das Instandhaltungssystem, der Einkauf) hinterlässt eine Spur: welcher Fall, welche Tätigkeit und wann. Process Mining nimmt diese Spur und rekonstruiert, wie der Prozess wirklich abläuft, mit all seinen Varianten, statt wie wir glauben, dass er abläuft.

Es ist wie der Flugschreiber eines Flugzeugs, nur für einen Prozess: Er sagt dir nicht, was passieren sollte, sondern was passiert ist.

## Wo der Wert verloren geht

Wenn du alle Varianten zusammen siehst, taucht das verlorene Geld an zwei Stellen auf.

### 1. Änderungen

Nacharbeitsschleifen, Aufträge, die nach der Freigabe geändert werden, Aufgaben, die dreimal neu zugewiesen werden, eine Befundung, die wiederholt werden muss, weil eine Angabe fehlte. Jeder Schritt zurück kostet jemanden Stunden und verlängert außerdem den ganzen Fall.

### 2. Wartezeiten

Das überrascht am meisten. Wenn du die Zeit, in der wirklich jemand an einem Fall arbeitet, mit der Gesamtdauer bis zum Abschluss vergleichst, ist der Unterschied meist riesig. In vielen Prozessen, die ich analysiert habe, war die echte Arbeit nur ein kleiner Bruchteil der Gesamtzeit. Der Rest war Warten: ein Teil, das nicht kommt, eine fehlende Unterschrift, ein Fall im Postfach von jemandem, der im Urlaub ist.

Wir optimieren meist die Schritte, weil dort Menschen arbeiten. Aber das Geld versickert zwischen den Schritten, wo niemand hinschaut.

## Ein Beispiel aus der Instandhaltung

Nehmen wir eine Werkstatt, die Flugzeugkomponenten repariert (die Zahlen sind ein Beispiel, nicht aus einer echten Werkstatt). Sie bekommt rund 2.000 Aufträge im Jahr. Der offizielle Weg ist einfach: Eingang, Befundung, Reparatur, Prüfung und Freigabe.

Wenn man den Prozess aus den Daten rekonstruiert, tauchen unter anderem diese Varianten auf:

- **Der Idealweg:** 60 % der Aufträge, im Schnitt etwa 12 Tage.
- **„Warten auf Teile“:** 18 % bleiben vor der Reparatur liegen, im Schnitt 9 Tage länger.
- **„Prüfung nicht bestanden“:** 7 % fallen durch die Prüfung, gehen zurück in die Reparatur und werden erneut geprüft. Rund 6 Technikerstunden und 5 Kalendertage mehr.

Keine dieser Varianten steht im Verfahren. Alle stehen in den Daten.

## Einen Euro-Betrag daranschreiben

Hier hört Process Mining auf, ein hübsches Bild zu sein, und wird für die Geschäftsführung interessant. Die Rechnung ist einfach:

**Anzahl der Fälle der Variante × zusätzliche Zeit × Kosten dieser Zeit**

Mit dem Beispiel von oben:

- **Nacharbeit:** 140 Aufträge × 6 Stunden × 80 € pro Stunde ≈ 67.000 € im Jahr.
- **Warten auf Teile:** 360 Aufträge × 9 Tage = über 3.200 Tage, an denen Komponenten stillstehen. Wenn jeder Tag, an dem eine Komponente fehlt, 150 € kostet (für Reserveteile, Leasing oder Vertragsstrafen), sind das rund 490.000 € im Jahr.

Die Nacharbeit sieht jeder, und sie wird meist zuerst angegangen. Das Warten, das auf niemandes Aufgabenliste steht, kostet siebenmal so viel. Und wenn die wartende Komponente diejenige ist, die ein Flugzeug am Boden hält, schießt die Zahl in die Höhe.

Deshalb ist es so wertvoll, alle Varianten zu kennen: Du siehst, wo das Geld liegt, bevor du entscheidest, wo du die Arbeit hineinsteckst.

## Wo die KI ins Spiel kommt

Process Mining ist nicht neu. Neu ist, was wir tun können, sobald wir den echten Prozess sehen:

- **Erklären, warum jede Variante entsteht.** Die KI kann die Varianten mit Teiletyp, Lieferant, Schicht oder Kunde abgleichen und dir sagen, was die Fälle gemeinsam haben, die vom Weg abkommen.
- **Lesen, was im Protokoll nicht steht.** Das System weiß, dass ein Auftrag neun Tage lag, aber der Grund steht meist in einem Freitext-Kommentar. Darüber habe ich in [KI in der Instandhaltung: Die Antwort steht schon da](https://luisarevalo.es/de/blog/ia-mro/) geschrieben: Die Information ist da, nur hatte niemand Zeit, sie zu lesen.
- **Warnen, bevor es passiert.** Mit der Historie der Varianten kann ein Modell vorhersagen, welcher offene Auftrag wahrscheinlich bei „Warten auf Teile“ landet, und den nächsten Schritt vorschlagen: das Ersatzteil heute bestellen, nicht in einer Woche.

Und ein Hinweis: Auch die Einsparungen einer Verbesserung muss man sauber messen. Wenn du eine Wartezeit beseitigst und die Durchlaufzeit sinkt, prüf, ob sie nicht aus einem anderen Grund gesunken ist. Darüber habe ich in [Weißt du wirklich, was dir die KI gebracht hat?](https://luisarevalo.es/de/blog/medir-impacto/) geschrieben.

## Wohin das meiner Meinung nach führt

Ich glaube, in zwei oder drei Jahren wird Process Mining kein einmaliges Projekt von ein paar Monaten mehr sein, sondern etwas Fortlaufendes, wie ein Überwachungssystem: Der Prozess beobachtet sich selbst, und die KI meldet sich, wenn ein Fall vom Weg abzukommen beginnt, nicht erst drei Monate später in einem Bericht.

Und noch etwas. Je mehr Arbeit KI-Agenten übernehmen, desto mehr Spuren hinterlassen auch sie. Process Mining wird einer der besten Wege sein, herauszufinden, was unsere Agenten wirklich tun, welchen Wegen sie folgen und wo sie hängen bleiben. Wir werden Agenten so prüfen, wie wir heute Prozesse prüfen.

Mein Rat ist einfach: Optimier nicht den Prozess, den du gezeichnet hast, sondern den, den du lebst.

Eine Frage an dich: Weißt du, wie viele Varianten der wichtigste Prozess deines Teams hat und wie viel Zeit jeder Fall mit Warten verbringt?
