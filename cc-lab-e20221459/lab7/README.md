# Cloud Lab 7 Submission — API Gateway and DynamoDB

- **Student name: Im Chheangngim**
- **Student ID: e20221459**
- **Learner Lab user name: voclabs/user5619309=IM_CHHEANGNGIM**
- **Date completed: 24/12/2026**

---

## 1. DynamoDB table

![Fruits table](images/01-dynamodb-table.png)

## 2. Table items

![Items in the Fruits table](images/02-dynamodb-items.png)

## 3. REST API resources

![API resources and methods](images/03-api-resources.png)

## 4. GET mapping template

![GET mapping template](images/04-get-mapping-template.png)
![GET mapping template code](images/04-get-mapping-template-1.png)

## 5. POST /fruit

![POST request](images/05-post-request.png)

## 6. GET /fruit/{name}

![GET request](images/06-get-request.png)

## 7. Stage and Invoke URL

![Stage v1](images/07-stage.png)

## Scripts

- [populate_table.py](populate_table.py)
- [get_fruit.py](get_fruit.py)
- [add_fruit.py](add_fruit.py)

---

## Questions

1. `Apple / Red` and `Apple / Green` are two separate items. Why does DynamoDB accept two items with the same `Name`?

   The `Fruits` table uses a composite primary key made of the partition key `Name` and the sort key `Color`. DynamoDB only requires the combination of partition key and sort key to be unique, so two items can share the same `Name` as long as their `Color` values are different.

2. Your API's `GET` method sends a `POST` request to DynamoDB. Explain why.

   The DynamoDB HTTP API is an RPC style API where all actions such as `GetItem` and `PutItem` are sent as `POST` requests with a JSON body specifying the table and key. Even though the client calls the REST API with `GET`, API Gateway translates that integration request into a `POST` call to DynamoDB's `GetItem` action.

3. What does a mapping template do? Use your GET template as the example: where does each value come from?

   A mapping template transforms the incoming API Gateway request into the JSON format expected by DynamoDB using Velocity Template Language. In the GET template, `"Fruits"` is hardcoded as the `TableName`, the `Name` key value comes from the URL path parameter `name` via `$input.params` with `'name'`, and the `Color` key value comes from the query string parameter `color` via `$input.params` with `'color'`.

4. What happened when you called `GET /fruit/Apple` **without** the `color` parameter? Why?

   DynamoDB returned a validation error because the `Color` sort key was sent as an empty string, or API Gateway rejected the request if `color` was marked required. Since `GetItem` requires the complete primary key including both `Name` and `Color`, DynamoDB cannot look up a single item without a valid `Color` value.

5. This API has no server and no Lambda function. Name one advantage and one limit of integrating API Gateway directly with DynamoDB.

   Advantage: Lower latency and reduced cost because there is no compute layer to manage, scale, or pay for.
   Limit: Complex business logic, input validation, or multi step database operations are difficult to implement using only mapping templates.

## Problems and how I solved them (optional)

## AI note (optional)

## Clean up

- [x] `FruitsAPI` deleted.
- [x] `Fruits` table deleted.
