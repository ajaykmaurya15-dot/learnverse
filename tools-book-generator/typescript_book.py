P = []
def page(title, version, concept, flow, code, output, out_type="terminal", run=True,
         level=None, refs=None):
    P.append(dict(title=title, version=version, concept=concept, flow=flow,
                  code=code.strip("\n"), output=output.strip("\n"), outputType=out_type,
                  language="typescript", _run=run,
                  level=level, refs=refs or []))

page("Hello, TypeScript!", "TypeScript 7",
 "TypeScript is JavaScript with types. The compiler (tsc) checks your types, then turns the file into plain JavaScript that Node or a browser runs.",
 ["hello.ts", "tsc checks types", "hello.js", "node runs it"],
 """
const message: string = "Hello, World!";
console.log(message);
console.log("Welcome to TypeScript 🔷");
""", """
$ tsc hello.ts && node hello.js
Hello, World!
Welcome to TypeScript 🔷
""",
 level='basic', refs=[
  {"title": 'TypeScript for the New Programmer', "url": 'https://www.typescriptlang.org/docs/handbook/typescript-from-scratch.html'},
  {"title": 'Handbook: The Basics', "url": 'https://www.typescriptlang.org/docs/handbook/2/basic-types.html'}])

page("Basic Types", "TypeScript",
 "Add a type after a colon, or let TypeScript infer it from the value. Once a variable has a type, it keeps it.",
 ["let x = 5", "inferred: number", "x = 'hi' → ✗ error"],
 """
let name: string = "Ajay";
let age: number = 21;
let isStudent: boolean = true;
let city = "Mumbai";            // inferred as string, no annotation needed

let anything: any = 5;          // any switches type checking off
anything = "now a string";

let input: unknown = "hello";   // unknown is the safe version of any
if (typeof input === "string") {
  console.log(input.toUpperCase());   // OK only after checking the type
}

console.log(name, age, isStudent, city);
console.log(typeof age, typeof anything);
""", """
HELLO
Ajay 21 true Mumbai
number string
""",
 level='basic', refs=[
  {"title": 'Handbook: Everyday Types', "url": 'https://www.typescriptlang.org/docs/handbook/2/everyday-types.html'}])

page("Errors Before Running", "TypeScript",
 "The big win: mistakes are caught when you compile, not when a user clicks a button. tsc stops and points at the exact line.",
 ["your code", "tsc type check", "✗ error + line number", "fix → run"],
 """
let age: number = 21;
age = "twenty-one";

function double(n: number) {
  return n * 2;
}
double("4");

const user = { name: "Neha" };
console.log(user.nmae);
""", """
$ tsc main.ts
main.ts(2,1): error TS2322: Type 'string' is not assignable to type 'number'.
main.ts(7,8): error TS2345: Argument of type 'string' is not assignable to parameter of type 'number'.
main.ts(10,18): error TS2339: Property 'nmae' does not exist on type '{ name: string; }'.
""",
 level='basic', refs=[
  {"title": 'Handbook: The Basics', "url": 'https://www.typescriptlang.org/docs/handbook/2/basic-types.html'},
  {"title": 'TypeScript in 5 Minutes', "url": 'https://www.typescriptlang.org/docs/handbook/typescript-in-5-minutes.html'}])

page("Arrays & Tuples", "TypeScript",
 "An array holds many values of one type (string[]). A tuple is a fixed-length array where each position has its own type.",
 ["string[]", "[string, number]", "position 0 → string", "position 1 → number"],
 """
const langs: string[] = ["Java", "SQL"];
langs.push("TypeScript");
const scores: Array<number> = [88, 92, 79];

const student: [string, number] = ["Ravi", 88];   // tuple
const [who, marks] = student;                      // destructuring

console.log(langs);
console.log(Math.max(...scores));
console.log(`${who} scored ${marks}`);

const lengths = langs.map(l => l.length);   // inferred as number[]
console.log(lengths);
""", """
[ 'Java', 'SQL', 'TypeScript' ]
92
Ravi scored 88
[ 4, 3, 10 ]
""",
 level='basic', refs=[
  {"title": 'Handbook: Everyday Types', "url": 'https://www.typescriptlang.org/docs/handbook/2/everyday-types.html'},
  {"title": 'Handbook: Object Types (tuples)', "url": 'https://www.typescriptlang.org/docs/handbook/2/objects.html'}])

