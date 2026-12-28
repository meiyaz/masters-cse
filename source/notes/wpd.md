@unit INTRODUCTION
@topic Web essentials: clients, servers and communication
The **Internet** is a worldwide network of computers that use the TCP/IP protocols. The **World Wide Web (WWW)** is one service on it: documents joined by links, read with a browser. E-mail and file transfer are other services.

**Client and server.** The **browser** (Chrome, Edge, Firefox) is the client. It asks. The **web server** (Apache, Nginx, IIS, Tomcat) answers with a page.

```mermaid
sequenceDiagram
  participant B as Browser
  participant D as DNS server
  participant W as Web server
  B->>D: where is www.vmkvec.ac.in?
  D-->>B: IP address
  B->>W: open a TCP connection (and TLS)
  B->>W: GET /index.html
  W-->>B: 200 OK + HTML
  B->>W: GET style.css, logo.png
  W-->>B: files
  Note over B: draw the page
```

**URL.** The address of a resource.

```text
https://www.example.com:443/shop/item.html?id=5#price
scheme   host           port path           query fragment
```

- **Scheme**: which protocol.
- **Host**: which computer. **DNS** turns it into an IP address.
- **Port**: which program there. 80 for HTTP and 443 for HTTPS if not written.
- **Path**, **query** (data for the server), **fragment** (a place in the page, not sent to the server).

**What a browser does.** Changes the URL to a request, reads the reply, reads the HTML and CSS, runs the JavaScript, draws the page, keeps a cache and cookies.

**What a web server does.** Waits for connections, maps the URL to a file or a program, checks permission, sends the reply, writes a log. It serves many clients at once with threads or events. **Virtual hosting**: many sites on one server, told apart by the Host header.

**Static and dynamic pages.** Static: the same file for all. Dynamic: made by a program at that moment, such as your exam result.

**Exam tip.** Draw the browser, DNS and server steps, label the parts of a URL, and list the tasks of browser and server.

@topic HTTP: request and response messages
**HTTP (Hypertext Transfer Protocol)** is the language between browser and server. It is **request-response** and **stateless**: the server does not remember earlier requests.

**Request message.**

```text
POST /login HTTP/1.1            <- start line: method, path, version
Host: www.example.com           <- headers
User-Agent: Chrome/140
Content-Type: application/x-www-form-urlencoded
Content-Length: 22
                                <- empty line
user=ravi&pwd=abc12345          <- body
```

**Response message.**

```text
HTTP/1.1 200 OK                 <- status line
Date: Mon, 28 Dec 2026 10:00:00 GMT
Content-Type: text/html; charset=UTF-8
Content-Length: 1256

<!DOCTYPE html> ...
```

**Methods.**

| Method | Use |
|---|---|
| GET | read a resource; data goes in the URL |
| POST | send data to be processed; data goes in the body |
| PUT | store or replace a resource |
| DELETE | remove it |
| HEAD | like GET, but headers only |
| OPTIONS | which methods are allowed? |

**GET and POST compared.**

| Point | GET | POST |
|---|---|---|
| Data seen in the URL | yes | no |
| Can be bookmarked, cached | yes | no |
| Size | limited by URL length | large |
| Changes data on the server | should not | yes |
| Use | search | login, payment |

**Status codes.**

| Class | Meaning | Examples |
|---|---|---|
| 1xx | information | 100 Continue |
| 2xx | success | 200 OK, 201 Created |
| 3xx | go elsewhere | 301 Moved Permanently, 304 Not Modified |
| 4xx | client's mistake | 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found |
| 5xx | server's mistake | 500 Internal Server Error, 503 Service Unavailable |

**Useful headers.** *Accept* (types the browser can take), *Referer*, *Cookie* and *Set-Cookie*, *Last-Modified* and *If-Modified-Since* (for the cache), *Location* (new address).

**Versions.** 1.0: one connection per file. 1.1: keeps the connection open. 2: many files together on one connection. 3: runs over QUIC on UDP.

**Exam tip.** Write one request and one response with labels, compare GET with POST, and give the five status classes.

@topic Markup languages and XHTML
A **markup language** adds **tags** to text to say what each part is.

- **SGML**: the parent, a language to define markup languages.
- **HTML**: fixed tags for web pages.
- **XML**: you make your own tags, for data.
- **XHTML**: HTML written with the strict rules of XML.
- **HTML5**: today's standard, with new tags such as header, nav, article, video, canvas.

```dot
rankdir=LR; s[label="SGML"];h[label="HTML 4"];x[label="XML"];xh[label="XHTML 1.0",fillcolor="#fff3cd"];h5[label="HTML5"]; s->h;s->x;h->xh;x->xh;h->h5;
```

**Rules of XHTML.**

| Rule | Wrong | Right |
|---|---|---|
| Names in small letters | `<P>` | `<p>` |
| Every element is closed | `<p>Hello` | `<p>Hello</p>` |
| Empty elements are closed | `<br>` | `<br />` |
| Proper nesting | `<b><i>x</b></i>` | `<b><i>x</i></b>` |
| Attribute values in quotes | `width=50` | `width="50"` |
| No short attributes | `checked` | `checked="checked"` |
| One root element | | html |
| Special characters | `a < b & c` | `a &lt; b &amp; c` |

**Structure of a document.**

```html
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Strict//EN"
  "http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd">
<html xmlns="http://www.w3.org/1999/xhtml" xml:lang="en" lang="en">
  <head><title>My page</title></head>
  <body><p>Hello</p></body>
</html>
```

**DOCTYPE** says which version is used. XHTML 1.0 has three: **Strict** (no old display tags), **Transitional** (old tags allowed), **Frameset** (with frames). In HTML5 it is just `<!DOCTYPE html>`.

**Element, tag, attribute.** In `<a href="x.html">Next</a>`: the start tag, the content *Next*, the end tag; *href* is an attribute.

**Block and inline.** Block elements start on a new line (p, div, h1, table). Inline ones stay in the line (a, b, span, img).

**Why the strict rules?** Every program, also a small phone browser or an XML tool, can read the page without guessing.

**Exam tip.** Show how XHTML comes from HTML and XML, and give the rules with wrong and right examples.

@topic Simple XHTML pages: text, lists, links, images, tables, frames and forms
**One page with the main elements.**

```html
<h1>Department of CSE</h1>
<p>Welcome to <b>VMKVEC</b>.<br />See the <a href="staff.html">staff list</a>.</p>
<img src="lab.jpg" alt="Computer lab" width="300" height="200" />
<ul><li>Networks</li><li>Compilers</li></ul>
<ol><li>Apply</li><li>Pay</li></ol>
<dl><dt>CPU</dt><dd>Central processing unit</dd></dl>
```

| Element | Use |
|---|---|
| h1 to h6 | headings |
| p, br, hr | paragraph, line break, line |
| ul, ol, li | bullet list, number list, item |
| a href | link; `#top` goes inside the page, `mailto:` opens mail |
| img src alt | picture; alt is read aloud and shown if the picture fails |
| pre, code | keep spaces, program text |

**Table.**

```html
<table border="1">
  <caption>Marks</caption>
  <tr><th>Name</th><th colspan="2">Tests</th></tr>
  <tr><td rowspan="2">Ravi</td><td>78</td><td>85</td></tr>
  <tr><td>80</td><td>90</td></tr>
</table>
```

*colspan* joins columns, *rowspan* joins rows.

**Frames** (old, not in HTML5) divide the window; each part shows a page.

```html
<frameset cols="25%,75%">
  <frame src="menu.html" name="left" />
  <frame src="home.html" name="main" />
</frameset>
```

A link with `target="main"` opens in the right frame. Today **iframe** or CSS is used instead.

**Form.** Sends data to a program on the server.

```html
<form action="save.jsp" method="post">
  <label>Name <input type="text" name="nm" /></label>
  <label>Password <input type="password" name="pw" /></label>
  <input type="radio" name="g" value="m" /> Male
  <input type="radio" name="g" value="f" /> Female
  <input type="checkbox" name="hostel" value="yes" /> Hostel
  <select name="dept"><option>CSE</option><option>ECE</option></select>
  <textarea name="addr" rows="3" cols="30"></textarea>
  <input type="submit" value="Send" /> <input type="reset" />
</form>
```

