# AI Rhino Design
Un piccolo laboratorio per chi usa l’IA nella modellazione di prodotto. Primo esercizio: costruire in Rhino un profilo piano da una lista di vertici generata in chat.

## Prova in Rhino
1. Apri un documento in millimetri.
2. Esegui `RunPythonScript` e scegli `profile.py`.
3. Controlla il profilo con `What` e `Area`. L’esempio è un rettangolo con uno smusso: 5 vertici distinti, curva chiusa, area 2350 mm².

## Prova con un assistente IA
«Disegna il contorno di una piastra da 80 × 30 mm con uno smusso da 10 × 10 mm in alto a destra. Restituisci solo le coppie (x, y) dei vertici in ordine lungo il perimetro, iniziando in basso a sinistra. Il mio script chiude il contorno.»

Confronta le coordinate con POINTS in profile.py. Poi chiedi uno smusso da 15 × 15 mm, aggiorna POINTS e ripeti la misura. L’area attesa diventa 2287,5 mm². Il risultato si può controllare sottraendo al rettangolo l’area del triangolo rimosso.

Lo script usa le unità del documento e crea una nuova curva a ogni esecuzione. Per confrontare le varianti seleziona la singola curva di cui vuoi misurare l’area.