page("Objects & Interfaces", "TypeScript",
 "An interface describes the shape of an object: which properties it has and their types. ? marks a property optional, readonly stops changes.",
 ["interface User", "{ id, name, email? }", "object must match"],
 """
interface User {
  readonly id: number;
  name: string;
  email?: string;           // optional
}

const ajay: User = { id: 1, name: "Ajay" };
const neha: User = { id: 2, name: "Neha", email: "neha@mail.com" };

function describe(user: User): string {
  return `#${user.id} ${user.name} <${user.email ?? "no email"}>`;
}

console.log(describe(ajay));
console.log(describe(neha));
// ajay.id = 5;   ✗ error: Cannot assign to 'id' because it is a read-only property

interface Admin extends User {
  permissions: string[];
}
const boss: Admin = { id: 3, name: "Sara", permissions: ["delete"] };
console.log(boss.name, boss.permissions);
""", """
#1 Ajay <no email>
#2 Neha <neha@mail.com>
Sara [ 'delete' ]
""",
 level='basic', refs=[
  {"title": 'Handbook: Object Types', "url": 'https://www.typescriptlang.org/docs/handbook/2/objects.html'},
  {"title": 'Handbook: Everyday Types', "url": 'https://www.typescriptlang.org/docs/handbook/2/everyday-types.html'}])

page("Functions", "TypeScript",
 "Type each parameter and (optionally) the return value. Parameters can be optional or have defaults, and a function's type can be written down too.",
 ["(a: number, b: number)", "body", ": number result"],
 """
function add(a: number, b: number): number {
  return a + b;
}

function greet(name: string, greeting = "Hello", title?: string): string {
  return `${greeting}, ${title ? title + " " : ""}${name}!`;
}

const square = (n: number): number => n * n;

function sum(...nums: number[]): number {
  return nums.reduce((total, n) => total + n, 0);
}

type MathOp = (x: number, y: number) => number;   // a function type
const multiply: MathOp = (x, y) => x * y;          // x, y inferred

console.log(add(2, 3));
console.log(greet("Ajay"));
console.log(greet("Neha", "Hi", "Dr."));
console.log(square(7), sum(1, 2, 3, 4), multiply(6, 7));
""", """
5
Hello, Ajay!
Hi, Dr. Neha!
49 10 42
""",
 level='basic', refs=[
  {"title": 'Handbook: More on Functions', "url": 'https://www.typescriptlang.org/docs/handbook/2/functions.html'}])

page("Union Types & Narrowing", "TypeScript",
 "A union (string | number) means 'one of these'. Checks like typeof, in or Array.isArray narrow it, and inside the if TypeScript knows the exact type.",
 ["string | number", "typeof check", "string branch", "number branch"],
 """
function format(value: string | number): string {
  if (typeof value === "string") {
    return value.toUpperCase();        // here value is a string
  }
  return value.toFixed(2);             // here value is a number
}

function total(input: number | number[]): number {
  return Array.isArray(input) ? input.reduce((a, b) => a + b, 0) : input;
}

interface Fish { swim(): string }
interface Bird { fly(): string }

function move(pet: Fish | Bird): string {
  return "swim" in pet ? pet.swim() : pet.fly();
}

console.log(format("hello"), format(3.14159));
console.log(total(5), total([1, 2, 3]));
console.log(move({ fly: () => "Flying 🐦" }));
""", """
HELLO 3.14
5 6
Flying 🐦
""",
 level='basic', refs=[
  {"title": 'Handbook: Everyday Types', "url": 'https://www.typescriptlang.org/docs/handbook/2/everyday-types.html'},
  {"title": 'Handbook: Narrowing', "url": 'https://www.typescriptlang.org/docs/handbook/2/narrowing.html'}])

page("Literal Types & Type Aliases", "TypeScript",
 "A type can be an exact value, like \"dark\". Combine literals into a union to allow only a fixed set of values, and name any type with the type keyword.",
 ['"light" | "dark"', "type Theme", "only those values allowed"],
 """
type Theme = "light" | "dark";
type Size = "S" | "M" | "L";
type Point = { x: number; y: number };
type ID = string | number;

function setTheme(theme: Theme) {
  console.log(`Theme set to ${theme}`);
}

setTheme("dark");
// setTheme("blue");   ✗ error: '"blue"' is not assignable to parameter of type 'Theme'

const sizes: Size[] = ["S", "L"];
const origin: Point = { x: 0, y: 0 };
const ids: ID[] = [101, "A-7"];

console.log(sizes, origin, ids);
""", """
Theme set to dark
[ 'S', 'L' ] { x: 0, y: 0 } [ 101, 'A-7' ]
""",
 level='basic', refs=[
  {"title": 'Handbook: Everyday Types', "url": 'https://www.typescriptlang.org/docs/handbook/2/everyday-types.html'}])