- *name* is the key sent to the server: `nm=Ravi&g=m&dept=CSE`.
- Radio buttons with the **same name** allow only one choice.
- *hidden* fields carry data the user does not see. *file* sends a file.

**Exam tip.** Write one page with a list, a link, a table using colspan, and a form with at least five controls.

@topic Cascading style sheets (CSS): syntax, ways of use, selectors
**CSS** decides how a page looks. HTML gives the content, CSS the style. One file can change a whole site.

**Syntax.**

```css
h1 { color: navy; font-size: 24px; }
/* selector { property: value; } */
```

**Three ways to use it.**

| Way | Example | When |
|---|---|---|
| Inline | `<p style="color:red">` | one place |
| Internal | `<style> p { color: red } </style>` in head | one page |
| External | `<link rel="stylesheet" href="site.css" />` | whole site, best |

**Selectors.**

| Selector | Example | Selects |
|---|---|---|
| Element | p | all paragraphs |
| Class | .note | elements with class="note" |
| Id | #menu | the one with id="menu" |
| Group | h1, h2 | both |
| Descendant | ul li | li inside ul |
| Child | ul > li | direct children only |
| Attribute | input[type="text"] | by attribute |
| Pseudo-class | a:hover | while the mouse is over it |
| Pseudo-element | p::first-line | part of an element |

**Which rule wins? The cascade.**

1. Importance: `!important` beats normal.
2. **Specificity**, counted as (inline, id, class, element).
3. If equal, the **later** rule.

*Example.*

```css
p            { color: black; }   /* 0,0,0,1 */
.note        { color: blue; }    /* 0,0,1,0 */
#main p      { color: green; }   /* 0,1,0,1 */
```

For `<div id="main"><p class="note">Hi</p></div>` the text is **green**, since (0,1,0,1) is the highest.

**Inheritance.** Text properties (color, font) pass from parent to child. Box properties (margin, border) do not.

**Units.** *px* fixed; *%* of the parent; *em* of the element's own font size; *rem* of the root font size; *vw, vh* of the window.

**Common properties.** color, background, font-family, font-size, text-align, line-height, border, margin, padding, width, display.

**Exam tip.** Give the three ways, a table of selectors, and work one specificity example.

@topic CSS box model, positioning and page layout
**Box model.** Each element is a box with four layers.

```plot
import matplotlib.patches as mp
for (x,y,w,h,c,t) in ((0,0,10,6.4,'#f6d5b3','margin'),(1,.8,8,4.8,'#f3e08a','border'),(1.6,1.3,6.8,3.8,'#c3dcb0','padding'),(2.6,2,4.8,2.4,'#a9cbe8','content')):
    ax.add_patch(mp.Rectangle((x,y),w,h,fc=c,ec='#24415f',lw=1.2));ax.text(x+.15,y+h-.13,t,va='top',fontsize=10)
ax.set_xlim(-.2,10.2);ax.set_ylim(-.2,6.6);ax.axis('off')
```

Total width = content + 2 × padding + 2 × border + 2 × margin.

*Example*: width 200, padding 10, border 5, margin 20: 200 + 20 + 10 + 40 = **270 px**. The visible box is 230 px. With `box-sizing: border-box`, the 200 already includes padding and border.

**Margin collapse.** Two touching vertical margins join: 20 and 30 give 30, not 50.

**display.** *block*, *inline*, *inline-block*, *none* (removed), *flex*, *grid*. *visibility: hidden* hides but keeps the space.

**position.**

| Value | Placed relative to |
|---|---|
| static | normal flow |
| relative | its own normal place |
| absolute | the nearest positioned parent |
| fixed | the window; does not scroll |
| sticky | normal, then fixed after scrolling |

*z-index* decides which one is in front.

**Two-column layout with flexbox.**

```html
<style>
  body  { margin: 0; font-family: Arial, sans-serif; }
  .page { display: flex; }
  nav   { flex: 0 0 200px; background: #eef3f8; padding: 12px; }
  main  { flex: 1; padding: 12px; }
  @media (max-width: 600px) { .page { flex-direction: column; } }
</style>
<div class="page"><nav>Menu</nav><main>Content</main></div>
```

The menu is 200 px wide, the main part takes the rest. On a narrow phone the **media query** puts them one below the other. This is **responsive design**.

**Older way: float.** `nav { float: left; width: 200px }` and `main { margin-left: 220px }`.

**Exam tip.** Draw the box model and compute one total width, give the position table, and write a two-column page with a media query.
@unit CLIENT SIDE PROGRAMMING
@topic Client-side programming and JavaScript basics
**Client-side programming** runs in the browser, on the user's machine. **JavaScript** is its language. Uses: check forms before sending, change the page without loading it again, menus, animation, games.

| Point | Client side | Server side |
|---|---|---|
| Runs in | browser | server |
| Languages | JavaScript | PHP, Java, C#, Python |
| Can reach the database | no | yes |
| User can see the code | yes | no |
| Speed for the user | instant | needs a trip on the network |
| Trust | never trust its checks alone | final checks here |

**Putting it in a page.**

```html
<script> alert("Hello"); </script>
<script src="app.js" defer></script>
```

**Variables and types.**

```javascript
let mark = 78;             // number
const name = "Ravi";       // string, cannot be assigned again
let pass = mark >= 50;     // boolean
let x;                     // undefined
let none = null;           // null
```

*let* and *const* live in the block { }. The older *var* lives in the whole function. JavaScript is **dynamically typed**: the same variable may hold a number and later a string.

**Operators to be careful with.**

| Expression | Result | Reason |
|---|---|---|
| "5" + 3 | "53" | + joins if one is a string |
| "5" - 3 | 2 | - changes to number |
| 5 == "5" | true | changes the type first |
| 5 === "5" | false | type must be the same; prefer this |

**Control and loops.**

```javascript
function grade(m) {
  if (m >= 90) return "O";
  else if (m >= 50) return "Pass";
  return "Fail";
}
let sum = 0;
for (let i = 1; i <= 10; i++) sum += i;    // 55
switch (grade(95)) { case "O": console.log("Great", sum); break; default: console.log("Ok"); }
```

**Input and output.** alert(), confirm(), prompt(), console.log(), and changing the page.

**Exam tip.** Compare client and server side, show the types and the == against === table, and write a small function with a loop.

@topic JavaScript functions, arrays and objects
**Functions** are values: they can be stored and passed.

```javascript
function add(a, b) { return a + b; }
const square = x => x * x;            // arrow function
[1, 2, 3].map(square);                // [1, 4, 9]
```

**Scope and closure.** An inner function remembers the variables of the outer one, even after it has finished.

```javascript
function counter() { let n = 0; return () => ++n; }
const next = counter();
next(); next();                       // 2
```

**Arrays.**

```javascript
let a = [40, 10, 30];
a.push(20);                           // add at the end: 40,10,30,20
a.sort((x, y) => x - y);              // 10,20,30,40
a.filter(v => v > 15);                // 20,30,40
a.reduce((s, v) => s + v, 0);         // 100
a.length;                             // 4
```

Without the compare function, sort() compares as text, so 100 comes before 20.

**Objects.** A set of name and value pairs.

```javascript
let s = { name: "Ravi", marks: [78, 85],
          average() { return this.marks.reduce((x, y) => x + y) / this.marks.length; } };
s.dept = "CSE";                       // add a property
s.average();                          // 81.5
for (let k in s) console.log(k);
```

**Constructor and prototype.** Objects made by the same constructor share methods through the prototype.

```javascript
function Student(n) { this.name = n; }
Student.prototype.hello = function () { return "I am " + this.name; };
new Student("Priya").hello();         // I am Priya

class PG extends Student { hello() { return super.hello() + ", PG"; } }
new PG("Kavin").hello();              // I am Kavin, PG
```

```dot
rankdir=LR; a[label="object\nname: Priya"];b[label="Student.prototype\nhello()",fillcolor="#fff3cd"];c[label="Object.prototype\ntoString()"];d[label="null"]; a->b[label="not here?\nlook up"];b->c->d;
```

