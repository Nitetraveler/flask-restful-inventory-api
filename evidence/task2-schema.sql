CREATE TABLE items (
	id INTEGER NOT NULL, 
	name VARCHAR(80) NOT NULL, 
	category VARCHAR(40) NOT NULL, 
	quantity INTEGER NOT NULL, 
	location VARCHAR(80) NOT NULL, 
	created_at DATETIME NOT NULL, 
	PRIMARY KEY (id), 
	UNIQUE (name)
);
