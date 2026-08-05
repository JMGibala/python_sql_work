-- I loaded these into my postgres and just used a public schema hence why the schema is not defined

-- Question 1
-- Print out all baseball players and their teams, sorted by name

select 
    name, 
    team
from players 
    order by name;

-- Question 2
-- For each order, list the total amount

select 
    order_items.order_id, 
    sum(order_items.quantity * cards.price) as total_amount
from order_items 
left join cards 
    on cards.id = order_items.card_id 
group by 1 order by 1 ;


-- Question 3
-- In addition to showing the total amount, show the customer name, and order by total amount descending

select 
    order_items.order_id, 
    customers.name,
    sum(order_items.quantity * cards.price) as total_amount
from order_items 
left join cards 
    on cards.id = order_items.card_id 
left join orders 
    on orders.id = order_items.order_id 
left join customers 
    on customers.id = orders.customer_id 
group by 1,2 order by 3 desc ;


-- Question 4
-- For each player, also print out the number of card products we have for them

select 
    players.name as player_name,
    players.team as player_team, 
    count(distinct cards.id) as num_cards
from players 
left join cards 
    on players.id = cards.player_id 
group by 1,2 order by 1 ;