page("Enums", "TypeScript",
 "An enum gives friendly names to a set of related constants. Numeric enums count up from 0; string enums store readable text.",
 ["enum Direction", "Up = 0, Down = 1, …", "Direction.Up"],
 """
enum Direction {
  Up,
  Down,
  Left,
  Right,
}

enum Status {
  Active = "ACTIVE",
  Blocked = "BLOCKED",
}

console.log(Direction.Up, Direction.Right);
console.log(Direction[2]);              // reverse lookup: number → name
console.log(Status.Active);

function canLogin(status: Status): boolean {
  return status === Status.Active;
}
console.log(canLogin(Status.Blocked));
""", """
0 3
Left
ACTIVE
false
""",
 level='basic', refs=[
  {"title": 'Handbook: Enums', "url": 'https://www.typescriptlang.org/docs/handbook/enums.html'}])

page("Classes", "TypeScript",
 "Classes get typed fields plus access modifiers: public, private and protected. A parameter property declares and sets a field in one go.",
 ["class Account", "private balance", "deposit() / withdraw()", "safe state"],
 """
interface Shape {
  area(): number;
}

class Circle implements Shape {
  constructor(private readonly radius: number) {}   // parameter property

  area(): number {
    return Math.round(Math.PI * this.radius ** 2);
  }
}

class Account {
  private balance = 0;
  static bankName = "LearnBank";

  constructor(public owner: string) {}

  deposit(amount: number): this {
    this.balance += amount;
    return this;
  }

  get summary(): string {
    return `${this.owner}: ₹${this.balance} at ${Account.bankName}`;
  }
}

const acc = new Account("Ajay").deposit(500).deposit(250);
console.log(acc.summary);
console.log(new Circle(3).area());
// acc.balance = 1000000;   ✗ error: Property 'balance' is private and only accessible within class 'Account'
""", """
Ajay: ₹750 at LearnBank
28
""",
 level='basic', refs=[
  {"title": 'Handbook: Classes', "url": 'https://www.typescriptlang.org/docs/handbook/2/classes.html'}])

page("Generics", "TypeScript",
 "Generics are type parameters: write a function or class once with <T>, and it works for any type while keeping full type safety.",
 ["first<T>", "string[] in", "T = string", "string out"],
 """
function first<T>(items: T[]): T | undefined {
  return items[0];
}

function pair<K, V>(key: K, value: V): [K, V] {
  return [key, value];
}

class Box<T> {
  constructor(private value: T) {}
  map<R>(fn: (v: T) => R): Box<R> {
    return new Box(fn(this.value));
  }
  get(): T {
    return this.value;
  }
}

function longest<T extends { length: number }>(a: T, b: T): T {
  return a.length >= b.length ? a : b;          // T must have .length
}

const lang = first(["TypeScript", "Go"]);       // type: string | undefined
console.log(lang?.toUpperCase());
console.log(pair("age", 21));
console.log(new Box(5).map(n => n * 10).map(n => `#${n}`).get());
console.log(longest("hi", "hello"), longest([1, 2, 3], [4]));
""", """
TYPESCRIPT
[ 'age', 21 ]
#50
hello [ 1, 2, 3 ]
""",
 level='basic', refs=[
  {"title": 'Handbook: Generics', "url": 'https://www.typescriptlang.org/docs/handbook/2/generics.html'}])

page("strictNullChecks", "TypeScript 2.0 (2016)",
 "With strict null checks, null and undefined are no longer allowed everywhere. A value that might be missing must say so in its type, and you must check it before use.",
 ["string | null", "check if (x)", "safe to use"],
 """
// tsconfig: "strict": true  (turns on strictNullChecks)

function findUser(id: number): string | null {
  const users: Record<number, string> = { 1: "Ajay", 2: "Neha" };
  return users[id] ?? null;
}

const user = findUser(3);
// console.log(user.length);   ✗ error: 'user' is possibly 'null'

if (user !== null) {
  console.log(user.length);      // safe: narrowed to string
} else {
  console.log("No user with id 3");
}

const found = findUser(1);
console.log(found!.toUpperCase());   // ! = "trust me, it's not null"

let nickname: string | undefined;
console.log(nickname === undefined ? "no nickname yet" : nickname);
""", """
No user with id 3
AJAY
no nickname yet
""",
 level='advanced', refs=[
  {"title": 'Handbook: Everyday Types', "url": 'https://www.typescriptlang.org/docs/handbook/2/everyday-types.html'},
  {"title": 'tsconfig: strictNullChecks', "url": 'https://www.typescriptlang.org/tsconfig#strictNullChecks'},
  {"title": 'TypeScript 2.0 release notes', "url": 'https://www.typescriptlang.org/docs/handbook/release-notes/typescript-2-0.html'}])

