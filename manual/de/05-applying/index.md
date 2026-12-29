# Änderungen schreiben

Nur **Apply** schreibt nach NetBox, und nur das, was angehakt ist.

1. [Probelauf und Schreiben](01-dry-run-and-apply.md): erst ausprobieren, dann nach einer Bestätigung schreiben.
2. [Reihenfolge und Absicherung](02-write-order-and-safeguards.md): was während eines Laufs geschieht und warum manche Zeilen übersprungen werden.
3. [Schreibverlauf](03-write-history.md): jeder Lauf mit seinen Ergebnissen.

Ein guter Ablauf für das erste Mal:

1. Entfernen Sie den Haken bei allem, wobei Sie unsicher sind (**Select none** je Liste).
2. Starten Sie einen **Probelauf** und lesen Sie die Ergebnisse.
3. Schreiben Sie einen kleinen Teil, zum Beispiel die Netzwerke, und klicken Sie dann auf **Refresh**.
4. Machen Sie mit Interfaces, Geräten und dem Rest weiter. Nach jeder Aktualisierung zeigen die geschriebenen Zeilen *In sync*, und ein zweites Schreiben schreibt nichts.
