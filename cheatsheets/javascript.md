# JavaScript Notes

A quick reference for core JavaScript syntax.

## Variables

```js
let x = 10;      // block-scoped, reassignable
const y = 20;    // block-scoped, cannot be reassigned
var z = 30;      // function-scoped (legacy)
```

## Data Types

```js
let number = 42;             // Number
let string = "Hello World";  // String
let boolean = true;          // Boolean
let array = [1, 2, 3];       // Array
let object = {               // Object
    name: "Alice",
    age: 25
};
let undefinedVar;            // Undefined
let nullVar = null;          // Null
```

## Functions

```js
// Function declaration
function greet(name) {
    return "Hello, " + name;
}

// Function expression
const greet2 = function (name) {
    return "Hello, " + name;
};

// Arrow function
const greet3 = (name) => {
    return "Hello, " + name;
};

// Arrow function (concise)
const greet4 = name => "Hello, " + name;
```

## Control Structures

```js
// If / else
if (x > 10) {
    console.log("x is greater than 10");
} else {
    console.log("x is not greater than 10");
}

// Switch
switch (day) {
    case 1:
        console.log("Monday");
        break;
    case 2:
        console.log("Tuesday");
        break;
    default:
        console.log("Other day");
}

// For loop
for (let i = 0; i < 5; i++) {
    console.log(i);
}

// While loop
let i = 0;
while (i < 5) {
    console.log(i);
    i++;
}
```

## Arrays

```js
let fruits = ["Apple", "Banana", "Cherry"];

console.log(fruits[0]);            // Apple
fruits.forEach(fruit => console.log(fruit));
fruits.push("Durian");             // add to end
fruits.pop();                      // remove last element
```

## Objects

```js
let person = {
    firstName: "John",
    lastName: "Doe",
    age: 30,
    fullName: function () {
        return this.firstName + " " + this.lastName;
    }
};

console.log(person.firstName);     // John
console.log(person.fullName());    // John Doe
person.gender = "male";            // add a property
delete person.age;                 // remove a property
```

## Events

```js
document.getElementById("myButton").addEventListener("click", function () {
    alert("Button clicked!");
});
```

## Promises (async code)

```js
let promise = new Promise((resolve, reject) => {
    setTimeout(() => {
        resolve("Success!");
    }, 1000);
});

promise
    .then(result => console.log(result))   // Success!
    .catch(error => console.error(error));
```

## Full example: change text on click

```html
<!DOCTYPE html>
<html>
<head>
    <title>JavaScript Example</title>
    <script>
        function changeText() {
            document.getElementById("myParagraph").innerText = "Text changed!";
        }
    </script>
</head>
<body>
    <p id="myParagraph">Original text</p>
    <button onclick="changeText()">Click me</button>
</body>
</html>
```