This search is the **prototype chain**.

**Built-in objects.**

| Object | Useful members |
|---|---|
| String | length, toUpperCase(), indexOf(), slice(), split() |
| Math | PI, sqrt(), round(), random(), max() |
| Date | new Date(), getFullYear(), getTime() |
| Number | parseInt("42px") is 42, isNaN(), toFixed(2) |
| RegExp | /^[0-9]{10}$/.test("9876543210") is true |
| JSON | stringify(obj), parse(text) |

**Days between two dates.**

```javascript
const d1 = new Date("2026-12-01"), d2 = new Date("2026-12-28");
(d2 - d1) / (1000 * 60 * 60 * 24);    // 27
```

**Exam tip.** Write an object with a method, show the prototype chain with a picture, and give five built-in objects.

@topic Host objects: browsers and the DOM
JavaScript has built-in objects. The **browser** adds its own, called **host objects**.

**BOM (Browser Object Model).**

| Object | Use |
|---|---|
| window | the tab: open(), close(), setTimeout() |
| location | the URL: location.href = "home.html" |
| history | back(), forward() |
| navigator | the browser: language, onLine |
| screen | width, height |
| document | the page itself |

**DOM (Document Object Model).** The browser turns the page into a **tree of objects**. JavaScript can read and change any node, and the screen changes at once.

```html
<body><h1 id="t">Marks</h1><ul><li>Ravi</li><li>Priya</li></ul></body>
```

```dot
rankdir=TB; d[label="document"];h[label="html"];b[label="body"];t[label="h1  id=t"];u[label="ul"];l1[label="li"];l2[label="li"];x1[label="Marks",shape=ellipse];x2[label="Ravi",shape=ellipse];x3[label="Priya",shape=ellipse]; d->h->b;b->t->x1;b->u;u->l1->x2;u->l2->x3;
```

**Kinds of node**: document, element, attribute, text, comment.

**Finding nodes.**

```javascript
document.getElementById("t");
document.getElementsByTagName("li");
document.querySelector("ul li");        // the first match, any CSS selector
document.querySelectorAll("li");        // all
```

**Changing the page.**

```javascript
let h = document.getElementById("t");
h.textContent = "Results";               // change text
h.style.color = "green";                 // change style
h.setAttribute("title", "December");     // change attribute
let li = document.createElement("li");   // make a node
li.textContent = "Kavin";
document.querySelector("ul").appendChild(li);
li.remove();                             // remove it
```

**innerHTML and textContent.** innerHTML reads the string as HTML. If it holds user input, a hacker can put a script in it (**cross-site scripting, XSS**). Use textContent for user text.

**Moving in the tree.** parentNode, children, firstElementChild, nextElementSibling.

**DOM levels.** Level 0: old, form and image access. Level 1: core tree. Level 2: events and styles. Level 3: load, save and key events. Now a "living standard".

**Exam tip.** List the BOM objects, draw the DOM tree of a small page, and write code to find, change, add and remove a node.

@topic Events and form validation
An **event** is something that happens: a click, a key, a page finishing its load. A function that runs then is an **event handler**.

**Three ways to attach one.**

```html
<button onclick="hi()">A</button>
<script>
  b.onclick = hi;                         // one handler only
  b.addEventListener("click", hi);        // many handlers, best
</script>
```

| Group | Events |
|---|---|
| Mouse | click, dblclick, mouseover, mouseout |
| Keyboard | keydown, keyup |
| Form | submit, change, input, focus, blur |
| Window | load, resize, scroll |

**Event flow.** Three phases: **capturing** (from the document down to the target), **target**, **bubbling** (back up). Most handlers work while bubbling, so one handler on a list can serve all its items (**delegation**). *event.target* is the element that was clicked. *stopPropagation()* stops the flow, *preventDefault()* stops the browser's own action.

**Form validation.** Check before sending, so the user is told at once.

```html
<form id="f">
  Name <input name="nm">
  Phone <input name="ph">
  Email <input name="em">
  Gender <input type="radio" name="g" value="m">M <input type="radio" name="g" value="f">F
  Dept <select name="d"><option value="">Choose</option><option>CSE</option></select>
  <label><input type="checkbox" name="ok"> I agree</label>
  <button>Send</button> <p id="msg"></p>
</form>
<script>
function check(v) {
  const e = [];
  if (v.nm.trim() === "") e.push("Name is needed");
  if (!/^[6-9][0-9]{9}$/.test(v.ph)) e.push("Phone must have 10 digits");
  if (!/^[^@\s]+@[^@\s]+\.[a-z]{2,}$/i.test(v.em)) e.push("Email is not right");
  if (!v.g) e.push("Choose a gender");
  if (!v.d) e.push("Choose a department");
  if (!v.ok) e.push("Tick the box");
  return e;
}
document.getElementById("f").addEventListener("submit", ev => {
  const f = ev.target;
  const e = check({ nm: f.nm.value, ph: f.ph.value, em: f.em.value,
                    g: f.g.value, d: f.d.value, ok: f.ok.checked });
  if (e.length) { ev.preventDefault();
                  document.getElementById("msg").textContent = e.join(", "); }
});
</script>
```

**The pattern** `^[6-9][0-9]{9}$`: start, one digit from 6 to 9, nine more digits, end.

**HTML5 can do simple checks itself**: required, type="email", min, max, pattern.

**Always check again on the server**, because a user can switch JavaScript off or send data without the page.

**Exam tip.** Give the three ways to attach a handler, explain bubbling, and write a validation function for text, radio, list and checkbox.
@unit SERVER SIDE PROGRAMMING
@topic Server-side programming and Java servlets: basics
**Server-side programming** makes a page at the moment it is asked for: look in the database, check the login, then build the HTML.

**Technologies.** CGI, Java servlets, JSP, ASP and ASP.NET, PHP, Node.js, Python.

**Servlet.** A Java class that runs inside a web server's **servlet container** (Tomcat, Jetty) and answers requests.

**Servlets compared with CGI.**

| Point | CGI | Servlet |
|---|---|---|
| For each request | a new process | a new thread |
| Memory | heavy | light, one object serves all |
| Database connection | opened every time | kept open and shared |
| Portable | depends on the language | any machine with Java |

**How a request is served.**

```dot
rankdir=LR; b[label="Browser"];w[label="Web server"];c[label="Servlet container\nchooses the servlet,\nmakes request and\nresponse objects",fillcolor="#fff3cd"];s[label="Servlet\nservice() -> doGet()"];d[label="Database",shape=cylinder]; b->w[label="HTTP request"];w->c;c->s;s->d[dir=both];s->b[label="HTML",constraint=false];
```

**Life cycle.**

| Method | When | Times |
|---|---|---|
| init() | after the object is made | once |
| service() | every request; calls doGet() or doPost() | many |
| destroy() | before it is removed | once |

```dot
rankdir=LR; a[label="Load class"];b[label="init()"];c[label="service()\ndoGet, doPost",fillcolor="#d4edda"];d[label="destroy()"]; a->b->c->d;c->c[label="each request"];
```

**Class structure.** Interface *Servlet* → *GenericServlet* → **HttpServlet** → your class. (Package javax.servlet in older Tomcat, **jakarta.servlet** from Tomcat 10.)

**Because one object serves many threads**, do not keep user data in instance variables. Use local variables or the session.

**Exam tip.** Compare CGI with servlets, draw the life cycle, and say what the container does.

@topic A simple servlet program, parameters and generating pages
**Hello servlet.**

```java
import java.io.*;
import jakarta.servlet.*;
import jakarta.servlet.http.*;
import jakarta.servlet.annotation.WebServlet;

@WebServlet("/hello")
public class Hello extends HttpServlet {
    protected void doGet(HttpServletRequest req, HttpServletResponse res)
            throws ServletException, IOException {
        res.setContentType("text/html;charset=UTF-8");
        PrintWriter out = res.getWriter();
        out.println("<html><body><h1>Hello from a servlet</h1></body></html>");
    }
}
```