page("keyof & Mapped Types", "TypeScript 2.1 (2016)",
 "keyof turns an object type into a union of its key names. A mapped type loops over those keys to build a new type, which is how Partial and Readonly work.",
 ["User", "keyof → 'name' | 'age'", "[K in keyof T]", "new type"],
 """
interface User {
  name: string;
  age: number;
}

type UserKey = keyof User;                     // "name" | "age"

function getProp<T, K extends keyof T>(obj: T, key: K): T[K] {
  return obj[key];
}

type MyPartial<T> = { [K in keyof T]?: T[K] };          // every key optional
type Getters<T> = { [K in keyof T]: () => T[K] };       // every key a function

const draft: MyPartial<User> = { name: "Ravi" };         // age can be left out
const getters: Getters<User> = { name: () => "Sara", age: () => 24 };
const frozen: Readonly<User> = { name: "Neha", age: 22 };  // built in
const key: UserKey = "age";

const ajay: User = { name: "Ajay", age: 21 };
console.log(getProp(ajay, "name"), getProp(ajay, key));
console.log(draft, getters.name(), getters.age(), frozen.age);
""", """
Ajay 21
{ name: 'Ravi' } Sara 24 22
""",
 level='advanced', refs=[
  {"title": 'Handbook: Keyof Type Operator', "url": 'https://www.typescriptlang.org/docs/handbook/2/keyof-types.html'},
  {"title": 'Handbook: Mapped Types', "url": 'https://www.typescriptlang.org/docs/handbook/2/mapped-types.html'}])

page("Conditional Types & infer", "TypeScript 2.8 (2018)",
 "A conditional type picks a type with a test: T extends X ? A : B. Inside it, infer captures part of a type, like the element of an array or a function's return type.",
 ["T extends string?", "yes → A", "no → B", "infer R grabs a part"],
 """
type IsString<T> = T extends string ? "yes" : "no";
type ElementOf<T> = T extends (infer E)[] ? E : never;
type Unwrap<T> = T extends Promise<infer V> ? V : T;

const a: IsString<"hi"> = "yes";
const b: IsString<42> = "no";
const c: ElementOf<number[]> = 7;            // number
const d: Unwrap<Promise<string>> = "done";   // string

function makeUser() {
  return { name: "Ajay", level: 3 };
}
type UserData = ReturnType<typeof makeUser>; // built-in, uses infer

const saved: UserData = { name: "Neha", level: 5 };
type NonNull = NonNullable<string | null | undefined>;   // string
const nn: NonNull = "never null";

console.log(a, b, c, d);
console.log(saved, nn);
""", """
yes no 7 done
{ name: 'Neha', level: 5 } never null
""",
 level='expert', refs=[
  {"title": 'Handbook: Conditional Types', "url": 'https://www.typescriptlang.org/docs/handbook/2/conditional-types.html'},
  {"title": 'TypeScript 2.8 release notes', "url": 'https://www.typescriptlang.org/docs/handbook/release-notes/typescript-2-8.html'}])

page("Optional Chaining & ??", "TypeScript 3.7 (2019)",
 "?. stops and returns undefined if the value on its left is null or undefined, instead of crashing. ?? gives a fallback only for null or undefined, not for 0 or an empty string.",
 ["user?.address?.city", "missing? → undefined", "?? 'Unknown'"],
 """
interface Address { city?: string }
interface User {
  name: string;
  address?: Address;
  score?: number;
  greet?: () => string;
}

const ajay: User = { name: "Ajay", address: { city: "Pune" }, score: 0 };
const neha: User = { name: "Neha", greet: () => "Hi, I'm Neha" };

console.log(ajay.address?.city);
console.log(neha.address?.city);
console.log(neha.address?.city ?? "Unknown city");

console.log(ajay.score || 100);   // || replaces 0 too (bug!)
console.log(ajay.score ?? 100);   // ?? keeps 0

console.log(neha.greet?.());      // call only if it exists
console.log(ajay.greet?.());
""", """
Pune
undefined
Unknown city
100
0
Hi, I'm Neha
undefined
""",
 level='advanced', refs=[
  {"title": 'TypeScript 3.7 release notes', "url": 'https://www.typescriptlang.org/docs/handbook/release-notes/typescript-3-7.html'}])

# ---- part 2 (2026-12-05, run 2) ----
BASICS2_START = len(P)

