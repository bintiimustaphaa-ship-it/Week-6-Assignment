-- Question 1: INNER JOIN – Employees and Offices
-- Retrieves employee details matched with their corresponding office records
SELECT 
    e.firstName,
    e.lastName,
    e.email,
    e.officeCode
FROM employees AS e
INNER JOIN offices AS o
    ON e.officeCode = o.officeCode;


-- Question 2: LEFT JOIN – Products and Product Lines
-- Retrieves all products and their product line details, even if a product line match were missing
SELECT 
    p.productName,
    p.productVendor,
    p.productLine
FROM products AS p
LEFT JOIN productlines AS pl
    ON p.productLine = pl.productLine;


-- Question 3: RIGHT JOIN – Customers and Orders
-- Retrieves order details for the first 10 orders using a RIGHT JOIN from customers to orders
SELECT 
    o.orderDate,
    o.shippedDate,
    o.status,
    o.customerNumber
FROM customers AS c
RIGHT JOIN orders AS o
    ON c.customerNumber = o.customerNumber
ORDER BY o.orderNumber ASC
LIMIT 10;