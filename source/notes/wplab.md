@unit LIST OF EXPERIMENTS
@topic 1. HTML: pages with frames, links and tables
**Aim.** Create a small department web site with HTML that uses frames, links, tables and other tags.

**Concept.** HTML describes the parts of a page with **tags**. A *frameset* divides the window and shows one page in each part. A link with **target** opens its page in a named frame. In a table, **rowspan** joins cells downwards and **colspan** joins them to the right.

**Algorithm.**

1. index.html: a frameset with two columns, *menu* and *main*.
2. menu.html: links with target="main".
3. home.html: headings, lists, a link inside the page (#labs).
4. timetable.html: a table with caption, th, rowspan and colspan.

**Program: index.html**

```html
<!DOCTYPE html>
<html>
<head><title>Department of CSE</title></head>
<frameset cols="22%,*">
  <frame src="menu.html" name="menu">
  <frame src="home.html" name="main">
  <noframes><body><a href="home.html">Open the site without frames</a></body></noframes>
</frameset>
</html>
```

**menu.html**

```html
<!DOCTYPE html>
<html>
<body>
  <h3>Menu</h3>
  <ul>
    <li><a href="home.html" target="main">Home</a></li>
    <li><a href="timetable.html" target="main">Time table</a></li>
    <li><a href="home.html#labs" target="main">Laboratories</a></li>
    <li><a href="https://vmkvec.edu.in" target="_blank">College site</a></li>
    <li><a href="mailto:cse@example.com">Mail us</a></li>
  </ul>
</body>
</html>
```

**home.html**

```html
<!DOCTYPE html>
<html>
<head><title>Home</title></head>
<body>
  <h1>Department of Computer Science and Engineering</h1>
  <p>Welcome. See the <a href="timetable.html">time table</a> or go to the
     <a href="#labs">laboratories</a>.</p>
  <h2>Courses</h2>
  <ol><li>B.E. CSE</li><li>M.E. CSE</li></ol>
  <h2 id="labs">Laboratories</h2>
  <ul><li>Advanced Operating System Lab</li><li>Web Programming Lab</li></ul>
</body>
</html>
```

**timetable.html**

```html
<!DOCTYPE html>
<html>
<head><title>Time table</title></head>
<body>
  <h2>M.E. CSE time table</h2>
  <table border="1" cellpadding="6">
    <caption>Even semester</caption>
    <tr><th>Day</th><th>9 to 10</th><th>10 to 11</th><th>11 to 12</th><th>1 to 4</th></tr>
    <tr><td>Monday</td><td>DBT</td><td>AOS</td><td>COT</td><td rowspan="2">AOS Lab</td></tr>
    <tr><td>Tuesday</td><td colspan="2">Seminar</td><td>WPD</td></tr>
    <tr><td>Wednesday</td><td>MBD</td><td>DBT</td><td>AOS</td><td>Web Lab</td></tr>
  </table>
  <p><a href="home.html">Back to home</a></p>
</body>
</html>
```

**How to run.** Keep the four files in one folder and open index.html in a browser.

**Sample output**

```shot
html.webp
The menu frame on the left and the time table on the right
```

**Note.** Frames were removed from HTML5, though browsers still show them. In a new site use a menu with CSS, or `<iframe src="home.html" name="main"></iframe>` for one frame inside a page.

**Viva questions.**

1. *What does* `target="_blank"` *do?* It opens the link in a new tab.
2. *Why were frames removed?* The address bar shows only the first page, so bookmarks, printing and search engines do not work well.
3. *Difference between th and td?* th is a heading cell: bold, centred, and read out as a heading.
4. *What is a link with #?* It jumps to the element with that id.

@topic 2. CSS: internal and external style sheets
**Aim.** Use an external and an internal style sheet, and see which one wins.

**Concept.**

| Kind | Where | Use |
|---|---|---|
| External | own file, `<link rel="stylesheet">` | same look for all pages |
| Internal | `<style>` in the head | one page |
| Inline | style="..." in a tag | one element |

*Which rule wins?* Inline first. Then the more specific selector: id, then class, then tag. If equal, the rule that comes **last**.

**Program: style.css (external)**

```css
/* external style sheet: used by all pages of the site */
body   { font-family: Verdana, sans-serif; margin: 20px; background: #f4f6f8; }
h1     { color: navy; border-bottom: 3px solid orange; }
p      { color: black; line-height: 1.6; }
.card  { background: white; padding: 12px; border: 1px solid #cccccc;
         border-radius: 8px; width: 240px; display: inline-block; margin: 6px; }
#top   { text-align: center; }
a:hover { background: yellow; }
```

**page.html (internal style)**

```html
<!DOCTYPE html>
<html>
<head>
  <title>Style sheets</title>
  <link rel="stylesheet" href="style.css">          <!-- external -->
  <style>                                           /* internal */
    p { color: green; }
    .card h3 { color: crimson; margin-top: 0; }
  </style>
</head>
<body>
  <h1 id="top">Textile Shop</h1>
  <p>This text is green: the internal rule comes after the external one.</p>
  <p style="color: blue">This text is blue: the inline style wins.</p>
  <div class="card"><h3>Silk saree</h3>Price: Rs. 4500</div>
  <div class="card"><h3>Cotton shirt</h3>Price: Rs. 850</div>
  <p><a href="#top">Go to top</a></p>
</body>
</html>
```

**How to run.** Keep both files in one folder and open page.html.

**Sample output**

```shot
css.webp
Heading and font from the external file, green text from the internal rule, blue text from the inline style
```

**See.** The external file says p is black. The internal rule says green and comes later, so it wins. The second paragraph has an inline style.

**Viva questions.**

1. *Difference between .card and #top?* A class can be used many times, an id only once in a page.
2. *What is the box model?* Content, padding, border, margin, from inside to outside.
3. *What is a:hover?* A pseudo class: the state when the pointer is over the link.
4. *Why is an external sheet better for a site?* One change changes all pages, and the browser keeps the file.

@topic 3. JavaScript: date display, comparing dates and form validation
**Aim.** (a) Show the date and time, (b) compare two dates, (c) check the fields of a form.

**Concept.** JavaScript runs in the browser. **Date** holds the milliseconds since 1 January 1970. So subtracting two dates gives milliseconds, and dividing by 86,400,000 gives days. A form can be checked with **regular expressions** before it is sent.

**Algorithm (compare).**

1. Read both dates. If one is empty, ask for it.
2. days = (second - first) / 86400000.
3. 0: same. Positive: first is earlier. Negative: first is later.

**Program (a) and (b): dates.html**

```html
<!DOCTYPE html>
<html>
<body>
  <h2>Date display and comparison</h2>
  <p>Today: <b id="now"></b></p>
  <label>First date <input type="date" id="d1"></label>
  <label>Second date <input type="date" id="d2"></label>
  <button onclick="compare()">Compare</button>
  <p id="out"></p>
  <script>
    function show() {
      const d = new Date();
      const days = ["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"];
      const two = n => String(n).padStart(2, "0");
      document.getElementById("now").textContent =
        days[d.getDay()] + ", " + two(d.getDate()) + "-" + two(d.getMonth() + 1) + "-" +
        d.getFullYear() + "  " + two(d.getHours()) + ":" + two(d.getMinutes()) + ":" + two(d.getSeconds());
    }
    show();
    setInterval(show, 1000);                      // a running clock

    function compare() {
      const a = document.getElementById("d1").value, b = document.getElementById("d2").value;
      const out = document.getElementById("out");
      if (a === "" || b === "") { out.textContent = "Choose both dates."; return; }
      const days = Math.round((new Date(b) - new Date(a)) / 86400000);   // ms in a day
      if (days === 0)     out.textContent = "Both dates are the same.";
      else if (days > 0)  out.textContent = "The first date is " + days + " day(s) earlier.";
      else                out.textContent = "The first date is " + (-days) + " day(s) later.";
    }
  </script>
</body>
</html>
```

**Sample output**

```shot
date.webp
The running clock and the comparison of two dates
```

**Program (c): register.html**

```html
<!DOCTYPE html>
<html>
<head><style>.err { color: red; } label { display: block; margin: 8px 0; }</style></head>
<body>
  <h2>Student registration</h2>
  <form id="f" novalidate>
    <label>Name <input id="name"> <span class="err" id="e-name"></span></label>
    <label>Email <input id="email"> <span class="err" id="e-email"></span></label>
    <label>Mobile <input id="mobile"> <span class="err" id="e-mobile"></span></label>
    <label>Date of birth <input type="date" id="dob"> <span class="err" id="e-dob"></span></label>
    <label>Password <input type="password" id="pw"> <span class="err" id="e-pw"></span></label>
    <p>Mode: <input type="radio" name="mode" value="Full time"> Full time
             <input type="radio" name="mode" value="Part time"> Part time
             <span class="err" id="e-mode"></span></p>
    <p>Skills: <input type="checkbox" name="skill" value="C"> C
               <input type="checkbox" name="skill" value="Java"> Java
               <input type="checkbox" name="skill" value="PHP"> PHP
               <span class="err" id="e-skill"></span></p>
    <label>Department <select id="dept">
        <option value="">Choose</option><option>CSE</option><option>ECE</option><option>EEE</option>
      </select> <span class="err" id="e-dept"></span></label>
    <button>Register</button>
  </form>
  <p id="ok"></p>
  <script>
    const v = id => document.getElementById(id).value.trim();
    const rules = {
      name:   () => /^[A-Za-z .]{3,40}$/.test(v("name"))        ? "" : "3 to 40 letters",
      email:  () => /^[^\s@]+@[^\s@]+\.[A-Za-z]{2,}$/.test(v("email")) ? "" : "not a valid email",
      mobile: () => /^[6-9][0-9]{9}$/.test(v("mobile"))         ? "" : "10 digits, starting with 6 to 9",
      dob:    () => v("dob") && new Date(v("dob")) < new Date() ? "" : "must be a past date",
      pw:     () => v("pw").length >= 8 && /[0-9]/.test(v("pw")) ? "" : "8 characters with a number",
      mode:   () => document.querySelector("[name=mode]:checked")     ? "" : "choose one",       // radio
      skill:  () => document.querySelectorAll("[name=skill]:checked").length >= 1 ? "" : "tick at least one",
      dept:   () => v("dept") !== ""                            ? "" : "choose from the list"     // list box
    };
    document.getElementById("f").addEventListener("submit", e => {
      e.preventDefault();                          // stay on the page for this experiment
      let good = true;
      for (const id in rules) {
        const m = rules[id]();
        document.getElementById("e-" + id).textContent = m;
        if (m) good = false;
      }
      document.getElementById("ok").textContent = good ? "Registered: " + v("name") : "";
    });
  </script>
</body>
</html>
```

**Sample output (wrong entries)**

```shot
form.webp
Each wrong field shows its own message
```

**Reading each control.**

| Control | How the program reads it |
|---|---|
| Text, password, date | `document.getElementById("name").value` |
| Radio button | `document.querySelector("[name=mode]:checked")`, null if none |
| Check box | `document.querySelectorAll("[name=skill]:checked").length` |
| List box | value of the select; "" for the first line *Choose* |

**Reading the patterns.**

| Pattern | Meaning |
|---|---|
| `^[A-Za-z .]{3,40}$` | 3 to 40 letters, spaces or dots, nothing else |
| `^[6-9][0-9]{9}$` | an Indian mobile number: 6 to 9, then 9 digits |
| `^[^\s@]+@[^\s@]+\.[A-Za-z]{2,}$` | text, @, text, dot, at least 2 letters |

**Viva questions.**

1. *getMonth() gives 0 for January. Why does it matter?* We must add 1 when showing it.
2. *Is checking in the browser enough?* No. A user can switch it off, so the server must check again.
3. *What does preventDefault() do?* It stops the usual action, here sending the form.
4. *Why textContent and not innerHTML?* textContent never runs tags typed by the user.

@topic 4. JSP: online shopping with sessions and cookies
**Aim.** Write a dynamic page with JSP (or ASP) objects: a shop that keeps the cart in a **session** and the name of the customer in a **cookie**.

**Concept.** HTTP forgets the user after each request. There are two ways to remember.

| | Cookie | Session |
|---|---|---|
| Kept at | browser | server |
| Size | about 4 KB, text | any Java object |
| Life | until its date | until it is idle, usually 30 minutes |
| Safe for private data | no | better |

The session is found by a cookie called JSESSIONID.

**JSP objects and their ASP names**

| Work | JSP | ASP |
|---|---|---|
| Data from the user | request | Request |
| Answer to the user | response, out | Response |
| Data of one user | session | Session |
| Data of all users | application | Application |
| Files, encoding of text | application, URLEncoder | Server |
| Database | JDBC (experiment 6) | ADO: Connection, Recordset |
| Page parts | `<% code %>`, `<%= value %>`, `<%! declaration %>` | `<% code %>`, `<%= value %>` |

**Algorithm.**

1. Read the cookie *customer*. If a name is sent, save it in the cookie for 7 days.
2. Take the cart from the session. If there is none, make one.
3. Count the page views in the application object, common to all customers.
4. If an item is sent, and it is in our list, add 1.
5. Show the items, the cart and the total.

**Program: shop.jsp**

```jsp
<%@ page contentType="text/html; charset=UTF-8" import="java.util.*, java.net.*" %>
<%!
  // name -> price in rupees; a declaration, shared by all requests
  static final Map<String, Integer> ITEMS = new LinkedHashMap<>();
  static { ITEMS.put("Pen", 10); ITEMS.put("Notebook", 60); ITEMS.put("Calculator", 850); }
  static String safe(String s) { return s.replace("&", "&amp;").replace("<", "&lt;"); }
%>
<%
  // 1. cookie: remember the name of the customer for 7 days
  String name = "";
  if (request.getCookies() != null)
    for (Cookie c : request.getCookies())
      if (c.getName().equals("customer")) name = URLDecoder.decode(c.getValue(), "UTF-8");
  String given = request.getParameter("name");
  if (given != null && !given.isBlank()) {
    name = given.trim();
    Cookie c = new Cookie("customer", URLEncoder.encode(name, "UTF-8"));
    c.setMaxAge(7 * 24 * 3600);
    c.setHttpOnly(true);
    response.addCookie(c);
  }
  // 2. session: the cart of this customer
  Map<String, Integer> cart = (Map<String, Integer>) session.getAttribute("cart");
  if (cart == null) { cart = new LinkedHashMap<>(); session.setAttribute("cart", cart); }
  // 3. application: one value shared by all customers
  int visits;
  synchronized (application) {
    Integer old = (Integer) application.getAttribute("visits");
    visits = old == null ? 1 : old + 1;
    application.setAttribute("visits", visits);
  }
  String add = request.getParameter("add");
  if (add != null && ITEMS.containsKey(add)) cart.merge(add, 1, Integer::sum);
  if (request.getParameter("clear") != null) cart.clear();
%>
<!DOCTYPE html>
<html><body>
  <h2>Stationery shop</h2>
  <% if (name.isEmpty()) { %>
    <form method="post">Your name <input name="name"> <button>Enter</button></form>
  <% } else { %>
    <p>Welcome, <b><%= safe(name) %></b></p>
  <% } %>
  <form method="post">
    <table border="1" cellpadding="6">
      <tr><th>Item</th><th>Price</th><th></th></tr>
      <% for (Map.Entry<String, Integer> e : ITEMS.entrySet()) { %>
        <tr><td><%= e.getKey() %></td><td><%= e.getValue() %></td>
            <td><button name="add" value="<%= e.getKey() %>">Add</button></td></tr>
      <% } %>
    </table>
    <h3>Your cart</h3>
    <% int total = 0;
       for (Map.Entry<String, Integer> e : cart.entrySet()) {
         int amount = ITEMS.get(e.getKey()) * e.getValue();
         total += amount; %>
      <%= e.getKey() %> x <%= e.getValue() %> = <%= amount %><br>
    <% } %>
    <p><b>Total: Rs. <%= total %></b> <button name="clear" value="1">Empty the cart</button></p>
  </form>
  <p><small>Page views of all customers: <%= visits %></small></p>
</body></html>
```

**How to run.** Copy shop.jsp to `webapps/wplab/` of Apache Tomcat, start Tomcat, and open http://localhost:8080/wplab/shop.jsp

**Sample output**

```shot
jsp.webp
The shop after adding two notebooks and one pen
```

**Test.** Another browser gets its own empty cart. Close and open the browser: the name is still known (cookie), the cart is empty (session).

**The same in ASP (classic).**

```asp
<%
  If Request.Form("name") <> "" Then
    Response.Cookies("customer") = Request.Form("name")
    Response.Cookies("customer").Expires = Date + 7
  End If
  Session("count") = Session("count") + 1
%>
<p>Welcome <%= Server.HTMLEncode(Request.Cookies("customer")) %>, visit <%= Session("count") %></p>
```

**Viva questions.**

1. *Why is the price taken from ITEMS and not from the form?* The user can change what the form sends.
2. *What is a JSP turned into?* A servlet, at the first request.
3. *What does safe() do?* It changes < and &, so a name with tags cannot run as script (XSS).
4. *Name some implicit objects.* request, response, out, session, application, config, page, pageContext, exception.

@topic 5. Servlet: dynamic pages with HttpServlet
**Aim.** Write a servlet that shows a form (GET) and finds the grade from the marks (POST).

**Concept.** A **servlet** is a Java class inside a web server (container). The container makes **one object** and calls it from many threads.

```dot
rankdir=LR; a[label="init()\nonce"];b[label="service()\nevery request"];g[label="doGet()"];p[label="doPost()"];d[label="destroy()\nonce"]; a->b;b->g;b->p;b->d[style=dashed];
```

**Algorithm.**

1. doGet: write the form.
2. doPost: read name, internal and exam marks. If they are not numbers in the range, answer with status 400.
3. Add, find the grade, write the page.

**Program: GradeServlet.java**

```java
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.*;
import java.io.*;

@WebServlet("/grade")
public class GradeServlet extends HttpServlet {
  private int visits = 0;                                   // shared by all requests

  @Override public void init() { log("GradeServlet started"); }

  @Override protected void doGet(HttpServletRequest rq, HttpServletResponse rs) throws IOException {
    rs.setContentType("text/html; charset=UTF-8");
    int n;
    synchronized (this) { n = ++visits; }
    PrintWriter out = rs.getWriter();
    out.println("<h2>Grade calculator</h2><form method='post'>"
        + "Name <input name='name'> Internal (40) <input name='ca' size='3'> "
        + "Exam (60) <input name='ex' size='3'> <button>Find</button></form>"
        + "<p>Visit number " + n + "</p>");
  }

  @Override protected void doPost(HttpServletRequest rq, HttpServletResponse rs) throws IOException {
    rq.setCharacterEncoding("UTF-8");
    rs.setContentType("text/html; charset=UTF-8");
    PrintWriter out = rs.getWriter();
    try {
      int ca = Integer.parseInt(rq.getParameter("ca")), ex = Integer.parseInt(rq.getParameter("ex"));
      if (ca < 0 || ca > 40 || ex < 0 || ex > 60) throw new NumberFormatException();
      int t = ca + ex;
      String g = t >= 90 ? "O" : t >= 80 ? "A+" : t >= 70 ? "A" : t >= 60 ? "B+" : t >= 50 ? "B" : "RA";
      out.println("<h2>" + safe(rq.getParameter("name")) + "</h2><p>Total " + t + ", grade " + g + "</p>");
    } catch (NumberFormatException e) {
      rs.setStatus(400);
      out.println("<p>Marks must be 0 to 40 and 0 to 60.</p>");
    }
    out.println("<a href='grade'>Back</a>");
  }

  static String safe(String s) { return s == null ? "" : s.replace("&", "&amp;").replace("<", "&lt;"); }
}
```

**How to run.**

```text
webapps/wplab/WEB-INF/classes/GradeServlet.class
javac -cp <tomcat>/lib/servlet-api.jar -d WEB-INF/classes GradeServlet.java
open http://localhost:8080/wplab/grade
```

Tomcat 10 and later use the package **jakarta.servlet**. Tomcat 9 and earlier use **javax.servlet**: change only the import lines.

**Sample output**

```shot
servlet.webp
The form from doGet
```

```text
Anitha
Total 82, grade A+
```

With internal 50: *Marks must be 0 to 40 and 0 to 60.*

**Viva questions.**

1. *GET and POST?* GET puts data into the address and only reads. POST sends it in the body and may change something.
2. *Why synchronized for visits?* Many threads use the same object.
3. *What is web.xml for?* Settings of the application. @WebServlet replaces the mapping there.
4. *Servlet and CGI?* CGI starts a new process for each request; a servlet uses a thread, so it is faster.

@topic 6. Online application with database access: ticket booking
**Aim.** Write an online application that reads and changes a database: booking of bus tickets.

**Concept.** The three layers: browser, servlet, database. **JDBC** joins Java and the database. Two people may book the last seat at the same moment, so the check and the change must be **one step**, inside a **transaction**.

```mermaid
sequenceDiagram
  participant B as Browser
  participant S as BookServlet
  participant D as Database
  B->>S: POST bus, name, seats
  S->>D: UPDATE seats if enough are left
  D-->>S: 1 row changed
  S->>D: INSERT ticket
  S->>D: COMMIT
  S-->>B: ticket number
```

**Tables: bus.sql**

```sql
CREATE DATABASE wplab;
USE wplab;
CREATE TABLE bus (
  id INT PRIMARY KEY, route VARCHAR(40) NOT NULL, fare INT NOT NULL, seats INT NOT NULL
) ENGINE=InnoDB;
CREATE TABLE ticket (
  no INT AUTO_INCREMENT PRIMARY KEY, bus_id INT NOT NULL, name VARCHAR(40) NOT NULL,
  seats INT NOT NULL, booked TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (bus_id) REFERENCES bus(id)
) ENGINE=InnoDB;
INSERT INTO bus VALUES (1,'Salem to Chennai',450,40),(2,'Salem to Bengaluru',380,3),(3,'Salem to Madurai',300,20);
CREATE USER 'web'@'localhost' IDENTIFIED BY 'choose-a-password';
GRANT SELECT, INSERT, UPDATE ON wplab.* TO 'web'@'localhost';
```

**Program: BookServlet.java**

```java
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.*;
import java.io.*;
import java.sql.*;

@WebServlet("/book")
public class BookServlet extends HttpServlet {
  static final String URL = "jdbc:mariadb://localhost:3306/wplab";     // MySQL: jdbc:mysql://...

  Connection open() throws SQLException {
    return DriverManager.getConnection(URL, "web", System.getenv("WPLAB_PW"));
  }

  @Override public void init() {                                       // load the JDBC driver
    try { Class.forName("org.mariadb.jdbc.Driver"); }
    catch (ClassNotFoundException e) { log("Put the driver jar into WEB-INF/lib", e); }
  }

  @Override protected void doGet(HttpServletRequest rq, HttpServletResponse rs) throws IOException {
    rs.setContentType("text/html; charset=UTF-8");
    PrintWriter out = rs.getWriter();
    out.println("<h2>Bus ticket booking</h2><form method='post'><table border='1' cellpadding='6'>"
        + "<tr><th></th><th>Route</th><th>Fare</th><th>Seats left</th></tr>");
    try (Connection c = open(); Statement s = c.createStatement();
         ResultSet r = s.executeQuery("SELECT id, route, fare, seats FROM bus ORDER BY id")) {
      while (r.next())
        out.printf("<tr><td><input type='radio' name='bus' value='%d'></td><td>%s</td><td>%d</td><td>%d</td></tr>%n",
            r.getInt(1), r.getString(2), r.getInt(3), r.getInt(4));
    } catch (SQLException e) { log("database", e); out.println("<tr><td colspan='4'>Database not available</td></tr>"); }
    out.println("</table><p>Name <input name='name'> Seats <input name='n' size='2' value='1'> "
        + "<button>Book</button></p></form>");
  }

  @Override protected void doPost(HttpServletRequest rq, HttpServletResponse rs) throws IOException {
    rq.setCharacterEncoding("UTF-8");
    rs.setContentType("text/html; charset=UTF-8");
    PrintWriter out = rs.getWriter();
    try (Connection c = open()) {
      int bus = Integer.parseInt(rq.getParameter("bus")), n = Integer.parseInt(rq.getParameter("n"));
      String name = rq.getParameter("name").trim();
      if (n < 1 || n > 6 || name.isEmpty()) throw new IllegalArgumentException();
      c.setAutoCommit(false);                                          // one transaction
      try (PreparedStatement u = c.prepareStatement(
               "UPDATE bus SET seats = seats - ? WHERE id = ? AND seats >= ?");
           PreparedStatement i = c.prepareStatement(
               "INSERT INTO ticket (bus_id, name, seats) VALUES (?, ?, ?)", Statement.RETURN_GENERATED_KEYS)) {
        u.setInt(1, n); u.setInt(2, bus); u.setInt(3, n);
        if (u.executeUpdate() == 0) { c.rollback(); out.println("<p>Not enough seats.</p>"); }
        else {
          i.setInt(1, bus); i.setString(2, name); i.setInt(3, n);
          i.executeUpdate();
          ResultSet k = i.getGeneratedKeys(); k.next();
          c.commit();
          out.println("<p>Booked. Ticket number " + k.getInt(1) + "</p>");
        }
      } catch (SQLException e) { c.rollback(); throw e; }
    } catch (RuntimeException e) { rs.setStatus(400); out.println("<p>Choose a bus, give a name and 1 to 6 seats.</p>");
    } catch (SQLException e) { log("database", e); rs.setStatus(500); out.println("<p>Database not available.</p>"); }
    out.println("<a href='book'>Back</a>");
  }
}
```

**How to run.**

1. Run bus.sql in MySQL or MariaDB. Choose your own password.
2. Put the JDBC driver jar into WEB-INF/lib and the class into WEB-INF/classes.
3. Set WPLAB_PW to the password before starting Tomcat, so that it is not written in the program.
4. Open http://localhost:8080/wplab/book

**Sample output**

```shot
db.webp
The buses with the seats left, read from the database
```

```text
Booked. Ticket number 1
Not enough seats.            (2 seats asked, only 1 left)
```

**Test.** 30 bookings were sent together for the bus with 20 seats: exactly 20 were booked, and the seats became 0, never less.

**Viva questions.**

1. *Why PreparedStatement?* Values are sent apart from the SQL, so typed text cannot change the command (SQL injection). It also accepts names like O'Brien.
2. *Why "AND seats >= ?" in the UPDATE?* The test and the change are one step. SELECT first and UPDATE later may sell a seat twice.
3. *What does setAutoCommit(false) do?* The statements become one transaction until commit or rollback.
4. *What is a connection pool?* Open connections kept ready, since opening one takes time.

@topic 7. XML document for a domain
**Aim.** Create an XML document for a hospital and show it with CSS.

**Concept.** XML stores data with tags of our own. It must be **well formed**: one root, every tag closed, correct nesting, quotes around attribute values, same upper and lower case.

*Element or attribute?* Use an attribute for a short fact about the element (id, ward), and an element for data that may repeat or grow (doctor).

```dot
hospital->patient;patient->id;patient->ward;patient->name;patient->age;patient->doctor[label="1 or more"];patient->bill[label="0 or 1"];id[label="@id",shape=ellipse,fillcolor="#fff3cd"];ward[label="@ward",shape=ellipse,fillcolor="#fff3cd"];
```

**Program: hospital.xml**

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE hospital SYSTEM "hospital.dtd">
<hospital name="City Hospital">
  <patient id="p101" ward="General">
    <name>Anitha</name>
    <age>34</age>
    <doctor>Dr. Kumar</doctor>
    <bill currency="INR">12500</bill>
  </patient>
  <patient id="p102" ward="ICU">
    <name>Ravi</name>
    <age>61</age>
    <doctor>Dr. Meena</doctor>
    <doctor>Dr. Kumar</doctor>
    <bill currency="INR">88000</bill>
  </patient>
  <patient id="p103" ward="General">
    <name>Selvi</name>
    <age>27</age>
    <doctor>Dr. Meena</doctor>
  </patient>
</hospital>
```

**hospital.css** (add `<?xml-stylesheet type="text/css" href="hospital.css"?>` after the first line)

```css
hospital { display: block; font-family: Arial; margin: 16px; }
patient  { display: block; border: 1px solid gray; padding: 8px; margin: 8px; }
name     { display: block; font-size: 18px; color: navy; }
age::before    { content: "Age: "; }
doctor::before { content: "  Doctor: "; }
bill::before   { content: "  Bill: Rs. "; }
```

**How to run.** Open hospital.xml in a browser. Check it with `xmllint --noout hospital.xml`: no message means it is well formed.

**Try this.** Remove one closing tag and open it again. The browser shows the line of the error.

**Viva questions.**

1. *HTML and XML?* HTML has fixed tags and shows data. XML has our own tags and stores or carries data.
2. *Well formed and valid?* Well formed: follows the rules of XML. Valid: also follows its DTD or schema.
3. *How do we write < inside the data?* `&lt;` or a CDATA section.

@topic 8. DTD and XML schema for the document
**Aim.** Write the rules for hospital.xml as a DTD and as an XML schema, and validate it.

**Concept.** Both say which elements are allowed, in which order and how often.

| | DTD | XML schema (XSD) |
|---|---|---|
| Written in | its own syntax | XML |
| Data types | only text | integer, decimal, date, ... |
| Range of values | no | yes |
| Namespaces | no | yes |

**Signs in a DTD.** `+` one or more, `*` zero or more, `?` zero or one, `,` in this order, `|` one of these.

**Program: hospital.dtd**

```xml
<!ELEMENT hospital (patient+)>
<!ATTLIST hospital name CDATA #REQUIRED>
<!ELEMENT patient (name, age, doctor+, bill?)>
<!ATTLIST patient id   ID                    #REQUIRED
                  ward (General|ICU|Private) "General">
<!ELEMENT name   (#PCDATA)>
<!ELEMENT age    (#PCDATA)>
<!ELEMENT doctor (#PCDATA)>
<!ELEMENT bill   (#PCDATA)>
<!ATTLIST bill currency CDATA #FIXED "INR">
```

**hospital.xsd**

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">
  <xs:element name="hospital">
    <xs:complexType>
      <xs:sequence>
        <xs:element name="patient" type="patientType" maxOccurs="unbounded"/>
      </xs:sequence>
      <xs:attribute name="name" type="xs:string" use="required"/>
    </xs:complexType>
  </xs:element>

  <xs:complexType name="patientType">
    <xs:sequence>
      <xs:element name="name"   type="xs:string"/>
      <xs:element name="age"    type="ageType"/>
      <xs:element name="doctor" type="xs:string" maxOccurs="unbounded"/>
      <xs:element name="bill"   type="billType" minOccurs="0"/>
    </xs:sequence>
    <xs:attribute name="id"   type="xs:ID" use="required"/>
    <xs:attribute name="ward" type="wardType" default="General"/>
  </xs:complexType>

  <xs:simpleType name="ageType">
    <xs:restriction base="xs:integer">
      <xs:minInclusive value="0"/><xs:maxInclusive value="120"/>
    </xs:restriction>
  </xs:simpleType>

  <xs:simpleType name="wardType">
    <xs:restriction base="xs:string">
      <xs:enumeration value="General"/><xs:enumeration value="ICU"/><xs:enumeration value="Private"/>
    </xs:restriction>
  </xs:simpleType>

  <xs:complexType name="billType">
    <xs:simpleContent>
      <xs:extension base="xs:decimal"><xs:attribute name="currency" type="xs:string"/></xs:extension>
    </xs:simpleContent>
  </xs:complexType>
</xs:schema>
```

**How to run.**

```text
xmllint --noout --valid hospital.xml
xmllint --noout --schema hospital.xsd hospital.xml
```

**Output**

```text
hospital.xml validates
```

*With age 134 (schema):*

```text
Element 'age': [facet 'maxInclusive'] The value '134' is greater than the
maximum value allowed ('120').   bad.xml fails to validate
```

*With ward "Tent" (DTD):*

```text
Value "Tent" for attribute ward of patient is not among the enumerated set
```

See: the DTD cannot find the wrong age, only the schema can.

**Viva questions.**

1. *#PCDATA and CDATA?* #PCDATA: text of an element, read by the parser. CDATA: any text, for an attribute.
2. *#REQUIRED, #IMPLIED, #FIXED?* Must be given, may be left out, has always this value.
3. *simpleType and complexType?* A simple type has only text. A complex type has child elements or attributes.
4. *What does ID mean?* The value must be different for every element of the document.

@topic 9. Parsing XML with DOM and SAX
**Aim.** Read hospital.xml with a DOM parser and with a SAX parser.

**Concept.**

| | DOM | SAX |
|---|---|---|
| Way | builds the whole tree in memory | calls our methods while reading |
| Memory | large | small, good for big files |
| Go back, change | yes | no |
| Good for | small documents, editing | one pass over long documents |

```dot
rankdir=LR; x[label="hospital.xml",shape=note,fillcolor="#fff3cd"];d[label="DOM parser"];t[label="tree in memory"];p[label="program walks\nin the tree"];s[label="SAX parser"];e[label="startElement\ncharacters\nendElement"]; x->d->t->p;x->s->e;
```

**Program: DomHospital.java**

```java
import java.io.File;
import javax.xml.parsers.*;
import org.w3c.dom.*;

public class DomHospital {
  public static void main(String[] a) throws Exception {
    DocumentBuilderFactory f = DocumentBuilderFactory.newInstance();
    f.setIgnoringElementContentWhitespace(true);
    Document d = f.newDocumentBuilder().parse(new File("hospital.xml"));   // the whole tree in memory
    Element root = d.getDocumentElement();
    System.out.println("Hospital: " + root.getAttribute("name"));
    NodeList list = root.getElementsByTagName("patient");
    double total = 0;
    for (int i = 0; i < list.getLength(); i++) {
      Element p = (Element) list.item(i);
      NodeList b = p.getElementsByTagName("bill");
      double bill = b.getLength() == 0 ? 0 : Double.parseDouble(b.item(0).getTextContent());
      total += bill;
      System.out.printf("%s  %-8s %-8s %3s  %.0f%n", p.getAttribute("id"),
          text(p, "name"), p.getAttribute("ward"), text(p, "age"), bill);
    }
    System.out.printf("Patients: %d, total bill: %.0f%n", list.getLength(), total);
    // DOM can also go back and change the tree
    Element first = (Element) list.item(0);
    first.setAttribute("ward", "Private");
    System.out.println("Ward of " + first.getAttribute("id") + " is now " + first.getAttribute("ward"));
  }
  static String text(Element e, String tag) { return e.getElementsByTagName(tag).item(0).getTextContent(); }
}
```

**Output**

```text
Hospital: City Hospital
p101  Anitha   General   34  12500
p102  Ravi     ICU       61  88000
p103  Selvi    General   27  0
Patients: 3, total bill: 100500
Ward of p101 is now Private
```

**Program: SaxHospital.java**

```java
import java.io.File;
import javax.xml.parsers.SAXParserFactory;
import org.xml.sax.Attributes;
import org.xml.sax.helpers.DefaultHandler;

public class SaxHospital extends DefaultHandler {
  private final StringBuilder text = new StringBuilder();
  private int patients = 0;
  private double total = 0;
  private String id;

  @Override public void startDocument() { System.out.println("Start"); }
  @Override public void startElement(String uri, String local, String tag, Attributes at) {
    text.setLength(0);                                    // forget the old text
    if (tag.equals("patient")) { patients++; id = at.getValue("id"); }
  }
  @Override public void characters(char[] c, int start, int n) { text.append(c, start, n); }
  @Override public void endElement(String uri, String local, String tag) {
    if (tag.equals("name")) System.out.println(id + " " + text.toString().trim());
    if (tag.equals("bill")) total += Double.parseDouble(text.toString().trim());
  }
  @Override public void endDocument() { System.out.printf("Patients: %d, total bill: %.0f%n", patients, total); }

  public static void main(String[] a) throws Exception {
    SAXParserFactory.newInstance().newSAXParser().parse(new File("hospital.xml"), new SaxHospital());
  }
}
```

**Output**

```text
Start
p101 Anitha
p102 Ravi
p103 Selvi
Patients: 3, total bill: 100500
```

**How to run.** Keep hospital.xml and hospital.dtd in the same folder. `javac *.java`, then `java DomHospital` and `java SaxHospital`.

**Viva questions.**

1. *Why do we collect the text in a StringBuilder?* The parser may give one text in several calls of characters().
2. *What is StAX?* A pull parser: the program asks for the next event, instead of being called.
3. *Which one for a 5 GB file?* SAX or StAX. The DOM tree would not fit into the memory.

@topic 10. Sample web application with open source tools (PHP and MySQL)
**Aim.** Build a small complete application with open source tools: Linux or Windows, Apache, MySQL or MariaDB, PHP (LAMP, WAMP or XAMPP). Here: course feedback.

**Concept.** PHP runs on the server and writes HTML. The browser never sees the PHP code. The steps after sending the form:

```dot
rankdir=LR; a[label="form\nPOST"];b[label="check key\nand fields"];c[label="INSERT with\nprepare"];d[label="redirect\nto the page"];e[label="SELECT\naverage, latest"]; a->b->c->d->e;b->e[label="wrong: message",style=dashed];
```

**Table: feedback.sql** (the database and the user are from experiment 6)

```sql
USE wplab;
CREATE TABLE feedback (
  id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(40) NOT NULL, subject VARCHAR(20) NOT NULL,
  stars TINYINT NOT NULL CHECK (stars BETWEEN 1 AND 5), note VARCHAR(200),
  at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;
```

**Program: db.php**

```php
<?php
// one connection for all pages
$pdo = new PDO('mysql:host=localhost;dbname=wplab;charset=utf8mb4', 'web', getenv('WPLAB_PW'),
    [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION, PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC]);
function h($s) { return htmlspecialchars((string)$s, ENT_QUOTES, 'UTF-8'); }
```

**index.php**

```php
<?php
require 'db.php';
session_start();
$_SESSION['key'] ??= bin2hex(random_bytes(16));            // stops forged forms (CSRF)
$subjects = ['DBT', 'AOS', 'COT', 'WPD', 'MBD'];
$error = '';
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $name = trim($_POST['name'] ?? '');
    $sub = $_POST['subject'] ?? '';
    $stars = (int)($_POST['stars'] ?? 0);
    $note = trim($_POST['note'] ?? '');
    if (!hash_equals($_SESSION['key'], $_POST['key'] ?? '')) $error = 'Open the form again.';
    elseif ($name === '' || mb_strlen($name) > 40)           $error = 'Give your name.';
    elseif (!in_array($sub, $subjects, true))                $error = 'Choose a subject.';
    elseif ($stars < 1 || $stars > 5)                        $error = 'Give 1 to 5 stars.';
    else {
        $q = $pdo->prepare('INSERT INTO feedback (name, subject, stars, note) VALUES (?, ?, ?, ?)');
        $q->execute([$name, $sub, $stars, mb_substr($note, 0, 200)]);
        header('Location: index.php');                       // a refresh will not save twice
        exit;
    }
}
$avg = $pdo->query('SELECT subject, COUNT(*) n, ROUND(AVG(stars), 1) a FROM feedback GROUP BY subject ORDER BY a DESC');
$last = $pdo->query('SELECT name, subject, stars, note FROM feedback ORDER BY id DESC LIMIT 10');
?>
<!DOCTYPE html>
<html>
<head><meta charset="utf-8"><title>Course feedback</title>
<style>body{font-family:Arial;margin:20px} td,th{border:1px solid #999;padding:6px} table{border-collapse:collapse}</style></head>
<body>
<h2>Course feedback</h2>
<?php if ($error): ?><p style="color:red"><?= h($error) ?></p><?php endif ?>
<form method="post">
  <input type="hidden" name="key" value="<?= h($_SESSION['key']) ?>">
  Name <input name="name">
  Subject <select name="subject"><?php foreach ($subjects as $s): ?><option><?= $s ?></option><?php endforeach ?></select>
  Stars <input name="stars" type="number" min="1" max="5">
  Note <input name="note"> <button>Send</button>
</form>
<h3>Average</h3>
<table><tr><th>Subject</th><th>Answers</th><th>Stars</th></tr>
<?php foreach ($avg as $r): ?><tr><td><?= h($r['subject']) ?></td><td><?= $r['n'] ?></td><td><?= $r['a'] ?></td></tr><?php endforeach ?>
</table>
<h3>Latest</h3>
<?php foreach ($last as $r): ?>
<p><b><?= h($r['name']) ?></b> on <?= h($r['subject']) ?>: <?= str_repeat('★', $r['stars']) ?> <?= h($r['note']) ?></p>
<?php endforeach ?>
</body>
</html>
```

**How to run.** Copy the two PHP files to a folder in htdocs of XAMPP and open http://localhost/feedback/. Or, without Apache: set WPLAB_PW and type `php -S localhost:8090` in the folder.

**Sample output**

```shot
php.webp
Averages by subject and the latest answers
```

**Safety in this program.**

| Danger | What we do |
|---|---|
| SQL injection | prepare and execute with ? |
| XSS: tags typed in a field | h() before showing |
| Forged form (CSRF) | secret key in the session and in the form |
| Saved twice by refresh | redirect after POST |
| Password in the program | taken from the environment |

**Viva questions.**

1. *What is LAMP?* Linux, Apache, MySQL, PHP: open source tools used together.
2. *GET, POST and REQUEST_METHOD?* The same page shows the form for GET and saves for POST.
3. *What does header('Location: ...') do?* It tells the browser to open that page.
4. *PDO and mysqli?* PDO works with many databases, mysqli only with MySQL and MariaDB.