Address: `http://localhost:8080/myapp/hello`.

**Steps.** (1) Set the content type, (2) get the writer, (3) print HTML.

**Folder of a web application.**

```text
myapp/
   index.html
   WEB-INF/
      web.xml            (settings, may be replaced by annotations)
      classes/Hello.class
      lib/               (jar files)
```

**The same mapping in web.xml.**

```xml
<servlet><servlet-name>h</servlet-name><servlet-class>Hello</servlet-class></servlet>
<servlet-mapping><servlet-name>h</servlet-name><url-pattern>/hello</url-pattern></servlet-mapping>
```

**Reading form data.**

```html
<form action="total" method="post">
  M1 <input name="m1"> M2 <input name="m2"> <button>Total</button>
</form>
```

```java
@WebServlet("/total")
public class Total extends HttpServlet {
    protected void doPost(HttpServletRequest req, HttpServletResponse res) throws IOException {
        res.setContentType("text/html");
        PrintWriter out = res.getWriter();
        try {
            int a = Integer.parseInt(req.getParameter("m1"));
            int b = Integer.parseInt(req.getParameter("m2"));
            out.println("<p>Total = " + (a + b) + "</p>");
        } catch (NumberFormatException e) {
            out.println("<p>Please enter numbers only.</p>");
        }
    }
}
```

**Useful methods.**

| HttpServletRequest | HttpServletResponse |
|---|---|
| getParameter(name) | setContentType(type) |
| getParameterValues(name): for checkboxes | getWriter() |
| getHeader(name) | sendRedirect(url) |
| getSession() | addCookie(c) |
| getCookies() | sendError(404) |

**forward and redirect.** `req.getRequestDispatcher("p.jsp").forward(req, res)` passes the work on inside the server, and the URL does not change. `res.sendRedirect("p.jsp")` tells the browser to ask again, so the URL changes and request data is lost.

**Exam tip.** Write the form and the servlet that adds two marks, show the folder structure, and separate forward from redirect.

@topic Separating programming and presentation (MVC)
**Trouble.** In a servlet the HTML is inside Java: `out.println("<td>" + ...)`. A designer cannot change the page and a programmer cannot see the logic.

**Answer.** Keep them apart.

- **Presentation**: HTML and CSS, in JSP or ASP files.
- **Programming**: rules and database work, in Java classes.

**MVC (Model-View-Controller).**

| Part | Work | In Java |
|---|---|---|
| Model | data and rules | JavaBeans, plain classes |
| View | shows the data | JSP |
| Controller | takes the request, calls the model, chooses the view | servlet |

```dot
rankdir=LR; b[label="Browser"];c[label="Controller\n(servlet)",fillcolor="#fff3cd"];m[label="Model\n(bean, DAO)"];v[label="View\n(JSP)",fillcolor="#d4edda"];d[label="Database",shape=cylinder]; b->c[label="1 request"];c->m[label="2 ask"];m->d[dir=both];c->v[label="3 forward data"];v->b[label="4 page"];
```

**Example: show a student's result.**

*Model*

```java
public class Student {
    private String name; private int mark;
    public Student(String n, int m) { name = n; mark = m; }
    public String getName() { return name; }
    public int getMark() { return mark; }
    public boolean isPass() { return mark >= 50; }
}
```

*Controller*

```java
Student s = dao.find(req.getParameter("reg"));
req.setAttribute("stu", s);
req.getRequestDispatcher("result.jsp").forward(req, res);
```

*View: result.jsp*

```html
<h2>${stu.name}</h2>
<p>Mark: ${stu.mark} - ${stu.pass ? "Pass" : "Fail"}</p>
```

`${stu.name}` calls getName(). There is no Java code in the page.

**Model 1 and Model 2.** *Model 1*: the browser calls a JSP, which uses beans itself. Fine for small sites. *Model 2*: MVC with a servlet in front. Better for large sites.

**Benefits.** Designers and programmers work at the same time, one model can have many views (web, phone), testing is easier, and changes stay in one place.

**Exam tip.** Say why HTML in Java is bad, draw MVC with the four steps, and give the small three-part example.

@topic JSP basics
**JSP (JavaServer Pages)** is an HTML page with Java inside. A servlet is Java with HTML inside; JSP turns it round, so pages are easier to write.

**What happens to a JSP.** On the first request the container **translates** it to a servlet, **compiles** it, and runs it. Later requests go directly to the servlet, until the file changes.

```dot
rankdir=LR; a[label="hello.jsp"];b[label="hello_jsp.java\n(servlet)",fillcolor="#fff3cd"];c[label="hello_jsp.class"];d[label="HTML to\nthe browser",fillcolor="#d4edda"]; a->b[label="translate"];b->c[label="compile"];c->d[label="run\n_jspService()"];
```

**Life cycle.** jspInit() once, _jspService() for each request, jspDestroy() once.

**Elements of JSP.**

| Element | Form | Use |
|---|---|---|
| Expression | `<%= expr %>` | print a value |
| Scriptlet | `<% code %>` | Java statements |
| Declaration | `<%! ... %>` | members of the class |
| Comment | `<%-- ... --%>` | not sent to the browser |
| Directive | `<%@ page ... %>` | settings for the page |
| Action | `<jsp:include ... />` | done at run time |
| Expression language | `${ ... }` | short way to read data |

**First page.**

```html
<%@ page language="java" contentType="text/html; charset=UTF-8" import="java.util.Date" %>
<html><body>
  <%! int count = 0; %>
  <h2>Now: <%= new Date() %></h2>
  <p>Visits: <%= ++count %></p>
  <% for (int i = 1; i <= 3; i++) { %>
     <p>Line <%= i %></p>
  <% } %>
</body></html>
```

**Directives.**

- **page**: import, contentType, session, errorPage.
- **include**: `<%@ include file="head.html" %>` puts the file in at **translation** time.
- **taglib**: brings in a tag library such as JSTL.

**Actions.**

- `<jsp:include page="news.jsp" />` includes the **output at request** time.
- `<jsp:forward page="login.jsp" />`
- `<jsp:useBean id="s" class="Student" scope="session" />`, with `<jsp:setProperty>` and `<jsp:getProperty>`.

**Exam tip.** Draw translation to servlet, give the table of elements, write a page with a loop, and separate the two kinds of include.

@topic JSP objects and ASP objects
**Implicit objects** are ready to use in a page. You do not create them.

**JSP implicit objects.**

| Object | Class | Use |
|---|---|---|
| request | HttpServletRequest | form data: request.getParameter("x") |
| response | HttpServletResponse | response.sendRedirect("a.jsp") |
| out | JspWriter | out.print("Hi") |
| session | HttpSession | data of one user |
| application | ServletContext | data shared by all users |
| config | ServletConfig | start settings |
| pageContext | PageContext | reach all the others |
| page | Object | this page |
| exception | Throwable | only in an error page |

**Four scopes.**

```dot
rankdir=LR; a[label="page\none page"];b[label="request\none request,\nalso forwarded pages"];c[label="session\none user"];d[label="application\nall users"]; a->b->c->d[label=""];
```

**ASP (Active Server Pages)** is Microsoft's older technology, run on the IIS server, usually with VBScript. Its files end in .asp, and code also goes between `<%` and `%>`.

**ASP objects.**

| Object | Use | Example |
|---|---|---|
| Request | data from the browser | Request.Form("nm"), Request.QueryString("id"), Request.Cookies("c") |
| Response | data to the browser | Response.Write "Hi", Response.Redirect "a.asp" |
| Session | one user | Session("user") = "Ravi" |
| Application | all users | Application.Lock, Application("n") = ..., Application.Unlock |
| Server | tools | Server.CreateObject("ADODB.Connection"), Server.MapPath, Server.HTMLEncode |
| ObjectContext | transactions | SetComplete, SetAbort |
| ASPError | details of an error | Server.GetLastError() |

**Comparison.**

| Point | JSP | ASP |
|---|---|---|
| Company | Sun, now Eclipse (Jakarta) | Microsoft |
| Language | Java | VBScript, JScript |
| Server | Tomcat and others, any OS | IIS on Windows |
| Runs as | compiled servlet | interpreted script |
| Database | JDBC | ADO |
| Follow-up | Jakarta EE | ASP.NET, compiled, C# |

