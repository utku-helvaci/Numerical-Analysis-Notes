# MATH373 – Numerical Analysis for Engineers (EMU, 2026-27 Fall)

**Website:** https://utku-helvaci.github.io/Numerical-Analysis-Notes/: read the notes of every topic in the browser, on a phone too. No GitHub account is needed, so this is the link to share with classmates.

Everything for the course, one folder per topic. Each topic folder contains:

- `NN_<Topic>_Lecture_Notes.pdf`: lecture notes written for this topic. **Begin with Section 0, "Start here"**: the idea with a picture, a table of every symbol, and a tiny slow example. Right after it comes **"Simple formulas"**: every method as one formula, with wavy lines naming the important parts and **Err:** for the error. Yellow "In plain words" boxes explain the hard formulas. (Contents: theory, step-by-step methods, the worked examples from class and the LMS with every number re-computed, exam tips, MATLAB, calculator steps, and a formula sheet)
- `LMS_Materials/`: the files posted on the LMS (courses 3127 and 3129), downloaded 8 Dec 2026; the two Topic 8 files on 20 Dec 2026
- `Class_Photos/`: the whiteboard and projector photos taken in class for that topic
- `MATLAB/` (Topics 1–7): the lab's M-files for that topic, from the Math252 course archive
- `Earlier_Years/` (Topics 3, 4, 5, 6, 8): useful board photos and handouts from 2008–2024

