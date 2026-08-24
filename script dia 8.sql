use sucolandia;

set global max_connections = 6;
 
show variables like 'max_connections';

show status where variable_name = 'Threads_connected';

show processlist;

set global max_connections = 151;

show variables like 'max_connections';