**Why lock Application in ASP?** Two users may add to the same counter at the same moment, and one change would be lost.

**Exam tip.** Give both object tables, the four JSP scopes, and compare JSP with ASP.

@topic Simple JSP and ASP pages
**1. JSP: login with a session.**

*login.html*

```html
<form action="check.jsp" method="post">
  User <input name="u"> Password <input type="password" name="p"> <button>Login</button>
</form>
```

*check.jsp*

```html
<%
  String u = request.getParameter("u"), p = request.getParameter("p");
  if ("ravi".equals(u) && "abc123".equals(p)) {
      session.setAttribute("user", u);
      response.sendRedirect("home.jsp");
  } else {
%>
  <p>Wrong user or password. <a href="login.html">Try again</a></p>
<% } %>
```

*home.jsp*

```html
<% String user = (String) session.getAttribute("user");
   if (user == null) { response.sendRedirect("login.html"); return; } %>
<h2>Welcome, <%= user %></h2>
<a href="logout.jsp">Log out</a>
```

*logout.jsp*: `<% session.invalidate(); response.sendRedirect("login.html"); %>`

In a real site the names and **hashed** passwords come from a database.

**2. ASP: the same idea in VBScript.**

```text
<%
  Dim u : u = Request.Form("u")
  If u = "ravi" And Request.Form("p") = "abc123" Then
      Session("user") = u
      Response.Redirect "home.asp"
  Else
      Response.Write "<p>Wrong user or password</p>"
  End If
%>
```

**3. ASP: list students with ADO.**

```text
<%
  Set con = Server.CreateObject("ADODB.Connection")
  con.Open "DSN=college"
  Set rs = con.Execute("SELECT regno, name FROM student")
  Response.Write "<table border=1>"
  Do While Not rs.EOF
      Response.Write "<tr><td>" & rs("regno") & "</td><td>" & _
                     Server.HTMLEncode(rs("name")) & "</td></tr>"
      rs.MoveNext
  Loop
  Response.Write "</table>"
  rs.Close : con.Close
%>
```

**4. ASP: visitor counter for all users.**

```text
<% Application.Lock
   Application("n") = Application("n") + 1
   Application.Unlock %>
Visitors: <%= Application("n") %>
```

**Flow of the login.**

```dot
rankdir=LR; a[label="login.html"];b[label="check.jsp",fillcolor="#fff3cd"];c[label="home.jsp",fillcolor="#d4edda"];d[label="logout.jsp"]; a->b;b->c[label="right"];b->a[label="wrong"];c->d->a;c->a[label="no session",style=dashed];
```

**Exam tip.** Write the login set (form, check, home) in JSP, and one ASP page with ADO that prints a table.
@unit DATABASE CONNECTIVITY
@topic Representing web data: XML
**XML (Extensible Markup Language)** describes **data** with tags you choose yourself. It is plain text, so any program on any machine can read it.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<library>
  <book id="b1" lang="en">
    <title>Web Technologies</title>
    <author>Jackson</author>
    <price currency="INR">650</price>
  </book>
  <book id="b2">
    <title>XML Basics</title>
    <author>Mani</author>
    <price currency="INR">300</price>
  </book>
</library>
```

**HTML and XML compared.**

| Point | HTML | XML |
|---|---|---|
| Aim | show data | store and carry data |
| Tags | fixed | your own |
| Rules | forgiving | strict |
| Capital and small letters | same | different |

**Well-formed XML** follows the basic rules: one root element, all tags closed, proper nesting, attributes in quotes, < and & written as `&lt;` and `&amp;`.

**Valid XML** is well-formed **and** follows a given DTD or schema.

**The tree.**

```dot
rankdir=TB; l[label="library"];b1[label="book  id=b1"];b2[label="book  id=b2"];t[label="title"];a[label="author"];p[label="price\ncurrency=INR"];v[label="650",shape=ellipse]; l->b1;l->b2;b1->t;b1->a;b1->p;p->v;
```

**Parts.** Declaration, elements, attributes, text, comments `<!-- -->`, **CDATA** `<![CDATA[ a < b ]]>` (text not to be read as tags), processing instructions `<?xml-stylesheet ... ?>`.

**Namespaces** stop names from clashing: `<h:table xmlns:h="http://www.w3.org/1999/xhtml">` and `<f:table xmlns:f="http://furniture.example">` are different tables.

**Showing XML**: with CSS, or with **XSLT**, which changes it to HTML.

```xml
<xsl:for-each select="library/book">
  <li><xsl:value-of select="title"/></li>
