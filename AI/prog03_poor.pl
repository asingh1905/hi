happy(X) :- not_poor(X), smart(X).
smart(X) :- reads(X).
not_stupid(X) :- reads(X).
reads(john).
wealthy(john).
exiting_life(X) :- happy(X).
not_poor(X) :- wealthy(X).