page("Utility Types", "TypeScript",
 "TypeScript ships ready-made type helpers. Partial, Required, Pick, Omit and Record build new types from ones you already have, so you never copy-paste a type.",
 ["User", "Pick / Omit / Partial", "new type, no copy-paste"],
 """
interface User {
  id: number;
  name: string;
  email: string;
  password: string;
}

type PublicUser = Omit<User, "password">;            // everything except password
type LoginForm = Pick<User, "email" | "password">;   // only these two
type UserUpdate = Partial<Omit<User, "id">>;         // all optional, no id
type Roles = Record<"admin" | "student", string[]>;  // fixed keys → value type

const profile: PublicUser = { id: 1, name: "Ajay", email: "ajay@mail.com" };
const login: LoginForm = { email: "neha@mail.com", password: "s3cret" };
const patch: UserUpdate = { name: "Ajay K" };
const roles: Roles = { admin: ["Sara"], student: ["Ajay", "Neha"] };

function update(user: User, changes: UserUpdate): User {
  return { ...user, ...changes };
}

const full: User = { ...profile, password: "x" };
console.log(update(full, patch).name);
console.log(Object.keys(profile), Object.keys(login));
console.log(roles.student.length, "students");
""", """
Ajay K
[ 'id', 'name', 'email' ] [ 'email', 'password' ]
2 students
""",
 level='advanced', refs=[
  {"title": 'Reference: Utility Types', "url": 'https://www.typescriptlang.org/docs/handbook/utility-types.html'}])

page("Discriminated Unions & never", "TypeScript",
 "Give every member of a union a shared 'kind' field. A switch on it narrows to the exact shape, and assigning to never makes the compiler warn you if a case is forgotten.",
 ["Shape = Circle | Square", "switch (s.kind)", "each case knows its shape", "default: never"],
 """
type Circle = { kind: "circle"; radius: number };
type Square = { kind: "square"; side: number };
type Rect = { kind: "rect"; w: number; h: number };
type Shape = Circle | Square | Rect;

function area(s: Shape): number {
  switch (s.kind) {
    case "circle":
      return Math.round(Math.PI * s.radius ** 2);   // s is Circle here
    case "square":
      return s.side ** 2;                           // s is Square here
    case "rect":
      return s.w * s.h;
    default:
      const check: never = s;   // add a new shape and forget a case → error here
      return check;
  }
}

const shapes: Shape[] = [
  { kind: "circle", radius: 2 },
  { kind: "square", side: 3 },
  { kind: "rect", w: 2, h: 5 },
];
for (const s of shapes) console.log(s.kind.padEnd(6), area(s));
""", """
circle 13
square 9
rect   10
""",
 level='advanced', refs=[
  {"title": 'Handbook: Narrowing', "url": 'https://www.typescriptlang.org/docs/handbook/2/narrowing.html'}])
BASICS2_END = len(P)

page("Variadic & Labeled Tuples", "TypeScript 4.0 (2020)",
 "Tuple types can now spread other tuples (...T), so you can type functions that add or remove items. Positions can also have labels that show up in your editor.",
 ["[...A, ...B]", "joined tuple type", "labels: [name: string, age: number]"],
 """
type Person = [name: string, age: number];          // labeled tuple
type WithCity = [...Person, city: string];          // spread another tuple

function concat<A extends unknown[], B extends unknown[]>(a: [...A], b: [...B]): [...A, ...B] {
  return [...a, ...b];
}

function tail<T extends unknown[]>(arr: readonly [unknown, ...T]): T {
  const [, ...rest] = arr;
  return rest as T;
}

const ajay: Person = ["Ajay", 21];
const full: WithCity = [...ajay, "Pune"];
const mixed = concat([1, "two"], [true]);           // type: [number, string, boolean]
const rest = tail(["skip", 10, "keep"] as const);   // type: [10, "keep"]

console.log(full);
console.log(mixed, mixed.length);
console.log(rest);
""", """
[ 'Ajay', 21, 'Pune' ]
[ 1, 'two', true ] 3
[ 10, 'keep' ]
""",
 level='advanced', refs=[
  {"title": 'Handbook: Object Types (tuples)', "url": 'https://www.typescriptlang.org/docs/handbook/2/objects.html'},
  {"title": 'TypeScript 4.0 release notes', "url": 'https://www.typescriptlang.org/docs/handbook/release-notes/typescript-4-0.html'}])

