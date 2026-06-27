# EPP ZEW 2026 - In-Class Exercises 7

In this in-class exercise we cover pre-commit hooks and testing. For the part on
pre-commit hooks, you will work in the repository you created last week. For the part on
testing you will work in this repository.

There is no notebook, all tasks are listed here.

______________________________________________________________________

## Part 1: Pre-commit hooks

For this part you will work in your **repository from the previous sessions**.

- Copy the file `.pre-commit-config.yaml` into the root folder of the project repository
  you created last time.
- Execute `pre-commit install` in a terminal that is open in the root of the project
  repo.
- Type `pre-commit run --all-files`. Unless you have been very careful with formatting
  last week, this will reformat a few files.
- Commit all the files that have been changed. Push.

______________________________________________________________________

## Part 2: Testing

For this part you will work in **this repository**.

### Task 1: Pre-commits

Open a shell in the root folder of this repository and type `pre-commit install`.

### Task 2

Write several tests for the `is_prime` function in the file `prime_number.py`.

- Are there any special cases you should include in your tests?
- Remember the naming conventions for tests

Run all the tests from your shell.

Commit and make sure all pre-commit hooks pass.

### Task 3

Discuss in your group why the `is_prime` function is a very good candidate for unit
tests. Be prepared to discuss this in the plenary session later.

### Task 4

Copy at least three functions you wrote last week into a file called
`data_management.py` and write at least one test case per function.

Run all the tests from your shell.

Commit and make sure all pre-commit hooks pass.

______________________________________________________________________

## Part 3: Final projects

- Create a GitHub repository for your final project
- Run the cookiecutter setup for the project templates and connect the template with the
  repo you just created
- Start to work on your project until the end of the class.
