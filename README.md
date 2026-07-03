# EPP ZEW 2026: Exercises for session 7

In this in-class exercise we cover pre-commit hooks and testing. For the part on
pre-commit hooks, you will work in the repository you created last week. For the part on
testing you will work in this repository.

There is no notebook, all tasks are listed here.

> **Note: `prek` instead of `pre-commit`.** We now use `prek`, a faster drop-in
> replacement for `pre-commit` that reads the same `.pre-commit-config.yaml`. The
> screencast still demonstrates `pre-commit`; the commands are identical, so wherever it
> shows `pre-commit`, type `prek`. If `prek` is not already available in your
> environment, install it once with `pixi global install prek`.

______________________________________________________________________

## Part 1: Pre-commit hooks

For this part you will work in your **repository from the previous sessions**.

- Copy the file `.pre-commit-config.yaml` into the root folder of the project repository
  you created last time.
- Execute `prek install` in a terminal that is open in the root of the project repo.
- Type `prek run --all-files`. Unless you have been very careful with formatting last
  week, this will reformat a few files.
- Commit all the files that have been changed. Push.

______________________________________________________________________

## Part 2: Testing

For this part you will work in **this repository**.

### Task 1: Pre-commits

Open a shell in the root folder of this repository and type `prek install`.

### Task 2

Write several tests for the `is_prime` function in the file `prime_number.py`.

- Are there any special cases you should include in your tests?
- Remember the naming conventions for tests

Run all the tests from your shell.

Commit and make sure all hooks pass.

### Task 3

Discuss in your group why the `is_prime` function is a very good candidate for unit
tests. Be prepared to discuss this in the plenary session later.

### Task 4

Copy at least three functions you wrote last week into a file called
`data_management.py` and write at least one test case per function.

Run all the tests from your shell.

Commit and make sure all hooks pass.

______________________________________________________________________

## Part 3: Final projects

- Create a GitHub repository for your final project
- Set up a project from the econ project templates and connect it with the repo you just
  created. Follow the
  [Installing the template](https://econ-project-templates.readthedocs.io/en/stable/preparing-your-system/#installing-the-template)
  and
  [Renaming the project](https://econ-project-templates.readthedocs.io/en/stable/customising-the-template/#renaming-the-project)
  sections of the documentation.
- Start to work on your project until the end of the class.
