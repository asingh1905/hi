edge(a, b, 10).
edge(b, a, 10).
edge(a, c, 15).
edge(c, a, 15).
edge(a, d, 20).
edge(d, a, 20).
edge(b, c, 35).
edge(c, b, 35).
edge(b, d, 25).
edge(d, b, 25).
edge(c, d, 30).
edge(d, c, 30).

tour_cost([_], 0).
tour_cost([A, B|Rest], Cost) :-
    edge(A, B, W),
    tour_cost([B|Rest], RestCost),
    Cost is W + RestCost.

perm([], []).
perm(List, [H|Perm]) :-
    select_elem(H, List, Rest),
    perm(Rest, Perm).

select_elem(X, [X|T], T).
select_elem(X, [H|T], [H|R]) :-
    select_elem(X, T, R).

tsp_path(Start, Tour, Cost) :-
    perm([b, c, d], Mid),
    append([Start|Mid], [Start], Tour),
    tour_cost(Tour, Cost).

min_tour([(Tour, Cost)], Tour, Cost).
min_tour([(Tour1, Cost1)|Rest], BestTour, BestCost) :-
    min_tour(Rest, Tour2, Cost2),
    (Cost1 =< Cost2 ->
        (BestTour = Tour1, BestCost = Cost1)
    ;
        (BestTour = Tour2, BestCost = Cost2)
    ).

solve(BestTour, BestCost) :-
    findall((Tour, Cost), tsp_path(a, Tour, Cost), Tours),
    min_tour(Tours, BestTour, BestCost).

run :-
    solve(BestTour, BestCost),
    write('Optimal Tour: '), write(BestTour), nl,
    write('Minimum Cost: '), write(BestCost), nl.