page("Template Literal Types", "TypeScript 4.1 (2020)",
 "Backtick strings work at the type level too. Combine string unions into every possible pattern, and change case with Uppercase or Capitalize.",
 ["'sm' | 'lg'", "`btn-${Size}`", "'btn-sm' | 'btn-lg'"],
 """
type Size = "sm" | "lg";
type Color = "red" | "blue";
type ButtonClass = `btn-${Size}-${Color}`;    // 4 combinations
type EventName<T extends string> = `on${Capitalize<T>}`;
type Shout = Uppercase<"hello">;               // "HELLO"

const cls: ButtonClass = "btn-lg-blue";
// const bad: ButtonClass = "btn-md-red";   ✗ error: not one of the 4 combinations
const handler: EventName<"click"> = "onClick";
const loud: Shout = "HELLO";

type Getters<T> = { [K in keyof T & string as `get${Capitalize<K>}`]: () => T[K] };
type User = { name: string; age: number };

const user: Getters<User> = {
  getName: () => "Neha",
  getAge: () => 22,
};

console.log(cls, handler, loud);
console.log(user.getName(), user.getAge());
""", """
btn-lg-blue onClick HELLO
Neha 22
""",
 level='advanced', refs=[
  {"title": 'Handbook: Template Literal Types', "url": 'https://www.typescriptlang.org/docs/handbook/2/template-literal-types.html'},
  {"title": 'TypeScript 4.1 release notes', "url": 'https://www.typescriptlang.org/docs/handbook/release-notes/typescript-4-1.html'}])

page("The satisfies Operator", "TypeScript 4.9 (2022)",
 "satisfies checks that a value matches a type without widening it. You get the safety check and still keep the exact, narrow type of each property.",
 ["value", "satisfies Type", "checked ✓", "keeps exact types"],
 """
type Colors = Record<string, string | [number, number, number]>;

const withAnnotation: Colors = {
  red: [255, 0, 0],
  green: "#00ff00",
};
// withAnnotation.green.toUpperCase();   ✗ error: might be a tuple, type was widened

const palette = {
  red: [255, 0, 0],
  green: "#00ff00",
} satisfies Colors;                        // still checked against Colors

console.log(palette.green.toUpperCase());  // TS knows green is a string
console.log(palette.red.map(v => v / 255)); // ...and red is a number tuple

// const bad = { blue: true } satisfies Colors;   ✗ error: boolean is not allowed

type Route = { path: string; auth?: boolean };
const routes = {
  home: { path: "/" },
  admin: { path: "/admin", auth: true },
} satisfies Record<string, Route>;
console.log(Object.keys(routes), routes.admin.auth);
""", """
#00FF00
[ 1, 0, 0 ]
[ 'home', 'admin' ] true
""",
 level='advanced', refs=[
  {"title": 'TypeScript 4.9 release notes', "url": 'https://www.typescriptlang.org/docs/handbook/release-notes/typescript-4-9.html'}])

page("Decorators", "TypeScript 5.0 (2023)",
 "Decorators are functions you attach with @ to wrap a class or method, adding logging, timing or checks without touching its body. 5.0 supports the official JavaScript decorators, with no flag needed.",
 ["@log", "wraps method", "runs before/after", "original method"],
 """
function log<This, Args extends unknown[], R>(
  method: (this: This, ...args: Args) => R,
  context: ClassMethodDecoratorContext<This, (this: This, ...args: Args) => R>,
) {
  const name = String(context.name);
  return function (this: This, ...args: Args): R {
    console.log(`→ ${name}(${args.join(", ")})`);
    const result = method.call(this, ...args);
    console.log(`← ${name} returned ${result}`);
    return result;
  };
}

class Calculator {
  @log
  add(a: number, b: number): number {
    return a + b;
  }

  @log
  square(n: number): number {
    return n * n;
  }
}

const calc = new Calculator();
calc.add(2, 3);
calc.square(4);
""", """
→ add(2, 3)
← add returned 5
→ square(4)
← square returned 16
""",
 level='advanced', refs=[
  {"title": 'TypeScript 5.0 release notes', "url": 'https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-0.html'}])

page("const Type Parameters", "TypeScript 5.0 (2023)",
 "Add const before a type parameter and TypeScript infers the most exact type, such as a readonly tuple of literal values, without the caller writing 'as const'.",
 ["['a', 'b']", "<const T>", "readonly ['a', 'b']", "not just string[]"],
 """
function routesLoose<T extends readonly string[]>(paths: T): T {
  return paths;
}

function routes<const T extends readonly string[]>(paths: T): T {
  return paths;
}

const loose = routesLoose(["/home", "/about"]);   // type: string[]
const exact = routes(["/home", "/about"]);        // type: readonly ["/home", "/about"]

type Path = (typeof exact)[number];              // "/home" | "/about"

function go(path: Path) {
  console.log("Navigating to", path);
}

go("/about");
// go("/contact");   ✗ error: '"/contact"' is not assignable to parameter of type '"/about" | "/home"'
console.log(loose.length, exact.length);
""", """
Navigating to /about
2 2
""",
 level='expert', refs=[
  {"title": 'Handbook: Generics', "url": 'https://www.typescriptlang.org/docs/handbook/2/generics.html'},
  {"title": 'TypeScript 5.0 release notes', "url": 'https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-0.html'}])

