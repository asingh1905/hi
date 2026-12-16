pos(atdoor).
pos(atwindow).
pos(middle).

move(state(middle, onbox, middle, hasnot),
     grasp,
     state(middle, onbox, middle, has)).

move(state(P, onfloor, P, H),
     climb,
     state(P, onbox, P, H)).

move(state(P1, onfloor, P1, H),
     push(P1, P2),
     state(P2, onfloor, P2, H)) :-
    pos(P2),
    P1 \= P2.

move(state(P1, onfloor, B, H),
     walk(P1, P2),
     state(P2, onfloor, B, H)) :-
    pos(P2),
    P1 \= P2.

canget(state(_, _, _, has), _, []).
canget(State1, Visited, [Action|Rest]) :-
    move(State1, Action, State2),
    \+ member(State2, Visited),
    canget(State2, [State2|Visited], Rest).

solve(Actions) :-
    Start = state(atdoor, onfloor, atwindow, hasnot),
    canget(Start, [Start], Actions).

run :-
    solve(Actions),
    print_list(Actions).

print_list([]).
print_list([H|T]) :-
    write(H), nl,
    print_list(T).
