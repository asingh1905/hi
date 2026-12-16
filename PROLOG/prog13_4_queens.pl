queens(N, Queens) :-
    range(1, N, Rows),
    perm(Rows, Queens),
    safe(Queens).

range(I, N, []) :-
    I > N, !.
range(I, N, [I|Rest]) :-
    I =< N,
    I1 is I + 1,
    range(I1, N, Rest).

perm([], []).
perm(List, [H|Perm]) :-
    select_elem(H, List, Rest),
    perm(Rest, Perm).

select_elem(X, [X|T], T).
select_elem(X, [H|T], [H|R]) :-
    select_elem(X, T, R).

safe([]).
safe([Q|Others]) :-
    safe(Others),
    no_attack(Q, Others, 1).

no_attack(_, [], _).
no_attack(Q, [Q1|Others], Dist) :-
    Q1 - Q =\= Dist,
    Q - Q1 =\= Dist,
    Dist1 is Dist + 1,
    no_attack(Q, Others, Dist1).

solve(Queens) :-
    queens(4, Queens).

run :-
    solve(Queens),
    write(Queens), nl.
