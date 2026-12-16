move(jug(X, Y), jug(4, Y)) :- X < 4.
move(jug(X, Y), jug(X, 3)) :- Y < 3.
move(jug(X, Y), jug(0, Y)) :- X > 0.
move(jug(X, Y), jug(X, 0)) :- Y > 0.
move(jug(X, Y), jug(4, Y1)) :-
    X + Y >= 4, Y > 0,
    Y1 is Y - (4 - X).
move(jug(X, Y), jug(X1, 3)) :-
    X + Y >= 3, X > 0,
    X1 is X - (3 - Y).
move(jug(X, Y), jug(X1, 0)) :-
    X + Y =< 4, Y > 0,
    X1 is X + Y.
move(jug(X, Y), jug(0, Y1)) :-
    X + Y =< 3, X > 0,
    Y1 is X + Y.

goal(jug(2, _)).
goal(jug(_, 2)).

path(State, Visited, Solution) :-
    goal(State),
    reverse(Visited, Solution).

path(State, Visited, Solution) :-
    move(State, Next),
    \+ member(Next, Visited),
    path(Next, [Next|Visited], Solution).

solve(Solution) :-
    Start = jug(0, 0),
    path(Start, [Start], Solution).

run :-
    solve(Solution),
    print_list(Solution).

print_list([]).
print_list([H|T]) :-
    write(H), nl,
    print_list(T).
