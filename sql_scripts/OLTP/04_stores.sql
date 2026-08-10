create table stores(
store_id int auto_increment primary key ,
store_name varchar (50) not null, 
city varchar(100) not null ,
state varchar(100) not null,
manager_name varchar(100) not null,
opening_date  date not null
)