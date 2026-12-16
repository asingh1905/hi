likes(john, X) :- food(X).
food(apple).
food(chicken).
food(X) :- eat(Y, X), isnt_killed(Y).
isnt_killed(X) :- is_alive(X).
is_alive(bill).
eat(bill, peanuts).
eat(sue, X) :- eat(bill, X).