</xsl:for-each>
```

**Uses.** Data exchange, settings files, SOAP web services, RSS news, office files (docx, xlsx), SVG pictures. Today **JSON** is used more for web services, because it is shorter.

**Exam tip.** Write a small XML file with its tree, compare HTML with XML, and separate well-formed from valid.

@topic Document type definition (DTD)
A **DTD** says which elements and attributes a document may have, and in what order. A parser can then check the document (**validation**).

**DTD for the library.**

```xml
<!ELEMENT library (book+)>
<!ELEMENT book (title, author+, price?)>
<!ELEMENT title  (#PCDATA)>
<!ELEMENT author (#PCDATA)>
<!ELEMENT price  (#PCDATA)>
<!ATTLIST book  id       ID    #REQUIRED
                lang     CDATA "en">
<!ATTLIST price currency (INR|USD) "INR">
```

**Connecting it.**

- *Internal*: `<!DOCTYPE library [ ... rules ... ]>` inside the XML.
- *External*: `<!DOCTYPE library SYSTEM "library.dtd">`. One DTD can serve many files.

**Content of elements.**

| Form | Meaning |
|---|---|
| (#PCDATA) | text |
| EMPTY | nothing inside |
| ANY | anything |
| (a, b) | a then b |
| (a \| b) | a or b |
| a? | zero or one |
| a* | zero or more |
| a+ | one or more |

**Attribute types.** CDATA (text), ID (unique in the document), IDREF (must match some ID), NMTOKEN, and a list of choices. **Defaults**: #REQUIRED, #IMPLIED (optional), #FIXED "v", or a value.

**Entities** are short names for text: `<!ENTITY col "Vinayaka Mission's KVEC">`, used as `&col;`.

**Check these with the DTD above.**

| Document part | Valid? |
|---|---|
| book with title, author, price | yes |
| book with title, author, author | yes, author+ and price? |
| book with author, title | no, wrong order |
| book without id | no, id is required |
| two books with id="b1" | no, an ID must be unique |

**Weak points of DTD.** It is not written in XML, has almost no data types (it cannot say that price is a number), counts only with ? * +, and does not know namespaces. XML Schema was made to repair this.

**Exam tip.** Write a DTD for a small XML file, explain ? * + and the attribute types, and end with the weak points.

@topic XML Schema (XSD)
**XML Schema** does the work of a DTD, but is written in XML itself and has real **data types**.

**Schema for one book.**

```xml
<?xml version="1.0"?>
<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">
  <xs:element name="library">
    <xs:complexType><xs:sequence>
      <xs:element name="book" maxOccurs="unbounded">
        <xs:complexType>
          <xs:sequence>
            <xs:element name="title"  type="xs:string"/>
            <xs:element name="author" type="xs:string" maxOccurs="3"/>
            <xs:element name="price"  type="priceType" minOccurs="0"/>
          </xs:sequence>
          <xs:attribute name="id" type="xs:ID" use="required"/>
        </xs:complexType>
      </xs:element>
    </xs:sequence></xs:complexType>
  </xs:element>
  <xs:simpleType name="priceType">
    <xs:restriction base="xs:decimal">
      <xs:minInclusive value="0"/><xs:maxInclusive value="10000"/>
    </xs:restriction>
  </xs:simpleType>
</xs:schema>
```

**Simple and complex types.**

- **Simple type**: only text, no children and no attributes. Example: a date, a price.
- **Complex type**: has children or attributes. Example: book.

**Built-in types.** string, integer, decimal, boolean, date (2026-12-28), time, anyURI, ID.

**Facets** limit a simple type.

| Facet | Example |
|---|---|
| minInclusive, maxInclusive | mark from 0 to 100 |
| length, minLength, maxLength | name of 3 to 30 letters |
| pattern | `[0-9]{6}` for a PIN code |
| enumeration | CSE, ECE, EEE |

**Order of children.** *sequence* (in this order), *choice* (one of these), *all* (any order). **Count**: minOccurs and maxOccurs, both 1 if not written.

**Connecting it.**

```xml
<library xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:noNamespaceSchemaLocation="library.xsd">
```

**DTD and XSD compared.**

| Point | DTD | XSD |
|---|---|---|
| Written in | its own syntax | XML |
| Data types | almost none | more than 40, and your own |
| Counting | ? * + | any minimum and maximum |
| Namespaces | no | yes |
| Inheritance of types | no | yes, extension and restriction |
| Length | short | long |

**Exam tip.** Write a schema with a complex type and one restricted simple type, and compare XSD with DTD.

@topic Parsing XML: DOM and SAX
A **parser** reads the XML text, checks it, and gives its content to a program.

**DOM (Document Object Model)** reads the **whole** file and builds a tree in memory. The program can move in any direction and change it.

**SAX (Simple API for XML)** reads from start to end and calls your methods at each event: *startElement*, *characters*, *endElement*. Nothing is kept.

```dot
rankdir=LR; x[label="book.xml"];d[label="DOM parser"];t[label="Tree in memory\nmove anywhere, change",fillcolor="#d4edda"];s[label="SAX parser"];e[label="Events, one by one:\nstart book, start title,\ntext, end title ...",fillcolor="#fff3cd"]; x->d->t;x->s->e;
```

| Point | DOM | SAX |
|---|---|---|
| Memory | whole tree | very little |
| Speed on large files | slow | fast |
| Direction | any | forward only |
| Can change the document | yes | no |
| Your work | easy | you must remember where you are |
| Good for | small files, editing | huge files, one quick search |

**DOM in Java.**

```java
import javax.xml.parsers.*;  import org.w3c.dom.*;  import java.io.File;
public class DomTest {
  public static void main(String[] a) throws Exception {
    Document d = DocumentBuilderFactory.newInstance().newDocumentBuilder()
                                       .parse(new File("library.xml"));
    NodeList n = d.getElementsByTagName("book");
    for (int i = 0; i < n.getLength(); i++) {
      Element b = (Element) n.item(i);
      System.out.println(b.getAttribute("id") + " " +
          b.getElementsByTagName("title").item(0).getTextContent());
    }
  }
}
```

**SAX in Java.**

```java
import javax.xml.parsers.*;  import org.xml.sax.*;  import org.xml.sax.helpers.*;
import java.io.File;
public class SaxTest extends DefaultHandler {
  boolean title = false;  int books = 0;
  public void startElement(String u, String l, String q, Attributes at) {
    if (q.equals("book")) books++;
    title = q.equals("title");
  }
  public void characters(char[] c, int s, int n) {
    if (title) System.out.println("Title: " + new String(c, s, n));
  }
  public void endElement(String u, String l, String q) { title = false; }
  public void endDocument() { System.out.println("Books: " + books); }
  public static void main(String[] a) throws Exception {
    SAXParserFactory.newInstance().newSAXParser().parse(new File("library.xml"), new SaxTest());
  }
}
```

DOM prints `b1 Web Technologies` and `b2 XML Basics`. SAX prints the two titles and `Books: 2`.

**StAX** is a third way: the program **pulls** the next event when it wants.

**Example of the choice.** A 2 GB log in XML: DOM may need 5 to 10 GB of memory, SAX a few MB.

**Exam tip.** Draw the two ideas, compare in a table, and write one program for each on the same file.

@topic XPath and XQuery
**XPath** picks parts of an XML document with a path, like folders. **XQuery** is a full query language built on it, the "SQL of XML".

**XPath on the library file.**

| Expression | Result |
|---|---|
| /library/book/title | both titles |
| //price | every price, at any depth |
| /library/book[1] | the first book |
| //book[@id='b2']/author | Mani |
| //book[price > 500]/title | Web Technologies |
| count(//book) | 2 |
| //book/@id | b1, b2 |

*Axes*: child, parent, ancestor, descendant, following-sibling, attribute.

**XQuery: the FLWOR expression** (say "flower"): **F**or, **L**et, **W**here, **O**rder by, **R**eturn.

```xquery
for $b in doc("library.xml")/library/book
where $b/price < 700
order by $b/title
return <item>{ data($b/title) } - Rs. { data($b/price) }</item>
```

Result:

```xml
<item>Web Technologies - Rs. 650</item>
<item>XML Basics - Rs. 300</item>
```

**let and functions.**

```xquery
let $p := doc("library.xml")//price
return <summary count="{count($p)}" average="{avg($p)}"/>
```

gives `<summary count="2" average="475"/>`.

**Join of two documents.**

```xquery
for $b in doc("library.xml")//book, $s in doc("stock.xml")//stock
where $b/@id = $s/@book
return <row>{ data($b/title) }: { data($s/copies) } copies</row>
```

**Condition.** `if ($b/price > 500) then "costly" else "cheap"`

**SQL and XQuery.**

| SQL | XQuery |
|---|---|
| SELECT | return |
| FROM | for ... in |
| WHERE | where |
| ORDER BY | order by |
| table, rows | tree, sequence of nodes |

**Exam tip.** Give six XPath expressions with results, expand FLWOR, and write one query with a filter and one join.

@topic Database connectivity: JDBC
**JDBC (Java Database Connectivity)** is the Java library for working with any relational database. The program uses the same classes, and a **driver** for each database does the translation.

```dot
rankdir=LR; a[label="Java program"];j[label="JDBC API\njava.sql"];m[label="DriverManager",fillcolor="#fff3cd"];d1[label="MySQL driver"];d2[label="Oracle driver"];b1[label="MySQL",shape=cylinder];b2[label="Oracle",shape=cylinder]; a->j->m;m->d1->b1;m->d2->b2;
```

**Four types of driver.**

| Type | Name | Remark |
|---|---|---|
| 1 | JDBC-ODBC bridge | uses ODBC; slow; removed in Java 8 |
| 2 | Native API, partly Java | needs the database client on each PC |
| 3 | Network protocol, pure Java | goes through a middle server |
| 4 | Thin, pure Java | talks directly to the database; used today |

**Steps.**

1. Import java.sql.*
2. Load the driver (automatic since JDBC 4).
3. Open a connection.
4. Make a statement.
5. Run it.
6. Read the ResultSet.
7. Close everything.

```java
import java.sql.*;
public class ShowStudents {
  public static void main(String[] args) {
    String url = "jdbc:mysql://localhost:3306/college";
    String sql = "SELECT regno, name, mark FROM student WHERE mark >= ?";
    try (Connection c = DriverManager.getConnection(url, "app", "secret");
         PreparedStatement p = c.prepareStatement(sql)) {
      p.setInt(1, 50);
      try (ResultSet r = p.executeQuery()) {
        while (r.next())
          System.out.println(r.getString("regno") + " " + r.getString("name") + " " + r.getInt("mark"));
      }
    } catch (SQLException e) { System.out.println("Database error: " + e.getMessage()); }
  }
}
```

**Three kinds of statement.**

| Class | Use |
|---|---|
| Statement | fixed SQL, once |
| PreparedStatement | SQL with ? values; faster when repeated, safe from SQL injection |
| CallableStatement | stored procedures |

*executeQuery()* returns rows, *executeUpdate()* returns how many rows changed, *execute()* is for either.

**Transaction.**

```java
c.setAutoCommit(false);
try { take.executeUpdate();  give.executeUpdate();  c.commit(); }
catch (SQLException e) { c.rollback(); }
```

**Connection pool.** Opening a connection takes long, so a web server keeps some open and lends them.

**Exam tip.** Draw the architecture, list the four driver types, write the seven steps with a PreparedStatement, and show commit and rollback.

@topic Dynamic web pages with a database
A **dynamic web page** is built for each request from data in the database. This topic joins the earlier ones: form, servlet or JSP, JDBC.

```dot
rankdir=LR; f[label="search.html\nform",fillcolor="#e8f4fd"];s[label="SearchServlet\nreads the form",fillcolor="#fff3cd"];d[label="StudentDao\nJDBC"];b[label="student table",shape=cylinder];j[label="list.jsp\nHTML table",fillcolor="#d4edda"]; f->s->d->b;d->s[label="list"];s->j[label="forward"];
```

**1. The form.** `<form action="search"> Department <input name="dept"> <button>Find</button></form>`

**2. The DAO (data access object).** All SQL is in one class.

```java
public List<Student> byDept(String dept) throws SQLException {
  List<Student> list = new ArrayList<>();
  try (Connection c = ds.getConnection();
       PreparedStatement p = c.prepareStatement(
           "SELECT name, mark FROM student WHERE dept = ? ORDER BY name")) {
    p.setString(1, dept);
    ResultSet r = p.executeQuery();
    while (r.next()) list.add(new Student(r.getString(1), r.getInt(2)));
  }
  return list;
}
```

**3. The servlet.**

```java
protected void doGet(HttpServletRequest q, HttpServletResponse r) throws ServletException, IOException {
  try { q.setAttribute("list", dao.byDept(q.getParameter("dept"))); }
  catch (SQLException e) { r.sendError(500); return; }
  q.getRequestDispatcher("list.jsp").forward(q, r);
}
```

**4. The JSP, with the standard tag library (JSTL).**

```html
<%@ taglib prefix="c" uri="jakarta.tags.core" %>
<table border="1"><tr><th>Name</th><th>Mark</th></tr>
<c:forEach var="s" items="${list}">
  <tr><td><c:out value="${s.name}"/></td><td>${s.mark}</td></tr>
</c:forEach>
</table>
<c:if test="${empty list}"><p>No students found.</p></c:if>
```

`<c:out>` changes < and > to safe text, so a name with a script in it cannot harm.

**Without reloading the page: AJAX.** JavaScript asks the server in the background and changes only a part.

```javascript
fetch("search?dept=CSE&format=json")
  .then(r => r.json())
  .then(list => { document.getElementById("n").textContent = list.length + " students"; });
```

**Good practice.** Prepared statements, connection pool, paging (LIMIT 20 OFFSET 40 is page 3), caching, no database errors shown to the user.

**Exam tip.** Draw the flow with five parts and write the DAO method, the servlet and the JSP loop.
@unit WEB APPLICATIONS
@topic Building web applications
A **web application** is a program used through a browser: shopping, banking, a college portal. It is more than a site of pages, because it remembers users and changes data.

**Three-tier architecture.**

```dot
rankdir=LR; a[label="Presentation\nbrowser:\nHTML, CSS, JavaScript"];b[label="Business logic\nserver:\nservlets, JSP, PHP",fillcolor="#fff3cd"];c[label="Data\nMySQL, Oracle",shape=cylinder]; a->b[label="HTTP",dir=both];b->c[label="SQL",dir=both];
```

**Steps to build one.**

1. **Requirements**: who will use it, and for what?
2. **Site map and page sketches (wireframes).**
3. **Database design**: tables and relations.
4. **Front end**: HTML, CSS, validation.
5. **Back end**: login, rules, database work.
6. **Testing**: each part, all together, many users, several browsers, security.
7. **Deployment**: server, domain name, HTTPS certificate.
8. **Maintenance**: backups, logs, updates.

**Keeping state.** HTTP forgets the user after each request. Four ways to remember:

| Way | Where the data is | Limit |
|---|---|---|
| Hidden field | in the form | only while forms are sent |
| URL rewriting | in the link: ?id=12 | seen by all, copied by mistake |
| Cookie | in the browser | about 4 KB each |
| Session | on the server, the browser has only an id | uses server memory |

**Security list.**

| Danger | Answer |
|---|---|
| SQL injection | prepared statements |
| Cross-site scripting (XSS) | escape everything the user typed |
| Cross-site request forgery (CSRF) | a secret token in each form |
| Stolen passwords | store salted hashes, use HTTPS |
| Session stealing | HttpOnly and Secure cookies, new id after login |
| Too much power | check the right of the user on every request |

**Speed.** Small images, caching, compression, few requests, a content delivery network (CDN).

**Exam tip.** Draw three tiers, list the build steps, compare the four ways to keep state, and give the security table.

@topic Cookies
A **cookie** is a small piece of text (name = value) that the server asks the browser to keep. The browser sends it back with every later request to the same site.

```mermaid
sequenceDiagram
  participant B as Browser
  participant S as Server
  B->>S: GET /home
  S-->>B: 200 OK, Set-Cookie: lang=ta, Max-Age=86400
  Note over B: keeps lang=ta for one day
  B->>S: GET /news, Cookie: lang=ta
  S-->>B: page in Tamil
```

**Attributes.**

| Attribute | Meaning |
|---|---|
| Max-Age, Expires | how long to keep it; without them, until the browser closes |
| Domain, Path | which addresses get it |
| Secure | only over HTTPS |
| HttpOnly | JavaScript cannot read it, helps against XSS |
| SameSite | not sent from other sites, helps against CSRF |

**Types.** *Session cookie*: gone when the browser closes. *Persistent*: has a date. *First party*: from the site you visit. *Third party*: from an advertiser inside the page, used for tracking.

**In a servlet.**

```java
Cookie c = new Cookie("lang", "ta");
c.setMaxAge(24 * 60 * 60);       // one day, in seconds
c.setHttpOnly(true);
res.addCookie(c);

Cookie[] all = req.getCookies(); // null if there are none
if (all != null) for (Cookie k : all)
    if (k.getName().equals("lang")) out.println(k.getValue());
```

To delete: the same name with setMaxAge(0).

**In PHP.**

```php
setcookie("lang", "ta", time() + 86400, "/");
echo $_COOKIE["lang"] ?? "not set";
setcookie("lang", "", time() - 3600, "/");      // delete
```

Cookies are headers, so they must be set **before** any HTML is printed.

**In JavaScript.** `document.cookie = "lang=ta; max-age=86400";`

**Limits.** About 4 KB each and at least 50 per site; the user can delete, change or refuse them. So never keep a password or a price in a cookie.

**Uses.** Remember the language, "keep me signed in", shopping cart, session id, counting visits.

**Exam tip.** Draw the Set-Cookie exchange, explain five attributes, and write code to set, read and delete a cookie.

@topic Sessions
A **session** is all the work of one user with a site from arrival to leaving. The server keeps the user's data, and the browser keeps only a **session id**, a long random number, usually in a cookie.

```dot
rankdir=LR; b[label="Browser\ncookie:\nJSESSIONID=A1F9"];s[label="Server",fillcolor="#fff3cd"];d1[label="A1F9: user=ravi,\ncart=[pen, book]"];d2[label="7C20: user=priya,\ncart=[ ]"]; b->s[label="request + id"];s->d1;s->d2[style=dashed];
```

**Servlet.**

```java
HttpSession s = req.getSession();          // get it, or make a new one
s.setAttribute("user", "ravi");
String u = (String) s.getAttribute("user");
s.setMaxInactiveInterval(20 * 60);         // ends after 20 idle minutes
s.invalidate();                            // log out
```

**PHP.**

```php
<?php
session_start();                           // first line of every page
$_SESSION["n"] = ($_SESSION["n"] ?? 0) + 1;
echo "You have opened this page " . $_SESSION["n"] . " times";
// to log out: session_unset(); session_destroy();
```

**Shopping cart with a session (PHP).**

```php
<?php
session_start();
$price = ["pen" => 10, "book" => 60];
$item = $_GET["add"] ?? "";
if (isset($price[$item])) $_SESSION["cart"][$item] = ($_SESSION["cart"][$item] ?? 0) + 1;
$total = 0;
foreach ($_SESSION["cart"] ?? [] as $k => $q) { echo "$k x $q<br>"; $total += $price[$k] * $q; }
echo "Total Rs. $total";
```

**If cookies are off**: put the id in each link (**URL rewriting**): response.encodeURL("cart.jsp") gives cart.jsp;jsessionid=A1F9.

**Cookies and sessions compared.**

| Point | Cookie | Session |
|---|---|---|
| Data is kept | in the browser | on the server |
| Size | about 4 KB | large |
| Safety | user can see and change it | safe, only the id is sent |
| Life | until its date | until logout or idle time |
| Type | text | any object |

**Many servers.** If a site has several servers, the next request may reach another one. Answers: always send a user to the same server (**sticky session**), or keep sessions in a shared store such as Redis.

**Safety.** Make a new id after login (session_regenerate_id(true) in PHP), use HTTPS, end idle sessions.

**Exam tip.** Explain the session id with a picture, write a login or cart with a session, and compare with cookies.

@topic Open source environment and PHP
**Open source** software can be used, read, changed and shared freely under its licence (GPL, MIT, Apache).

**LAMP**: **L**inux (OS), **A**pache (web server), **M**ySQL (database), **P**HP (language). On Windows: WAMP or XAMPP. Free, well tested, large community; WordPress, Wikipedia and Moodle run on it.

**PHP (PHP: Hypertext Preprocessor)** runs on the server, inside HTML. The browser gets only the result.

```php
<!DOCTYPE html>
<html><body>
<?php
  $name = "Ravi";                       // variables begin with $
  $marks = ["CNM" => 78, "DSA" => 91];  // array with keys
  echo "<h2>Hello, $name</h2>";
  foreach ($marks as $sub => $m) echo "<p>$sub: $m</p>";
  function average(array $a) { return array_sum($a) / count($a); }
  printf("<p>Average %.1f</p>", average($marks));
?>
</body></html>
```

Output: Hello, Ravi. CNM: 78. DSA: 91. Average 84.5.

**Main points.**

| Feature | Example |
|---|---|
| Join text | "Dept: " . $d |
| Double and single quotes | "$x" puts in the value, '$x' does not |
| Types | int, float, string, bool, array, object, null |
| Condition, loop | if, switch, while, for, foreach |
| Include a file | include "head.php"; require_once "db.php"; |
| Strings | strlen(), strtoupper(), explode(), str_replace() |
| Arrays | count(), sort(), array_push(), in_array() |
| Files | file_get_contents(), fopen(), fgets(), fwrite() |
| Class | class A { public $x; function f() { return $this->x; } } |

**Superglobals**: $_GET, $_POST, $_REQUEST, $_COOKIE, $_SESSION, $_FILES, $_SERVER.

**Handling a form.**

```php
<?php
if ($_SERVER["REQUEST_METHOD"] === "POST") {
  $nm = trim($_POST["nm"] ?? "");
  if ($nm === "") echo "Name is needed";
  else echo "Welcome, " . htmlspecialchars($nm);
}
?>
<form method="post"><input name="nm"><button>Send</button></form>
```

**htmlspecialchars()** makes < and > harmless, so typed scripts do not run.

**PHP and JSP compared.** PHP: easy to start, cheap hosting, files run directly. JSP: Java, compiled, strong types, common in large companies.

**Exam tip.** Expand LAMP, write a PHP page with an array and a function, and a safe form handler.

@topic PHP with MySQL
**MySQL** is an open source relational database. PHP reaches it with **mysqli** (MySQL only) or **PDO** (many databases).

**1. The table.**

```sql
CREATE DATABASE college;
CREATE TABLE student (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(40) NOT NULL,
  dept CHAR(4),
  mark INT
);
```

**2. Connect (db.php).**

```php
<?php
$pdo = new PDO("mysql:host=localhost;dbname=college;charset=utf8mb4", "app", "secret",
               [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION]);
```

**3. The four operations (CRUD).**

```php
<?php
require "db.php";
// Create
$s = $pdo->prepare("INSERT INTO student(name, dept, mark) VALUES (?, ?, ?)");
$s->execute(["Ravi", "CSE", 78]);
$s->execute(["Priya", "CSE", 91]);
// Read
$s = $pdo->prepare("SELECT name, mark FROM student WHERE dept = ? ORDER BY mark DESC");
$s->execute(["CSE"]);
echo "<table border='1'>";
foreach ($s as $r)
  echo "<tr><td>" . htmlspecialchars($r["name"]) . "</td><td>" . $r["mark"] . "</td></tr>";
echo "</table>";
// Update
$pdo->prepare("UPDATE student SET mark = ? WHERE name = ?")->execute([80, "Ravi"]);
// Delete
$pdo->prepare("DELETE FROM student WHERE name = ?")->execute(["Priya"]);
```

**Why prepare()?** The SQL and the values travel separately, so typed text can never become SQL. Compare:

```php
$sql = "SELECT * FROM user WHERE name = '" . $_POST["u"] . "'";   // dangerous
```

If the user types `' OR '1'='1`, the condition is always true.

**Login with a hashed password.**

```php
// when registering
$h = password_hash($_POST["p"], PASSWORD_DEFAULT);
// when logging in
$s = $pdo->prepare("SELECT hash FROM user WHERE name = ?");
$s->execute([$_POST["u"]]);
$hash = $s->fetchColumn();
if ($hash && password_verify($_POST["p"], $hash)) { session_start(); $_SESSION["user"] = $_POST["u"]; }
```

**mysqli in short.** `$c = new mysqli("localhost", "app", "secret", "college"); $r = $c->query("SELECT ..."); while ($row = $r->fetch_assoc()) ...`

**Transaction.** `$pdo->beginTransaction(); ... $pdo->commit();` or `$pdo->rollBack();`

```dot
rankdir=LR; a[label="Form"];b[label="PHP page",fillcolor="#fff3cd"];c[label="prepare + execute"];d[label="MySQL",shape=cylinder];e[label="HTML table",fillcolor="#d4edda"]; a->b->c->d;d->b[label="rows"];b->e;
```

**Exam tip.** Write the connection and all four CRUD operations with prepared statements, and explain password_hash.

@topic Case studies
**Case study 1: Online shopping.**

*Needs*: see items, search, cart, order, pay, track.

| Part | Work |
|---|---|
| Pages | home, list, item, cart, checkout, orders |
| Tables | customer, item, orders, order_item, payment |
| Session | cart and logged-in user |
| Transaction | make the order, reduce the stock, save the payment: all or nothing |

```mermaid
sequenceDiagram
  participant U as Customer
  participant W as Web app
  participant D as Database
  participant P as Payment gateway
  U->>W: add to cart (kept in session)
  U->>W: checkout
  W->>D: check stock
  W->>P: ask for payment
  P-->>W: success
  W->>D: save order, stock = stock - 1, commit
  W-->>U: order number
```

*Difficult point*: two people buy the last piece. One statement solves it: `UPDATE item SET stock = stock - 1 WHERE id = ? AND stock > 0`. If 0 rows changed, it is sold out.

**Case study 2: Bus ticket reservation.**

*Tables*: bus, trip(date, time, fare), seat(trip_id, seat_no, status), booking, passenger.

*Steps*: search by place and date, show the seat map, choose seats, **hold them for 10 minutes**, pay, confirm, send SMS.

*Difficult point*: the same seat sold twice. Put a unique key on (trip_id, seat_no) in the booking table, so the second insert fails.

**Case study 3: College result portal.**

*Needs*: thousands of students in the same hour.

- Read-only pages, so **cache** each result or make static files before.
- Check the register number and date of birth.
- Limit how many tries a machine may make, to stop copying of all results.
- Several servers behind a **load balancer**.

**Points to compare in any case study.**

| Point | Shopping | Tickets | Results |
|---|---|---|---|
| Main load | reading and searching | writing in rush hours | reading in one hour |
| Critical part | payment and stock | no double booking | speed |
| Session use | cart | seats on hold | little |
| Special need | recommendations | time limit on holds | caching |

**How to write a case study in the exam.** Needs, pages, tables, flow, technology, security, difficult point with its answer.

**Exam tip.** Take one case, draw its flow and tables, and explain how sessions, transactions and prepared statements are used in it.