| Folder | Topic | LMS files | Class photos |
|---|---|---|---|
| `00_Course_Info` | Course outline (`.doc` and a `.pdf` copy), midterm announcement, midterm exercise sheet, `Past_Exams/` (MATH373 finals, midterms, lab quizzes), `Exercises_and_Lab_Practice/`, and `Math252_Practice/` (older EMU papers that cover this course's topics) | 3 | – |
| `01_Nonlinear_Equations` | Locating roots, bisection, false position, fixed point, Newton, secant | 4 | 6 (10 Nov) |
| `02_Nonlinear_Systems` | Fixed-point (α, β, γ, δ) and Newton's method for systems | 3 | – |
| `03_Linear_Systems` | LU (Crout/Doolittle), Cholesky, Jacobi, Gauss–Seidel | 3 | 2 (9 Nov lab, 21 Dec lab revision) |
| `04_Interpolation` | Lagrange, error bounds, Newton divided differences, MATLAB lab | 2 | 6 (9 Nov, 23 Nov lab, 21 Dec lab revision) |
| `05_Curve_Fitting` | Least squares line/parabola, power fit, data linearization | 6 | 27 (16, 20, 23 Nov) |
| `06_Numerical_Differentiation` | Difference formulas, truncation/round-off error, optimum h, MATLAB lab | 4 | 35 (27, 30 Nov, 21 Dec lab revision) |
| `07_Numerical_Integration` | Trapezoidal, Simpson 1/3 and 3/8, composite rules, choosing M and h, MATLAB lab | 4 | 22 (4, 7, 11, 14 Dec, including the 14 Dec lab quiz; 21 Dec lab revision) |
| `08_Initial_Value_Problems` | Euler (taught 14 Dec); Heun and RK4 (taught 18 Dec); revision 21 Dec; RK2 is excluded this year | 2 (added 20 Dec) | 17 (14, 18, 21 Dec) |

The "Student Friendly" PDF from course 3129 is entirely Chapter 1, so it is in `01_Nonlinear_Equations/LMS_Materials/`.
The course outline and the midterm exercise sheet were posted in both LMS courses as identical files, so one copy of each is kept.

## Simple formulas

`00_Course_Info/Simple_Formulas.pdf` (21 pages) has every method of the course as one formula in one piece, in the style of `example_simple_lagrange_formula_enough_to_solve_questions.jpg` and `even_better_example_of_lagrange_polynomial_formula_i_want.jpg`: a wavy line under a part, with an arrow from a short label, says what that part is (for example M), and **Err:** marks the error formula. Each box ends with one example and its answer. Newton's divided-difference table is drawn as a zig-zag, as in `perhaps beter way to show Newton divided difference table.jpg`: each entry comes from the two entries on its left, and the top edge holds the numbers of the formula. In Topics 3, 4, 6, 7 and 8 the formulas come in two forms: compact, to read directly, and written out, with numbers. The same boxes are the "Simple formulas" section of each topic's notes.

- Counters are **i** and **j** everywhere in the notes (k only as a third counter in LU and Cholesky). The slides and exams use other letters; each topic's "How to read" line says which: k for i in Topics 4–8 (but n for i in RK4), x_n for x_i in Topic 1, N for n in Topic 4, x^(n) and x^(n+1) for x^old and x^new in Topic 3. In RK4, k₁…k₄ are names of slopes, not counters.
- In Topic 4, n is the number of points minus 1; in Topic 5, N is the number of points; in Topic 7, n is the number of strips (trapezoidal M = n, Simpson 2M = n); in Topic 8, n is the number of steps.
- Every example answer in these boxes was recomputed by running the formula exactly as written, with i and j loops. The general LU formula was also checked on Crout, Doolittle and the u_ii = 2 exam variant.

## Calculator steps

`00_Course_Info/Calculator_Steps.pdf` has every method as short lines for a calculator with the memories A B C D E F x y z (Casio fx-991CW / fx-570CW). The same steps are in the "Calculator steps" section of each topic's notes.

- Each line says what to type and which memory to store it in. Shaded lines are the ones to repeat. Example numbers next to each line show what the screen should say.
- All step lists were run in a nine-memory simulator, and they give the class and past exam answers. They were not tried on the real calculator.
- The menu names come from Casio's online fx-570CW/991CW manual.

## Past finals at a glance

Solved step by step in the "Past MATH373 exam questions" section of each topic (Topic 8: "Past final exam questions").

| Final | Curve fit + E₂ | Derive a difference formula, find h | Integral with an error bound | IVP | Other |
|---|---|---|---|---|---|
| Fall 2015-16 | y = Ce^(Ax) | – | Trapezoidal, 8x³ − 3x | Euler | Newton polynomial for ln x |
| Spring 2020-21 | y = Cxe^(−Dx) | 3-point backward f′ | Simpson, 1/(5 − x) | Heun | – |
| Summer 2020-21 | y = 30/(1 + Dx^A) | 4-point backward f″ | Simpson, 1/(1 − 2x) | Heun | – |
| Fall 2021 | – | 3-point forward f′ | Trapezoidal, 12.5·f·f′ | Heun | Newton polynomial for 2^x |
| Fall 2023-24 | y = Ax² + B/x | 3-point forward f′ (as Fall 2021) | Trapezoidal, 12.5·f·f′ (as Fall 2021) | RK2 (Ralston) | – |
| Spring 2023-24 | y = Ce^(−Ax) | 3-point backward f′, 2x² − x | Trapezoidal, 25(x³ + x − 3) | Heun (as Spring 2020-21) | – |
| Make-up, Fall 2008 | – | 5-point f′ | Simpson + trapezoidal (h given) | RK2 (midpoint) | Newton's method for a root |

This year's Lesson 9 slides (Topic 8 `LMS_Materials/`) end with three exam questions: the Spring 2020-21 Heun question (also asked in Spring 2018-19), the trapezoidal rule for ∫(16x³ + 40x)dx with error ≤ 0.5, and the 3-point backward f′ with the best h for 2x³ − 3x. All three are solved in the notes (Topics 8, 7, 6). RK2 (the 2008 make-up and Fall 2023-24) is excluded this year; the notes also solve the Fall 2023-24 RK2 equation with Heun and RK4.

Both 2023-24 finals mostly reuse older questions: seven of their eight questions are a class example, an earlier final or a CHAPTER past-exam question. Only the Fall 2023-24 RK2 equation is new. `Past_Exams/Final 2023-24 Fall (with solutions).pdf` is made from phone photos; a strip with another sheet's handwriting was cropped off pages 1 and 3.

In 2024-25 the announced final topics were curve fitting, differentiation, composite Simpson/trapezoidal and initial value problems only (`Past_Exams/Final exam topics 2024-25.jpg`). Check this year's announcement, because older finals also had interpolation.

## Corrections found while checking the material

The notes use the corrected values and point out each of these where it occurs.

- **Curve fitting, board of 23 Nov (y = Cxe^(−Dx))**: the x = 0.4 row used XY = −0.25 (should be −0.16), and ΣY was written as −0.600 (should be −0.900). The board answer y = 2.718·x·e^(−3.998x) is wrong; the correct fit is y ≈ 0.9999·x·e^(−0.9998x), i.e. the data are y = xe^(−x).
- **Curve fitting, `Exercise 1 solution.jpg`**: ΣXₖ was added as 31.1799 instead of 32.1799. The correct fit is y = 2.0005√x − 3.0113/x² with E₂ = 0.0055 (the photo has 1.8904, −1.9248 and 0.4641).
- **Curve fitting, least-squares parabola slide**: every Cramer determinant is printed at ¼ of its true value (Δ = 13112, not 3278). The final A, B, C are still correct.
- **Differentiation slides**: f′(π/4) ≈ 0.70741 (the board and CHAPTER 6 agree); the typed slide shows 0.7024.
- **Integration**: ∫₂.₁^3.1 dx/x² with M = 4 gives T = 0.154382, not 0.15437675. The "final exam 2018" trapezoid gives 24.25, not 24.2575. The differentiation exercise in `exercise1-2last lecture.pdf` gives f′(2) ≈ 20.9946, not 20.9972.
- **Nonlinear systems, Newton slide example**: x₁ = 3.795045 was rounded to 3.7951 (should be 3.7950). That rounding is why the slide's second iteration shows an error of 1.86×10⁻³; the true residual is about 10⁻⁸.
- **Fixed-point class example (ε = 0.05)**: the successive-error test stops at x₃ = 1.29624, but the residual test needs one more step (|f(x₃)| = 0.063 > 0.05).
- **Initial value problems, board of 14 Dec and `CHAPTER -8 IVP.pdf` p. 5 (y′ = 4e^(0.8t) − 0.5y)**: y₂ is 11.40216371, not 11.40220371, so the error is 3.44175820, not 3.44171819. The PDF carries the slip on: y₃ = 25.51321155 and y₄ = 56.84931130 (not 25.51323155 and 56.84932130).
- **Initial value problems, board of 18 Dec (RK4, y′ = y − t² + 1)**: y₂ is 1.21407621. The board has 1.21408765, which is the exact value written in the wrong place. The error on the board, 1.14×10⁻⁵, is right, and `CHAPTER -8 IVP.pdf` (p. 20) has the right y₂.
- **Past papers and solved sheets**: "Exercises for the midterm" Q2 has a decimal slip in J⁻¹, so its first Newton step is wrong (correct: (1.222818, 1.826573)). "Exercises for the final" Q2, way 2, adds ΣXY wrongly (correct: A = 1.9244, B = 1.4956, E₂ = 0.568). Final Fall 2021 Q4: y₂ = 1.36467, not 1.36446. Final Spring 2020-21 Q2: y₂ = 1.8557, not 1.8559. Final Spring 2023-24 Q1: E₂ = 0.0104, not 0.0201 (0.0036² is written as 1.296×10⁻³, and e at x = 2 is −0.0151, not 0.0122). Final Spring 2023-24 Q4 (the same Heun question): step 2 starts from p₂ instead of y₁, so it gets 1.7838; the right y₂ is 1.8557. Make-up 2008 Q3: the "given" y(0.05) = 0.4480 is impossible (it is 1.165).
- **Handwritten error analysis 2024-25** (`06/Earlier_Years`): the last example leaves "h = ?". No h satisfies it: the smallest possible error bound is 2.1×10⁻³, above the required 10⁻⁴.
- **Lab quiz of 14 Dec**: in Q4, √(x−2) is imaginary on [0.2, 0.7], so MATLAB returns a complex number. In Q5, the data points do not lie on the given function (f(1) = 3.8415, the table has 0.2342). The lab's `Lagrange` uses the table and `newinterpol` uses the function, so they print different polynomials.
- Several slide residuals and iterates differ in the 3rd–4th decimal only because of intermediate rounding (e.g. Jacobi ‖R⁽²⁾‖∞ = 1.642857, not 1.649).

## MATLAB lab files

These came from `Documents/okul genel/373/math252_opencourses_archive` (the originals there are unchanged). They match the file names used in the labs, but they date from 2019-20, so the copy on the lab computers could differ slightly. All of them were run in GNU Octave and reproduce the class results.

- `simpson(a,b,M)` uses 2M subintervals; `trapezoidal(a,b,M)` uses M.
- `newinterpol(X)` takes its values from `funcx.m`, not from a Y table.
- `numericalDiff(h,x0)` asks for 1–4. Choice 4, "higher order", is the **second derivative**. In Octave, run `pkg load symbolic` first.
- Changed in the copies here: the first line of `newinterpol.m` (it had a stray line break), and `num2str(...,10.5)` became `num2str(...,10)` in the five root finders (Octave stops with an error on 10.5).

`Math252_Practice/` has the numerical half of Math252: the Fall 2018-19 final, two Quiz 2 papers, exercise sheets 4 and 5, the lab exercise sheet and a 2019 lab quiz. The answers are in each topic's "Extra practice" section; exercise sheet 4 repeats questions from the midterm sheet. The rest of the archive is complex analysis and was left out.

## Material from earlier years

Copied from `Documents/okul genel/373` (the originals there are unchanged; some files were renamed here so the names say what they are).

- The 2024-25 LMS slides are the same as this year's, word for word, so they were not copied. The exception is the differential equations handout, in `08_Initial_Value_Problems/Earlier_Years/`: its pages 1–7 are this year's Lesson 9 slides, and pages 8–10 are RK2, which is excluded this year.
- Ten board photos from April 2024 (from `imgs/`) were added on 20 Dec: the change-of-variables table in `05_Curve_Fitting/Earlier_Years/`, and nine photos of two complete "derive the formula, find the best h" answers (central f′ and central f″) in `06_Numerical_Differentiation/Earlier_Years/`. Both answers are written out in the Topic 6 notes. A short description was added to each file name.
- Your 2022 homework (`pastpapers & questions/all hw so far.txt`) is solved in the "Extra practice" sections: HW1–HW3 in Topic 1, HW4 and HW6 in Topic 3. The `.txt` files themselves were not copied.
- Not copied: `extra/`. It holds four PDFs from other universities (MIT, NIT Durgapur, METU, MCS 471) and two pages of your own handwritten notes (RK4 from 24 May 2024, Newton interpolation).
- The 2022-23 slide decks cover the same theory and examples as this year's slides and were also left out.
- The official lab quiz answers (Lab Quiz 1-A and 1-B) are reproduced exactly by the files in the `MATLAB/` folders.

## Notes about the LMS files

- `02_Nonlinear_Systems/LMS_Materials/NON syst.pdf`: pages 4–6 are empty in the original upload (the handwriting is on pages 1–3 only).
- Some Word-generated PDFs print warnings in a few viewers. The downloaded files are byte-for-byte identical to the LMS copies (SHA-256 checked), so this comes from the originals.
- The LMS section "Initial Value Problems" was empty on 8 Dec 2026. On 20 Dec it had two files, both now in `08_Initial_Value_Problems/LMS_Materials/`: `CHAPTER -8 IVP.pdf` (23 pages: Euler, Heun, RK4, RK4 practice questions, all solved step by step) and `Num DIFFERENTIAL EQUATIONS(lesson9rk2exclude).pdf` (the 9 lecture slides with the lecturer's handwriting). Nothing else on either course page had changed since 8 Dec, and the announcements forum was empty.
- **RK2 is excluded this year**: the slide file is named "rk2exclude", and Chapter 8 has no RK2 part. Section 5 of the Topic 8 notes is kept only for older exam questions.
- **Two versions of RK4 are in use, both official this year.** Board (18 Dec), Chapter 8 and Exercises 4: the k's are plain slopes and h/6 is in front. Lesson 9 slides and the solved "Exercises for the final" (Q4): h is inside every k and 1/6 is in front. Both give the same y. The notes, formula sheet and calculator steps use the board/Chapter 8 version and show the other one in a box.
- The photos from 18 Dec are the files named `WhatsApp Image 2026-12-20 …` in `08_Initial_Value_Problems/Class_Photos/`. They were sent on 20 Dec; the projector clock in them shows 18 Dec.
- The photos from 21 Dec (`IMG_20261221_…`) are from the revision. The lecture revised one Heun and one RK4 question, each with the exact solution and the error, and the board wrote c₁…c₄ for the RK4 slopes (Topic 8). The lab went through the lab revision sheet for Quiz II (Labs 3–7). Each lab question is solved in its topic's notes (Topics 3, 4, 6 and 7). The data of the Lab 5 question (a degree-5 least-squares fit) is not on the photos.

## Editing or rebuilding the notes

The LaTeX sources are in `_notes_source/` (one `.tex` per topic plus the shared style `math373notes.sty`). The calculator steps are in `calc_01.tex` to `calc_08.tex`; both the topic notes and `calculator_steps.tex` use them, so after editing one, rebuild everything. The "Start here" sections are `start_01.tex` to `start_08.tex`, and the "Simple formulas" sections are `simple_01.tex` to `simple_08.tex` (also used by `simple_formulas.tex`); `find_M.tex` (how to find the maximum of a derivative) is shared by Topics 4, 6 and 7.
To rebuild after an edit (needs TeX Live), run `./build.sh` for all topics, the calculator sheet and the formula sheet or `./build.sh 05_curve_fitting.tex` for one; the PDF is copied into the topic folder.
`fix_titles.py` wraps box titles in braces, which you need if a title contains `]`.

Page breaks: a box (example, method, tip, …) that does not fit on the rest of a page moves whole to the next page. Only a box taller than a page may be split, and `build.sh` then prints a note with its title. A single line of a paragraph is never left alone at the bottom or top of a page.

The website is `index.html` plus the folder `notes/` (one reading page per PDF, each page as a picture). `_notes_source/make_site.py` makes them from the PDFs (needs PyMuPDF), and `build.sh` runs it after building. After rebuilding, commit `index.html` and `notes/` together with the PDFs.
