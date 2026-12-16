move_pair(1, 0).
move_pair(2, 0).
move_pair(0, 1).
move_pair(0, 2).
move_pair(1, 1).

valid(state(M, C, _)) :-
    M >= 0, M =< 3,
    C >= 0, C =< 3,
    MR is 3 - M,
    CR is 3 - C,
    (M =:= 0 ; M >= C),
    (MR =:= 0 ; MR >= CR).

move(state(M, C, left), state(M2, C2, right)) :-
    move_pair(DM, DC),
    M2 is M - DM,
    C2 is C - DC,
    valid(state(M2, C2, right)).

move(state(M, C, right), state(M2, C2, left)) :-
    move_pair(DM, DC),
    M2 is M + DM,
    C2 is C + DC,
    valid(state(M2, C2, left)).

path(Goal, Goal, Visited, Solution) :-
    reverse(Visited, Solution).

path(State, Goal, Visited, Solution) :-
    move(State, Next),
    \+ member(Next, Visited),
    path(Next, Goal, [Next|Visited], Solution).

solve(Solution) :-
    Start = state(3, 3, left),
    Goal = state(0, 0, right),
    path(Start, Goal, [Start], Solution).

run :-
    solve(Solution),
    print_list(Solution).

print_list([]).
print_list([H|T]) :-
    write(H), nl,
    print_list(T).
