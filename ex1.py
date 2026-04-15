waiting system for the players 
each player have 4 moves 
after playr send the moves 
it will not execute immediately and 
needs to wait the players 
when all players seected the moves then the round will start 


make a round submittion 
once player will click moves then system wait 
when players players are done the condition is done 

if submitted players == connected player 
return a message and make the moves 



how many players ?
what is the architectural logic  would be ? 
where does all players  are ? the positions 
-- updates the moves 
   -- you select 4 moves then it wait for the players to choose then moves 
** according with m search this architectural logic is called "game state" 

----------------------------------------------------------------------------
in the front it will show the game 
send actions when 4 moves chosen and wait for all players to be done
receives updates for the new position 
------------------------------------------------------------------------------

how will they communicate ? 
players will chose 4 moves 
when all players have chosen 4 moves then the system will send the moves via websocket 
the server will update for the new postion 