page("using: Automatic Cleanup", "TypeScript 5.2 (2023)",
 "Declare a resource with using and its [Symbol.dispose]() method runs automatically when the block ends, even if an error is thrown. No more forgotten close() calls.",
 ["using file = open()", "work with file", "block ends", "dispose() runs automatically"],
 """
// tsconfig: "lib": ["esnext"]  (adds Disposable and Symbol.dispose)
class TempFile implements Disposable {
  constructor(public name: string) {
    console.log(`📄 open ${name}`);
  }
  write(text: string) {
    console.log(`✏️  ${this.name}: ${text}`);
  }
  [Symbol.dispose]() {
    console.log(`🗑️  closed ${this.name}`);
  }
}

function save() {
  using a = new TempFile("a.txt");
  using b = new TempFile("b.txt");
  a.write("hello");
  b.write("world");
  console.log("save() finished");
}   // b is disposed first, then a (reverse order)

save();

try {
  using c = new TempFile("c.txt");
  throw new Error("disk full");
} catch (e) {
  console.log("caught:", (e as Error).message);   // c was still closed
}
""", """
📄 open a.txt
📄 open b.txt
✏️  a.txt: hello
✏️  b.txt: world
save() finished
🗑️  closed b.txt
🗑️  closed a.txt
📄 open c.txt
🗑️  closed c.txt
caught: disk full
""",
 level='expert', refs=[
  {"title": 'TypeScript 5.2 release notes', "url": 'https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-2.html'}])

page("NoInfer", "TypeScript 5.4 (2024)",
 "NoInfer<T> tells TypeScript: don't use this argument to guess T. The type is then decided by the other arguments, and this one only gets checked against it.",
 ["colors: T[]", "fallback: NoInfer<T>", "T from colors only", "fallback checked"],
 """
function pickLoose<T extends string>(options: T[], fallback: T): T {
  return options[0] ?? fallback;
}

function pick<T extends string>(options: T[], fallback: NoInfer<T>): T {
  return options[0] ?? fallback;
}

// Without NoInfer, "purple" quietly widens T to "red" | "blue" | "purple"
console.log(pickLoose(["red", "blue"], "purple"));

console.log(pick(["red", "blue"], "blue"));
// pick(["red", "blue"], "purple");
//   ✗ error: '"purple"' is not assignable to parameter of type '"blue" | "red"'

const chosen = pick(["green", "blue"], "green");   // type: "green" | "blue"
console.log(chosen);
""", """
red
red
green
""",
 level='expert', refs=[
  {"title": 'TypeScript 5.4 release notes', "url": 'https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-4.html'}])

page("Inferred Type Predicates", "TypeScript 5.5 (2024)",
 "When a function returns a type check, TypeScript now works out that it is a type guard by itself. filter(x => x !== undefined) finally gives you a clean array type.",
 ["(string | undefined)[]", ".filter(x => x !== undefined)", "string[] ✓"],
 """
const names = ["Ajay", undefined, "Neha", undefined, "Ravi"];

const real = names.filter(n => n !== undefined);   // 5.5+: type is string[]
console.log(real.map(n => n.toUpperCase()));         // no "possibly undefined" error

function isNumber(x: unknown) {                       // inferred: x is number
  return typeof x === "number";
}

const mixed: unknown[] = [1, "two", 3, null, 4.5];
const nums = mixed.filter(isNumber);                  // number[]
console.log(nums.reduce((a, b) => a + b, 0));

interface Pet { name: string; vaccinated?: boolean }
const pets: Pet[] = [{ name: "Tom", vaccinated: true }, { name: "Max" }];
console.log(pets.filter(p => p.vaccinated).map(p => p.name));
""", """
[ 'AJAY', 'NEHA', 'RAVI' ]
8.5
[ 'Tom' ]
""",
 level='expert', refs=[
  {"title": 'Handbook: Narrowing', "url": 'https://www.typescriptlang.org/docs/handbook/2/narrowing.html'},
  {"title": 'TypeScript 5.5 release notes', "url": 'https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-5.html'}])

