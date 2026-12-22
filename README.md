# Python Security Projects

Small Python projects I am building while studying cybersecurity, to turn
course concepts into working tools.

## Password strength checker

`password_checker.py` checks a password entered in the terminal and reports
**every** problem it finds at once, instead of stopping at the first one.

A password must:

- be at least 12 characters long
- contain at least one digit
- contain an uppercase letter
- contain a lowercase letter
- contain a special character

It keeps asking until the password passes all five checks.

It also rejects passwords found in `common_passwords.txt`, a list of
commonly used passwords loaded from a file — so even a long password like
`qwerty123456` is refused. If the list file is missing, the checker warns
and keeps running without that check instead of crashing.

### Run it

    python password_checker.py

### Example

    Enter your password: maherdsadwadasds@husd
    Password has the following problems:
    - Password must contain at least one digit
    - Password must contain an uppercase letter

    Enter your password: Maherdsadwadasds@husd2
    Password is valid

### What I practised

Functions and return values, loops, lists, conditionals, user input with
`input()`, character checks with `isdigit()` / `isupper()` / `islower()`,
and Python's built-in `string.punctuation`.

### Socket basics (`socket_basics.py`)
Resolves hostnames to IP addresses with DNS and checks whether TCP
ports are open on localhost using `connect_ex` with a 1-second timeout.
Only ever run against systems I own or a lab.

## Coming next

- A localhost port scanner that checks a whole range of ports