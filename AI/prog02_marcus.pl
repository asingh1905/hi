man(marcus).
pompean(marcus).
roman(X) :- pompean(X).
ruler(caeser).
loyal(X, Y) :- person(X), ruler(Y), \+ assassinate(X, Y).
assassinate(marcus, caeser).
person(X) :- man(X).
hate(X, caeser) :- roman(X), \+ loyal(X, caeser).
