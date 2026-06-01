# K-Means

Project initialization.


To read SQLite database, do the next steps:

** SQLite Viewer

Method 1: Using the "SQLite Viewer" Extension (Easiest & Fastest)This extension allows you to open any .db file just by clicking on it, displaying tables in a clean, spreadsheet-like grid.Install the Extension:Click on the Extensions icon on the left sidebar (or press Ctrl+Shift+X / Cmd+Shift+X).Search for "SQLite Viewer" (by Florian Klampfer).Click Install.Open your Database:Go to your VS Code File Explorer.Find your mi_base_de_datos.db file.Click it. It will automatically open in a new tab showing your tables and rows.


** Method 2: 

Using the "SQLite" Extension (For Running SQL Queries)If you want to write custom SELECT statements or modify data using SQL queries, this extension is better.Install the Extension:Search for "SQLite" (by alexcvth) in the Extensions marketplace and install it.Query your Database:Press Ctrl+Shift+P (or Cmd+Shift+P on Mac) to open the Command Palette.Type and select: SQLite: Open Database.Choose your .db file from the list.Look at the bottom left of your VS Code sidebar; a new section called "SQLITE EXPLORER" will appear. You can expand it to see your tables.To run a query, create a new file named query.sql, write SELECT * FROM usuarios;, right-click the code, and select "Run Query".Let   