page("Run .ts Directly in Node", "TypeScript 5.8 (2025)",
 "Node.js can now run .ts files by just deleting the types. The --erasableSyntaxOnly flag (5.8) makes tsc reject features that can't simply be erased, like enums, so your code stays Node-ready.",
 ["main.ts", "node strips the types", "plain JS runs", "tsc --noEmit for checking"],
 """
// tsconfig: "erasableSyntaxOnly": true, "noEmit": true
// (tsc only checks types, Node runs the file itself)

type Level = "beginner" | "pro";            // ✓ erased: types disappear

interface Learner {
  name: string;
  level: Level;
}

const learners: Learner[] = [
  { name: "Ajay", level: "pro" },
  { name: "Neha", level: "beginner" },
];

function badge(l: Learner): string {
  return l.level === "pro" ? "🏆" : "🌱";
}

for (const l of learners) console.log(badge(l), l.name);

// enum Level { Beginner, Pro }
//   ✗ error TS1294: This syntax is not allowed when 'erasableSyntaxOnly' is enabled.
//   use a union of string literals instead (like above)
""", """
$ node main.ts
🏆 Ajay
🌱 Neha
""",
 level='advanced', refs=[
  {"title": 'TypeScript 5.8 release notes', "url": 'https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-8.html'}])

page("TypeScript 6.0: Strict by Default", "TypeScript 6.0 (2026)",
 "6.0 is the bridge to the native compiler. Safer settings are now the defaults: strict is on, module is esnext, target is the latest ES version and types is []. Old options like target es5 and baseUrl are deprecated.",
 ["tsc main.ts", "strict: true (default)", "implicit any → error", "add the type → ✓"],
 """
// No tsconfig, no flags: since 6.0 this is checked in strict mode.
// New defaults: "strict": true, "module": "esnext",
//               "target": "es2025", "types": [], "rootDir": "."

function greet(name) {
  return "Hello, " + name;
}

let total: number;
console.log(total);

const scores = { ajay: 90 };
console.log(greet("Ajay"), scores["neha"].toFixed(1));
""", """
$ tsc main.ts
main.ts(5,16): error TS7006: Parameter 'name' implicitly has an 'any' type.
main.ts(10,13): error TS2454: Variable 'total' is used before being assigned.
main.ts(13,28): error TS7053: Element implicitly has an 'any' type because expression of type '"neha"' can't be used to index type '{ ajay: number; }'.
  Property 'neha' does not exist on type '{ ajay: number; }'.
""",
 level='expert', refs=[
  {"title": 'TypeScript 6.0 release notes', "url": 'https://www.typescriptlang.org/docs/handbook/release-notes/typescript-6-0.html'}])

page("TypeScript 7: The Native Compiler", "TypeScript 7.0 (2026)",
 "TypeScript 7 rewrote the compiler in Go. Same language, same tsc command, but full builds are about 8 to 12 times faster, and type checking runs on several threads (--checkers).",
 ["npm i -D typescript", "tsc (native Go)", "4 checkers in parallel", "~10× faster builds"],
 """
// Your code doesn't change: TypeScript 7 is the same language,
// compiled by a new native (Go) tsc. Full builds: ~8-12x faster.
//   vscode codebase: 125.7s (TS 6) → 10.6s (TS 7)

type Book = { title: string; pages: number; done: boolean };

const shelf: Book[] = [
  { title: "Java", pages: 30, done: true },
  { title: "Python", pages: 28, done: true },
  { title: "TypeScript", pages: 28, done: true },
];

const finished = shelf.filter(b => b.done);
const totalPages = finished.reduce((sum, b) => sum + b.pages, 0);

console.log(`${finished.length} notebooks, ${totalPages} pages`);
console.log("You finished the TypeScript notebook! 🎓");
""", """
$ tsc -v
Version 7.0.2
$ tsc --checkers 8 main.ts && node main.js
3 notebooks, 86 pages
You finished the TypeScript notebook! 🎓
""",
 level='expert', refs=[
  {"title": 'Announcing TypeScript 7.0', "url": 'https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/'},
  {"title": 'TypeScript 6.0 release notes', "url": 'https://www.typescriptlang.org/docs/handbook/release-notes/typescript-6-0.html'}])

# move the two new basics pages so they come right after "Generics"
_basics = P[BASICS2_START:BASICS2_END]
del P[BASICS2_START:BASICS2_END]
_gen = next(i for i, p in enumerate(P) if p["title"] == "Generics") + 1
P[_gen:_gen] = _basics

# order pages basic -> advanced -> expert (stable: keeps order inside a level)
LEVELS = ("basic", "advanced", "expert")
P.sort(key=lambda p: LEVELS.index(p["level"]))

BOOK = dict(slug="typescript", title="TypeScript Notebook", subtitle="From basics to TypeScript 7",
            color="#3178c6", accent="#9cdcfe", icon="🔷", language="typescript", sortOrder=6, pages=P)
