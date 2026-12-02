---
id: "navedtra_14142_1986-08"
designation: "NAVEDTRA 14142"
title: "Mathematics, Introduction to Statistics, Number Systems and Boolean Algebra"
edition_date: "1986-08-01"
status: "superseded"
branch: "navy"
pub_type: "NAVEDTRA"
collection: "recent-archive"
family: "Training & Courses"
group: "Leadership & Training"
category: "leadership-training"
distribution_statement: "DISTRIBUTION STATEMENT A: Approved for public release; distribution is unlimited. NONRESIDENT TRAINING COURSE August 1986 Mathematics, Introduction to Statistics, Number Systems and Boolean Algebra NAVEDTRA 14142 DISTRIBUTION STATEMENT A: Approved for public release; distribution is unlimited."
pdf: "https://files.trex-arms.com/pdf/navy/legacy/navedtra/navedtra_14142_1986-08.pdf"
library: "https://www.trex-arms.com/doctrine-library?pub=navedtra_14142_1986-08"
---

> Text-only Markdown of *NAVEDTRA 14142 Mathematics, Introduction to Statistics, Number Systems and Boolean Algebra*, from the T.REX ARMS Field Manual Vault EPUB edition; illustrations are omitted (captions kept). Original PDF: https://www.trex-arms.com/doctrine-library?pub=navedtra_14142_1986-08

# NAVEDTRA 14142 — Mathematics, Introduction to Statistics, Number Systems and Boolean Algebra

### NONRESIDENT TRAINING COURSE

**Although the words "he," "him," and "his" are used sparingly in this course to enhance communication, they are not intended to be gender driven or to affront or discriminate against anyone.**

### COMMANDING OFFICER NETPDTC 6490 SAUFLEY FIELD ROAD PENSACOLA FL 32509-5237

7 Aug 2002

ERRATA \#1

Specific Instructions and Errata for Nonresident Training Course

- 1\. No attempt has been made to issue corrections for errors in typing, punctuation, etc., which do not affect your ability to answer problems/questions.
- 2\. In the assignment portion of the course, a question with no choices is a True/False question. For True/False questions, answer 1 for True and 2 for False.

# PREFACE

By enrolling in this self-study course, you have demonstrated a desire to improve yourself and the Navy. Remember, however, this self-study course is only one part of the total Navy training program. Practical experience, schools, selected reading, and your desire to succeed are also necessary to successfully round out a fully meaningful training program.

**COURSE OVERVIEW** : In completing this nonresident training course, you demonstrate an understanding of the following subjects: numbering systems used in digital computers and computer programming; Boolean algebra: binomial theorem; statistics, statistical inference, matrices, and determinants; and calculus.

**THE COURSE** : This self-study course is organized into subject matter areas, each containing learning objectives to help you determine what you should learn along with text and illustrations to help you understand the information. The subject matter reflects day-to-day requirements and experiences of personnel in the rating or skill area. It also reflects guidance provided by Enlisted Community Managers (ECMs) and other senior personnel, technical references, instructions, etc., and either the occupational or naval standards, which are listed in the *Manual of Navy Enlisted Manpower Personnel Classifications and Occupational Standards* , NAVPERS 18068.

**THE QUESTIONS** : The questions that appear in this course are designed to help you understand the material in the text.

**VALUE** : In completing this course, you will improve your military and professional knowledge. It can also help you study for the Navy-wide advancement in rate examination. If you are studying and discover a reference in the text to another publication for further information, look it up.

*1986 Edition*

Published by NAVAL EDUCATION AND TRAINING PROFESSIONAL DEVELOPMENT AND TECHNOLOGY CENTER

> **NAVSUP Logistics Tracking Number 0504-LP-026-7970**

### Sailor's Creed

**"** I am a United States Sailor.

I will support and defend the Constitution of the United States of America and I will obey the orders of those appointed over me.

I represent the fighting spirit of the Navy and those who have gone before me to defend freedom and democracy around the world.

I proudly serve my country's Navy combat team with honor, courage and commitment.

I am committed to excellence and the fair treatment of all."

# CHAPTER 1 SEQUENCE AND SERIES

A collection or set of numbers, arranged in order, according to some pattern or law, so that one number can be identified as the first and another as the second, and so forth, is referred to as a sequence. The word sequence is sometimes replaced by the word progression, but we will use sequence. The set of natural numbers forms a sequence; that is, 1, 2, 3, ... is a sequence. Each number in the sequence is called a term, and we will represent the first term of a sequence by the letter (a) and the last term by the letter $(\ell)$ .

### ARITHMETIC SEQUENCES

An arithmetic sequence is a sequence in which each term may be determined from the preceding term by the addition of a constant. This constant, called the common difference, is designated by the letter (d) and will maintain the same value throughout the sequence.

An arithmetic sequence, then, may be indicated by a, a + d, a + 2d, a + 3d, ..., a + (n - 1)d, where there are n terms in the sequence. In the sequence

the common difference (d) is 4. The first term (a) is -1; therefore, the second term is

$$ a + d = -1 + 4 = 3 $$

The third term is

$$ a + 2d = -1 + 2(4) = 7 $$

and the fourth term is

$$ a + 3d = -1 + 3(4) = 11 $$

EXAMPLE: Find the next three terms in the sequence 5, 9, 13, ...

SOLUTION: The first term (a) is 5 and the difference (d) is 4; therefore, write

$$ a = 5 $$

$$ d = 4 $$

then, the fourth term is

$$ a + (n - 1)d = 5 + (4 - 1) 4 $$  
= 17 the fifth term is

$$ a + (n - 1)d = 5 + (5 - 1) 4 $$  
= 21 and the sixth term is

$$ 5 + (6 - 1) 4 = 25 $$

We are often interested in finding a specific term of a sequence. We usually refer to this term as the nth term. In cases where the nth term is the last term of a sequence, we write

$$ \ell = a + (n - 1)d $$

In this formula there are four unknowns. If we know any three of them, we may find the fourth. EXAMPLE: Find the 20\<sup\>th\</sup\> term of the sequence

SOLUTION: We know that

$$ a = 1 $$

$$ d = 2 $$

$$ n = 20 $$

$$ \ell = a + (n - 1)d $$  
= 1 + (20 - 1)2  
= 39

Notice that we let the n\<sup\>th\</sup\> (20\<sup\>th\</sup\>) term be the last term.

EXAMPLE: Find the number of terms in a sequence if the last term is 37, the difference is 5, and the first term is -13.

SOLUTION: We know that

$$ a = -13 $$ $$ d = 5 $$ $$ \ell = 37 $$

We solve

$$ \ell = a + (n - 1)d $$

for n by writing

$$ \ell = a + (n - 1)d $$ $$ \ell - a = (n - 1)d $$ $$ \frac{\ell - a}{d} = n - 1 $$ $$ \frac{\ell - a}{d} + 1 = n $$

By substitution

$$ n = \frac{\ell - a}{d} + 1 $$ $$ = \frac{37 - (-13)}{5} + 1 $$ $$ = \frac{50}{5} + 1 $$ $$ = 10 + 1 $$ $$ = 11 $$

There are cases where we desire the first term of a sequence when only two terms are known.

EXAMPLE: What is the first term of the sequence if the third term is 8 and the sixth term is 20?

SOLUTION: We write

and consider a sequence where

$$ a = 8 $$

$$ \ell = 20 $$

$$ n = 4 $$

$$ 20 = 8 + (4 - 1)d $$

$$ d = \frac{20 - 8}{3} $$ $$ = 4 $$

Now consider a sequence where

$$ \ell = 20 $$

$$ d = 4 $$

$$ n = 6 $$

then write

$$ 20 = a + (6 - 1)4 $$

$$ 20 - 20 = a $$

$$ a = 0 $$

PROBLEMS: Write the next two terms in the following sequences.

- 1\. 18, 21, 24, ...
- 2\. -19, -16, -13, ...
- 3\. $x, x + 2, x + 4, \dots$
- 4\. $\sqrt{2} + 3$ , $\sqrt{2} + 7$ , $\sqrt{2} + 11$ , ...

Find the term asked for in the following sequences.

5\. Seventh term of $-\frac{1}{2}$ , 0, $\frac{1}{2}$ , ...

- 6\. Twenty-fifth term of -19, -10, -1, ...
- 7\. Fifth term of $-6x^2$ , $-2x^2$ , $2x^2$ , ...
- 8\. Which term of -2, 3, 8, ... is 88?

<!-- -->

- 1\. 27, 30
- 2\. -10, -7
- 3\. x + 6, x + 8
- 4\. $\sqrt{2}$ + 15, $\sqrt{2}$ + 19
- 5\. $\frac{5}{2}$
- 6\. 197
- 7\. $10x^2$
- 8\. 19\<sup\>th\</sup\>

### ARITHMETIC MEANS

In the sequence 1, 3, 5, 7, the terms 3 and 5 occur between the first term 1 and the last term 7 and are designated the means. Generally, the terms which occur between two given terms are called the means.

If we are given the first term (a) and the last term ( $\ell$ ) in a sequence of n terms, then there are (n - 2) means between a and $\ell$ . There can be any number of means between two given terms of a sequence, depending on the difference between adjacent terms.

To determine the means of a sequence we use the formula

$$ \ell = a + (n - 1)d $$

EXAMPLE: Insert two arithmetic means between 6 and 12.

SOLUTION: We know

$$ a = 6 $$

$$ \ell = 12 $$

and that there are two means in this sequence; therefore,

$$ n = 4 $$

because the means plus two (the first and last terms) is the number of terms in the sequence. We now determine the difference by writing

$$ \ell = a + (n - 1)d $$

$$ \ell - a = (n - 1)d $$

$$ \frac{\ell - a}{n - 1} = d $$

and by substitution

$$ d = \frac{12 - 6}{4 - 1} $$

$$ d = \frac{6}{3} $$

$$ d = 2 $$

We now add this difference to the first term to obtain the second term and the difference to the second term to obtain the third term as follows:

$$ 6 + 2 = 8 = second term $$

$$ 8 + 2 = 10 = $$ third term and find the means are 8 and 10.

We could also have used the general form of a sequence (a, a + d, a + 2d, a + 3d, ...) and added the difference to the first term to obtain the second term and added two times the difference to the first term to obtain the third term.

If we use the same first and last terms, that is,

$$ a = 6 $$

$$ \ell = 12 $$

but now ask for six means, we still use the same formula

$$ \ell = a + (n - 1)d $$

and in this case the number of terms is the six means plus the first and last term or

$$ n = 8 $$

$$ d = \frac{\ell - a}{n - 1} $$ $$ = \frac{12 - 6}{8 - 1} $$ $$ = \frac{6}{7} $$

and the means are

$$ a + d = 6 + \frac{6}{7} $$ $$ a + 2d = 6 + \frac{12}{7} $$ $$ a + 3d = 6 + \frac{18}{7} $$ $$ a + 4d = 6 + \frac{24}{7} $$ $$ a + 5d = 6 + \frac{30}{7} $$ $$ a + 6d = 6 + \frac{36}{7} $$

The previous examples demonstrate that there can be any number of means between two given terms of a sequence, depending on the number of terms and the difference.

PROBLEMS: Insert the indicated number of means in the following:

- 1\. Three, between 3 and 19
- 2\. Two, between -10 and -4
- 3\. Five, between -2 and 2
- 4\. Two, between the first and fourth terms if the fourth term is six and the seventh term is eleven.
- 5\. A secretary can type 3 words per minute faster for each half-hour she types. If she starts at 8:30 a.m. at the rate of 35 words per minute, how fast is she typing at 10:00 a.m.?

<!-- -->

- 1\. 7, 11, 15
- 2\. -8, -6

3\. $$ -\frac{4}{3} $$ , $-\frac{2}{3}$ , 0, $\frac{2}{3}$ , $\frac{4}{3}$

4\. $$ \frac{8}{3} $$ , $\frac{13}{3}$

5\. 44 words per minute

### ARITHMETIC SERIES

When we add all the terms of a sequence, we call this indicated sum a series. We will use the symbol $S_n$ to designate the indicated sum of n terms of a sequence. To derive a formula for $S_n$ we may write the terms of a series as

$$ S_n = a + (a + d) + (a + 2d) + \cdots + [a + (n - 1)d] $$

Notice that when we had the second term we added the difference to obtain the third term. If we had the third term and desired the second term we would have to subtract the difference. Therefore, if we write the series with the last term first, we subtract the difference for each succeeding term. Then, using $\ell$ to represent the last term, write

$$ S_n = \ell + (\ell - d) + (\ell - 2d) + \cdots + [\ell - (n-1)d] $$

Now add the two equations, term by term, and find

$$ S_n = a + (a + d) + (a + 2d) + \cdots + [a + (n - 1)d] $$

$$ S_n = \ell + (\ell - d) + (\ell - 2d) + \cdots + [\ell - (n - 1)d] $$

$$ 2S_n = (a + \ell) + (a + \ell) + (a + \ell) + \cdots + (a + \ell) $$

where there are n times (a + l). Therefore,

$$ 2S_n = n(a + l) $$

$$ S_n = \frac{n}{2} (a + \ell) $$

Another way of obtaining the formula for $S_n$ is to write the terms of a series as follows:

$$ S_n = a + (a + d) + (a + 2d) + \cdots $$  
+ $(\ell - 2d) + (\ell - d) + \ell$

then reverse the order of the series and combine both equations as follows:

$$ S_n = a + (a + d) + (a + 2d) + \cdots $$  
$+ (\ell - 2d) + (\ell - d) + \ell$  
$S_n = \ell + (\ell - d) + (\ell - 2d) + \cdots$  
$+ (a + 2d) + (a + d) + a$

and find that

$$ 2S_n = (a + \ell) + (a + \ell) + \cdots $$ $$ + (a + \ell) + (a + \ell) + (a + \ell) $$

(a + l) occurs n times which yields

$$ 2S_n = n(a + \ell) $$

$$ S_n = \frac{n}{2} (a + \ell) $$

EXAMPLE: Find the sum of the first 5 terms of the series 2, 6, 10, ....

SOLUTION: We know that

$$ a = 2 $$

$$ d = 4 $$

$$ n = 5 $$

and write

$$ S_n = \frac{n}{2} (a + \ell) $$

Here, we must determine $\ell$ by

$$ \ell = a + (n - 1)d $$  
= 2 + (5 - 1) 4  
= 2 + 16  
= 18

$$ S_n = \frac{n}{2} (a + \ell) $$  
= $\frac{5}{2} (2 + 18)$

$$ S_n = \frac{5}{2} (20) $$ = 50

This may be verified by writing

and adding the terms to find

$$ S_n = 50 $$

**EXAMPLE:** There are eleven pieces of pipe in the bottom row of a stack of pipe which form a triangle. How many pieces of pipe are in the stack?

SOLUTION: We know pipe is stacked as shown.

[Figure, page 15]

We have in our stack eleven pieces of pipe on the bottom row and each row up contains one less piece of pipe. There is one piece of pipe on the top.

Therefore, we write

$$ S_n = \frac{n}{2} (a + \ell) $$ $$ = \frac{11}{2} (1 + 11) $$ $$ = \frac{11}{2} (12) $$

= 66 pieces of pipe in the stack

EXAMPLE: Find the sum of 23 terms of the series -3, 2, 7, ....

SOLUTION: We know that

$$ a = -3 $$

$$ d = 5 $$

$$ n = 23 $$

Write

$$ S_n = \frac{n}{2} (a + \ell) $$

We do not know (, but we do know that

$$ \ell = a + (n - 1)d $$

and by substituting for $\ell$ in the equation for the sum, we have

$$ S_n = \frac{n}{2} (a + \ell) $$  
= $\frac{n}{2} [a + a + (n - 1)d]$  
= $\frac{n}{2} [2a + (n - 1)d]$

Then, using the values we know

$$ S_{n} = \frac{23}{2} [2(-3) + (23 - 1)5] $$ $$ = \frac{23}{2} [-6 + (22)5] $$ $$ = \frac{23}{2} [-6 + 110] $$ $$ = \frac{23}{2} [104] $$ $$ = 23 [52] $$ $$ = 1,196 $$

In some cases we may have to work from the sum of a sequence in order to determine the sequence.

EXAMPLE: Find the first 4 terms of the sequence if

$$ a = 2 $$

$$ \ell = 18 $$

$$ S_n = 200 $$

SOLUTION: We must find d. We write

$$ l = a + (n - 1)d $$

but notice that there are two unknowns; that is, n and d. We then write

$$ S_n = \frac{n}{2} (a + \ell) $$

and by substitution

$$ 200 = \frac{n}{2} (2 + 18) $$

$$ 400 = n (20) $$

$$ 20 = n $$

We again write

$$ \ell = a + (n - 1)d $$

and substitute, then write

$$ 18 = 2 + (20 - 1)d $$

$$ \frac{18-2}{19}=d $$

$$ d = \frac{16}{19} $$

We know that

$$ a = 2 $$

$$ d = \frac{16}{19} $$

Therefore, the first 4 terms are a

$$ a + d $$

$$ a + 2d $$

$$ a + 3d $$

which give

$$ 2 + \frac{16}{19} $$

$$ 2 + \frac{32}{19} $$

$$ 2 + \frac{48}{19} $$

and the first 4 terms are

2, 2 $$ \frac{16}{19} $$ , 3 $\frac{13}{19}$ , 4 $\frac{10}{19}$

PROBLEMS: Find the sum of the sequence having

1\. $$ a = 3 $$ , $\ell = 7$ , $n = 15$

2\. $$ a = -6 $$ , $\ell = 18$ , $n = 6$

3\. $$ a = 7 $$ , $n = 5$ , $d = 2$

4\. $$ d = 6 $$ , $\ell = 32$ , $n = 5$

5\. $$ a = -19 $$ , $d = 3$ , $\ell = -7$

In problems 6 and 7, find the first 4 terms if

6\. $$ a = 6 $$ , $\ell = 14$ , $S_n = 50$

7\. $$ n = 7 $$ , $\ell = 20$ , $S_n = 70$

- 1\. 75
- 2\. 36
- 3\. 55
- 4\. 100
- 5\. -65

7\. 0, 3 $$ \frac{1}{3} $$ , 6 $\frac{2}{3}$ , 10

### GEOMETRIC SEQUENCES

A geometric sequence (or progression) is a sequence (or progression) in which each term is a multiple of any other, with a constant ratio between adjacent terms. This constant, called the common ratio, is designated by the letter r and will maintain the same value throughout the sequence.

A geometric sequence, then, may be indicated by a, ar, $ar^2$ , ... $ar^{(n-1)}$ , where there are n terms in the sequence. The common ratio (r) in a geometric sequence may be determined by dividing any term by its preceding term. The quotient is the common ratio.

In the sequence

the common ratio r is 3. The first term is a and is equal to 2. This may be shown by

$$ a = 2 $$

$$ ar = 2 \cdot 3 $$

$$ ar^2 = 2 \cdot 3^2 $$

If there are n terms in the sequence, then the last term is

Notice that if we considered this sequence to have only three terms then the last term would be

$$ \ell = ar^{(n-1)} $$

$$ = 2 \cdot 3^2 $$

**EXAMPLE:** Find the next three terms in the sequence

SOLUTION: The first term a is 3 and the ratio is

$$ r = \frac{12}{3} $$

Therefore, the fourth, fifth, and sixth terms are

$$ ar^{(4-1)} $$ , $ar^{(5-1)}$ , and $ar^{(6-1)}$

$$ a(r)^{(4-1)} = 3(4)^3 $$  
= 3 \cdot 64  
= 192

$$ a(r)^{5-1} = 3(4)^4 $$  
= $3 \cdot 256$  
= $768$

$$ a(r)^{6-1} = 3(4)^5 $$  
= 3 \cdot 1024  
= 3072

EXAMPLE: Find the last term of the sequence where

$$ a = 3 $$

$$ n = 5 $$

$$ r = 2 $$

$$ \ell = a(r)^{(n-1)} $$ $$ = 3(2)^{5-1} $$ $$ = 3(2)^{4} $$ $$ = 48 $$

EXAMPLE: Find the first term of a sequence if the second term is 6, the third term is 24, and the fourth term is 96.

SOLUTION: We consider the last term as 96 and write

$$ \ell = a(r)^{(n-1)} $$

We desire a, but we do not know r. To find r we divide any term by the preceding term; that is.

$$ \frac{96}{24} = 4 $$

.

or

$$ \frac{24}{6} = 4 $$

and find r to be 4. Substitution yields

$$ 96 = a(4)^{(4-1)} $$

where n is 4 because 96 is the fourth term. Then,

$$ 96 = a(4)^3 $$ $$ = a(64) $$

$$ a = \frac{96}{64} $$ $$ = \frac{3}{2} $$

The sequence is

$$ \frac{3}{2} $$ , 6, 24, 96.

PROBLEMS: Write the first three terms of each sequence if

1\. $$ a = 2 $$ , $r = 5$

2\. $$ a = -3 $$ , $r = \frac{1}{2}$

3\. $$ a = 1 $$ , $r = .01$

Find the last term of each sequence

4\. $$ a = 7 $$ , $n = 5$ , $r = 2$

5\. $$ a = \frac{1}{2} $$ , $n = 4$ , $r = \frac{1}{3}$

6\. 30, 10, $$ 3\frac{1}{3} $$ , ... and $n = 6$

2\. -3, - $$ \frac{3}{2} $$ , - $\frac{3}{4}$

5\. $$ \frac{1}{54} $$

6\. $$ \frac{10}{81} $$

### GEOMETRIC MEANS

In the sequence 5, 15, 45, 135, the terms 15 and 45 occur between the first term 5 and the last term 135 and are designated the means. Generally, the terms which occur between two given terms are called the means.

If we are given the first term (a) and the last term ( $\ell$ ) in a sequence of n terms, then there are (n - 2) means between a and $\ell$ . There can be any number of means between two given terms of a sequence, depending on the common ratio between adjacent terms.

In order that the means between terms in a sequence may be inserted, the common ratio must be known.

To find the means between two terms of a sequence we use the formula

$$ \ell = a(r)^{n-1} $$

EXAMPLE: Insert two means between 3 and 24.

SOLUTION: We consider 3 the first term and 24 the last term and write

There are four terms in the sequence and we write

$$ \ell = a(r)^{n-1} $$

By substitution

$$ 24 = 3(r)^3 $$

$$ \frac{24}{3} = r^3 $$

$$ r^3 = 8 $$

$$ r = 2 $$

Now find the means underlined

$$ a, \underline{ar}, \underline{ar^2}, ar^3 $$

to be

$$ ar = 3 \cdot 2 $$

$$ ar^2 = 3(2)^2 $$

EXAMPLE: Insert a mean between $\frac{1}{2}$ and $\frac{9}{32}$ .

SOLUTION: We consider there are three terms and write

$$ a = \frac{1}{2} $$

$$ \ell = \frac{9}{32} $$

$$ n = 3 $$

$$ \ell = a(r)^{n-1} $$

$$ \frac{9}{32} = \frac{1}{2} (r)^2 $$

$$ r^2 = \frac{9}{32} + \frac{1}{2} $$

$$ r^2 = \frac{9}{16} $$

$$ \mathbf{r} = \pm \sqrt{\frac{9}{16}} $$

$$ r = \frac{3}{4} \text{ or } -\frac{3}{4} $$

We find the mean we desire is the second term and write

$$ ar = \frac{1}{2} \cdot \frac{3}{4} $$ $$ = \frac{3}{8} $$

and the sequence is

$$ \frac{1}{2} $$ , $\frac{3}{8}$ , $\frac{9}{32}$

or

$$ ar = \frac{1}{2} \left( -\frac{3}{4} \right) $$ $$ = -\frac{3}{8} $$

and the sequence is

$$ \frac{1}{2} $$ , $-\frac{3}{8}$ , $\frac{9}{32}$

In cases where only one mean is required, the following may be used. We know the common ratio may be found by dividing any term by the preceding term; that is, if the sequence is a, m, $\ell$ , then the common ratio is either

$$ \frac{\mathbf{m}}{\mathbf{a}} = \mathbf{r} $$

or

$$ \frac{\ell}{m} = r $$

$$ \frac{m}{a} = \frac{\ell}{m} $$

$$ m^2 = a\ell $$

$$ m = \sqrt{al} $$ or $-\sqrt{al}$

In the previous example where we wanted to find the one mean between $\frac{1}{2}$ and $\frac{9}{32}$ we could have written

$$ m = \pm \sqrt{\frac{1}{2} \cdot \frac{9}{32}} $$ $$ = \pm \sqrt{\frac{9}{64}} $$ $$ = \frac{3}{8} \text{ or } -\frac{3}{8} $$

PROBLEMS: Insert the indicated number of means in the sequences.

- 1\. Two, between 3 and 24
- 2\. Two, between $\frac{1}{2}$ and $\frac{1}{54}$
- 3\. One, between 4 and 9
- 4\. Three, between $x^2$ and $x^{10}$
- 5\. Four, between -5 and $\frac{5}{243}$

<!-- -->

- 1\. 6, 12
- 2\. $\frac{1}{6}$ , $\frac{1}{18}$
- 3\. 6 or -6
- 4\. $x^4$ , $x^6$ , $x^8$ or $-x^4$ , $x^6$ , $-x^8$
- 5\. $-\frac{5}{3}$ , $-\frac{5}{9}$ , $-\frac{5}{27}$ , $-\frac{5}{81}$

### GEOMETRIC SERIES

When we add all the terms of a sequence, we call this indicated sum a series. We use the symbol $S_n$ to designate the indicated sum of n terms of a sequence. To derive a formula for $S_n$ we may write the terms of a series as

$$ S_n = a + ar + ar^2 + \cdots + ar^{n-1} $$

then multiply each term of the series by (-r) to obtain

$$ -rS_n = -ar - ar^2 - ar^3 - \dots - ar^{n-1} - ar^n $$

and combine the two equations as follows:

$$ S_n = a + ar + ar^2 + \dots + ar^{n-2} + ar^{n-1} $$ $-rS_n = -ar - ar^2 - \dots - ar^{n-2} - ar^{n-1} - ar^n$ $S_n - rS_n = a$ - $ar^n$

$$ S_n = \frac{a - ar^n}{1 - r} $$ $$ = \frac{a(1 - r^n)}{1 - r}, r \neq 1 $$

EXAMPLE: Find the sum of six terms in the series whose first term is 3 and whose common ratio is 2.

SOLUTION: We know

$S_n(1 - r) = a - ar^n$

$$ a = 3 $$ $r = 2$

$$ n = 6 $$

$$ S_{n} = \frac{a(1 - r^{n})}{1 - r} $$ $$ = \frac{3(1 - 2^{6})}{1 - 2} $$ $$ = \frac{3(1 - 64)}{-1} $$ $$ = \frac{3(-63)}{-1} $$ $$ = \frac{-189}{-1} $$ $$ = 189 $$

In cases where we know the last term, the first term, and the common ratio and desire $\mathbf{S}_{n}$ we could use

$$ S_n = \frac{a - ar^n}{1 - r} $$

but we would first have to determine n.

EXAMPLE: Find the sum of a series if

$$ a = 3 $$ , $r = 4$ , and $\ell = 192$ .

SOLUTION: To find n we write

$$ \ell = ar^{n-1} $$

and by substitution

$$ 192 = (3)(4)^{n-1} $$ $$ \frac{192}{3} = 4^{n-1} $$

$$ 64 = 4^{n-1} $$

$$ 64 = 4^3 $$

$$ 4^3 = 4^{n-1} $$

$$ 3 = n - 1 $$

$$ n = 4 $$

Now

$$ S_{n} = \frac{a - ar^{n}}{1 - r} $$ $$ = \frac{3 - 3(4)^{4}}{1 - 4} $$ $$ = \frac{3 - 768}{-3} $$ $$ = \frac{-765}{-3} $$

In order to decrease the number of operations in the previous example we may write

= 255

$$ S_n = \frac{a - ar^n}{1 - r} $$

$$ ar^n = r(ar^{n-1}) $$

$$ S_n = \frac{a - r(ar^{n-1})}{1 - r} $$

but

$$ ar^{n-1} = \ell $$

$$ S_n = \frac{a - r\ell}{1 - r} $$

The solution to the previous problem would be

$$ S_{n} = \frac{3 - 4(192)}{1 - 4} $$ $$ = \frac{3 - 768}{-3} $$ $$ = \frac{-765}{-3} $$ $$ = 255 $$

PROBLEMS: Find $\boldsymbol{S}_{n}$ in the following series if

- 1\. a = 3, r = 5, and n = 4
- 2\. $a = \frac{1}{2}$ , $r = \frac{1}{3}$ , and n = 3
- 3\. $a = -\frac{1}{3}$ , r = 6, and n = 4
- 4\. a = 4, r = 3, and $\ell = 324$
- 5\. $a = \frac{2}{3}$ , $r = -\frac{1}{2}$ , and $\ell = -\frac{1}{12}$
- 6\. $a = \frac{5}{3}$ , r = 3, and $\ell = 32,805$

<!-- -->

- 1\. 468
- 2\. $\frac{13}{18}$
- 3\. $-86\frac{1}{3}$

<!-- -->

- 4\. 484
- 5\. $\frac{5}{12}$
- 6\. 49,206 $\frac{2}{3}$

### INFINITE SERIES

As previously discussed, a series is the indicated sum of the terms of a sequence. If the number of terms of a series is unlimited, the series is said to be infinite; that is,

$$ 1 + 2 + 4 + \cdots $$

is an infinite series and

$$ 1+2+4+\cdots+n $$

is a finite series because there is a finite number of terms.

When we desire the sum of a geometric series such as

$$ \frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \cdots $$

and we know the number of terms, we use the formula

$$ S_n = \frac{a - ar^n}{1 - r} $$

This formula may be written as

$$ S_n = \frac{a - ar^n}{1 - r} $$

$$ = \frac{a}{1-r} - \frac{ar^n}{1-r} $$

If we increase the number of terms desired, notice that the second term

$$ \frac{ar^n}{1-r} $$

becomes larger if $|\mathbf{r}| > 1$ and becomes smaller if $|\mathbf{r}| \le 1$ .

When the number of terms of a series continues indefinitely, the series is an infinite series. Therefore, in

$$ \frac{ar^n}{1-r} $$

as $n \to \infty$ the term goes to $\infty$ if \|r\| \> 1 and the term goes to zero if \|r\| \< 1. When the term

$$ \frac{ar^n}{1-r} $$

goes to $\infty$ , the sum of the series is not defined. However, if this term goes to zero, we may write the sum of the series as

$$ \lim_{n \to \infty} S_n = \frac{a}{1 - r} - \frac{ar^n}{1 - r} $$ $$ = \frac{a}{1 - r} - 0 $$ $$ = \frac{a}{1 - r} $$

which is the sum of an infinite series when $|r| \le 1$ . We designate the limit of the sum of an infinite series as

$$ S = \frac{a}{1 - r} $$

**EXAMPLE:** Find the sum of the infinite series

$$ \frac{1}{3} + \frac{1}{6} + \frac{1}{12} + \cdots $$

SOLUTION: Determine that

$$ \mathbf{r} = \frac{\frac{1}{6}}{\frac{1}{3}} = \frac{1}{2} $$

$$ S = \frac{a}{1 - r} $$ $$ = \frac{\frac{1}{3}}{1 - \frac{1}{2}} $$ $$ = \frac{\frac{1}{3}}{\frac{1}{2}} $$ $$ = \frac{2}{3} $$

which is the limiting value of the infinite series. EXAMPLE: Find the sum of the infinite series

$$ 7 + \frac{7}{5} + \frac{7}{25} + \cdots $$

SOLUTION: Determine that

$$ \mathbf{r} = \frac{\frac{7}{5}}{7} $$ $$ = \frac{1}{7} $$

$$ S = \frac{a}{1 - r} $$ $$ = \frac{7}{1 - \frac{1}{5}} $$ $$ = \frac{7}{\frac{4}{5}} $$ $$ = \frac{35}{4} $$ $$ = 8\frac{3}{4} $$

PROBLEMS: Find S in the following:

1\. $$ 1+\frac{2}{3}+\frac{4}{9}+\cdots $$

2\. $$ 6+2+\frac{2}{3}+\cdots $$

4\. $$ \sqrt{2} + 1 + \frac{\sqrt{2}}{2} + \cdots $$

ANSWERS:

- 1\. 3
- 2\. 9

3\. $$ \frac{1}{9} $$

4\. $$ 2\sqrt{2}+2 $$

THE nth TERM

In cases where we are given the n\<sup\>th\</sup\> term of a series, it is relatively easy to find other terms from the symbolic definition of the n\<sup\>th\</sup\> term.

**EXAMPLE:** If the n\<sup\>th\</sup\> term of a series is given by

$$ \frac{n}{2n+1} $$

find the first three terms.

SOLUTION: To determine the first term replace n by 1 and for the second term replace n by 2, etc.; that is, the first term is

$$ \frac{n}{2n+1} = \frac{1}{2(1)+1} $$ $$ = \frac{1}{3} $$

and the second term is

$$ \frac{2}{2(2)+1} $$ $$ \frac{2}{5} $$

and the third term is

$$ \frac{3}{2(3)+1} $$ $$ \frac{3}{7} $$

To perform the converse of this type problem, that is, to find the n\<sup\>th\</sup\> term of a given series, is quite different because there are no set rules which may be applied. Also, there may be many formulas which express the n\<sup\>th\</sup\> term of a series.

EXAMPLE: Find the nth term of the series

$$ \frac{1}{2} + \frac{1}{4} + \frac{1}{6} + \cdots $$

SOLUTION: The numerator of the terms remains the same and is 1. The denominator follows a regular pattern of increasing by 2 for each term.

If we write term 1 2 3 4 numerator 1 1 1 1 denominator 2 4 6 8 we see that each term's denominator may be written as

$$ 2 \cdot n $$

Therefore, the nth term for the series is

$$ \frac{1}{2n} $$

and the series may be designated as

$$ \frac{1}{2} + \frac{1}{4} + \frac{1}{6} + \cdots + \frac{1}{2n} + \cdots $$

PROBLEMS: Find the first 3 terms of the series whose $\mathbf{n}^{th}$ term is given by

2\. $$ \frac{1}{n^2+3} $$

3\. $$ \frac{n^2}{n+1} $$

ANSWERS:

1\. $$ 1 + 4 + 9 + \cdots $$

$$ 2. \ \frac{1}{4} + \frac{1}{7} + \frac{1}{12} + \cdots $$

$$ 3. \ \frac{1}{2} + \frac{4}{3} + \frac{9}{4} + \cdots $$

PROBLEMS: Find the n\<sup\>th\</sup\> term of the series

1\. $$ \frac{1}{6} + \frac{2}{7} + \frac{3}{8} + \cdots $$

2\. $$ 1 + \frac{1}{8} + \frac{1}{27} + \cdots $$

3\. $$ 1 + \frac{3}{4} + \frac{5}{9} + \cdots $$

1\. $$ \frac{n}{n+5} $$

2\. $$ \frac{1}{n^3} $$

3\. $$ \frac{2n-1}{n^2} $$

### CONVERGENCE

If we find the sum of the first n terms of an infinite series approaches a finite value as $n \to \infty$ , then we say the series is convergent. If a series is not convergent, then we say it is divergent.

EXAMPLE: Is the infinite series

$$ 1 + \frac{1}{3} + \frac{1}{9} + \cdots $$ convergent?

$$ \lim_{n \to \infty} S_n = S = \frac{a}{1 - r} $$

$$ r = \frac{1}{3} $$

$$ a = 1 $$

$$ S = \frac{1}{1 - \frac{1}{3}} $$

$$ =\frac{1}{\frac{2}{3}} $$

$$ =\frac{3}{2} $$

The limit of the sum of n terms as $n\to\infty$ approaches $\frac{3}{2}$ , therefore the series is convergent.

EXAMPLE: Is the infinite series

$$ \frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \cdots $$ convergent?

$$ S = \frac{a}{1 - r} $$

because this is an infinite geometric series where

$$ a = \frac{1}{2} $$

$$ r = \frac{1}{2} $$

$$ S = \frac{\frac{1}{2}}{1 - \frac{1}{2}} $$

$$ =\frac{\frac{1}{2}}{\frac{1}{2}} $$

The sum has a limit, therefore the series is convergent on 1.

EXAMPLE: Is the infinite series

$$ 3 + 6 + 12 + \cdots $$ convergent?

SOLUTION: Find that

$$ a = 3 $$

$$ r = \frac{6}{3} = 2 $$

Now,

$$ \lim_{n\to\infty} S_n = \frac{a - ar^n}{1 - r} $$

and the sum of the series goes to $\infty$ and the series is divergent.

EXAMPLE: Is the series

$$ 1 + 3 + 5 + \cdots $$ convergent?

SOLUTION: Find that the series is arithmetic and

$$ a = 1 $$

and the nth term is

$$ (2n - 1) $$

Consider the $n^{th}$ term as the last term and write

$$ S_{n} = \frac{n}{2} (a + \ell) $$ $$ = \frac{n}{2} [1 + (2n - 1)] $$ $$ = n^{2} $$

$$ \lim_{n \to \infty} S_n = \infty. $$ Therefore the series is divergent.

PROBLEMS: Determine whether the following series are convergent or divergent.

1\. $$ 3 + 6 + 9 + \cdots + 3n + \cdots $$

2\. $$ 1 + 3 + 9 + \cdots + 3^{n-1} + \cdots $$

3\. $$ 1 + \frac{1}{3} + \frac{1}{9} + \cdots + \frac{1}{3^{n-1}} + \cdots $$

- 1\. Divergent
- 2\. Divergent
- 3\. Convergent

If a series is convergent, its $n^{th}$ term must have zero as its limit. But, if the $n^{th}$ term of a series has a limit of zero as $n \to \infty$ , this does not mean the series is convergent. If the $n^{th}$ term of a series does not have zero as a limit, then the series is divergent. That is, if the limit of the n\<sup\>th\</sup\> term is zero, as $n \rightarrow \infty$ , the series may or may not be convergent.

EXAMPLE: Determine if the series

$$ \frac{1}{3} + \frac{1}{6} + \frac{1}{12} + \cdots + \cdots + \frac{1}{3 \cdot 2^{n-1}} $$ is convergent

SOLUTION: Examine the last term and find that

$$ \lim_{n\to\infty}\frac{1}{3\cdot 2^{n-1}}=0 $$

This is a necessary condition, but we must investigate the series further. We find that the series is geometric with

$$ |\mathbf{r}| < 1 $$

Therefore, we conclude the series converges. EXAMPLE: Determine if the series

$$ 1 + \frac{1}{2} + \frac{1}{3} + \frac{1}{4} + \cdots + \frac{1}{n} + \cdots $$ is convergent.

NOTE: This is a harmonic series. A harmonic series is a series whose reciprocals form an arithmetic series.

SOLUTION: Investigation of the n\<sup\>th\</sup\> term indicates that

$$ \lim_{n\to\infty}\frac{1}{n}=0 $$

We now expand the series by writing

$$ 1 + \frac{1}{2} + \frac{1}{3} + \frac{1}{4} + \frac{1}{5} + \frac{1}{6} + \frac{1}{7} + \frac{1}{8} + \frac{1}{9} + \cdots + \frac{1}{n} + \cdots $$

If we group terms as follows:

$$ \begin{array}{r}
      1 \\
      + \frac{1}{2} \\
      + \frac{1}{3} + \frac{1}{4} \\
      + \frac{1}{5} + \frac{1}{6} + \frac{1}{7} + \frac{1}{8} \\
      + \frac{1}{9} + \frac{1}{10} + \frac{1}{11} + \frac{1}{12} + \frac{1}{13} + \frac{1}{14} + \frac{1}{15} + \frac{1}{16}
  \end{array} $$

we find

$$ 1 > \frac{1}{2} $$ $$ \frac{1}{2} = \frac{1}{2} $$ $$ \frac{1}{3} + \frac{1}{4} = \frac{7}{12} > \frac{1}{2} $$ $$ \frac{1}{5} + \frac{1}{6} + \frac{1}{7} + \frac{1}{8} = \frac{533}{840} > \frac{1}{2} $$ $$ \frac{1}{9} + \frac{1}{10} + \dots + \frac{1}{16} > \frac{1}{2} $$

and if we continue to group terms after the second term in groups of 2, 4, 8, 16, 32, ... we find the sum of each group is greater than $\frac{1}{2}$ . There is an unlimited number of groups, therefore, the limit of the sum

$$ \lim_{n \to \infty} S_n = \infty $$

and the series is divergent.

The two previous examples indicate how convergence or divergence of a series is determined. We will use four types of series as reference; that is,

$$ a + ar + ar^{2} + \cdots + ar^{(n-1)} + \cdots $$ (1)

is convergent, $|\mathbf{r}| < 1$

$$ \frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \cdots + \frac{1}{2^n} + \cdots $$

or

$$ \frac{1}{2} + \frac{1}{2^2} + \frac{1}{2^3} + \cdots + \frac{1}{2^n} + \cdots $$ (2)

is convergent

$$ 1 + \frac{1}{2} + \frac{1}{3} + \cdots + \frac{1}{n} + \cdots $$ (3)

is divergent, and

$$ 1 + \frac{1}{2^p} + \frac{1}{3^p} + \cdots + \frac{1}{n^p} + \cdots $$ (4)

is convergent, p \> 1; and is divergent, $p \le 1$

### TEST FOR CONVERGENCE BY COMPARISON

If we know that the series

$$ a_1 + a_2 + a_3 + \cdots + a_n + \cdots $$

is convergent and we wish to know if the series

$$ B_1 + B_2 + B_3 + \cdots + B_n + \cdots $$

is convergent, we compare the two series term by term. If we find that every term $a_i$ is greater than or equal to every term $B_i$ , that is,

$$ a_i \geq B_i $$

then the series under investigation is convergent.

This is because the limit of the sum of terms of the reference series is greater than the limit of the sum of the series under investigation.

**EXAMPLE:** Test for convergence the series

$$ \frac{1}{5} + \frac{1}{25} + \frac{1}{125} + \cdots + \frac{1}{5^n} + \cdots $$

SOLUTION: We use the reference series (2) and write

$$ \frac{1}{2} + \frac{1}{2^2} + \frac{1}{2^3} + \cdots + \frac{1}{2^n} + \cdots $$ (2)

$$ \frac{1}{5} + \frac{1}{25} + \frac{1}{125} + \cdots + \frac{1}{5^n} + \cdots $$

In term by term comparison we find

$$ \frac{1}{2} > \frac{1}{5} $$ $$ \frac{1}{2^2} > \frac{1}{25} $$ $$ \frac{1}{2^3} > \frac{1}{125} $$

$$ \frac{1}{2^n} > \frac{1}{5^n} $$

Since the reference series is convergent, the series under investigation is convergent.

If we desire to test a series for divergence by comparison, we use a reference series which is divergent. Then, if each term of the series under investigation is greater than or equal to the reference series, it too is divergent.

EXAMPLE: Test for divergence the series

$$ 1 + 3 + 5 + \cdots + (2n - 1) + \cdots $$

SOLUTION: Use the reference series (3); that is,

$$ 1 + \frac{1}{2} + \frac{1}{3} + \cdots + \frac{1}{n} + \cdots $$

and compare, term by term, which yields

$$ 1 \ge 1 $$ $$ 3 \ge \frac{1}{2} $$ $$ 5 \ge \frac{1}{3} $$

$$ 2n-1\geq \frac{1}{n} $$

then the reference series is divergent, and the series under investigation, term by term, is equal to or greater than the reference and is therefore divergent.

### RATIO TEST FOR CONVERGENCE

The ratio test is limited to series where all terms are positive. In this test we must write the $n^{th}$ term and the $(n + 1)^{th}$ term and find the limit of the ratio of these two terms. That is,

$$ \lim_{n \to \infty} \frac{t_{(n+1)}}{t_n} = r $$

where $t_{(n+1)}$ is the $(n+1)^{th}$ term. If $|r| \le 1$ the series is convergent and if \|r\| \> 1 the series is divergent. If \|r\| = 1, the test fails because the series could be either convergent or divergent.

EXAMPLE: Test for convergence the series

$$ 10 + \frac{10^2}{1 \cdot 2} + \frac{10^3}{1 \cdot 2 \cdot 3} + \cdots + \frac{10^n}{1 \cdot 2 \cdot 3 \cdot \cdots n} + \cdots $$

SOLUTION: Write the term $t_n$ as

$$ \frac{10^{n}}{1\cdot 2\cdot 3\cdot \cdot \cdot n} $$

and the term $t_{(n+1)}$ as

$$ \frac{10^{n+1}}{1\cdot 2\cdot 3\cdot \cdot \cdot (n+1)} $$

The ratio is

\$\$ \frac{10^{n+1}}{1 \cdot 2 \cdot 3 \cdot \cdot \cdot (n+1)} \\ \underline{\frac{10^{n}}{1 \cdot 2 \cdot 3 \cdot \cdot \cdot n}} \$\$

$$ \frac{10^{(n+1)}}{1 \cdot 2 \cdot 3 \cdot \cdots \cdot (n+1)} \cdot \frac{1 \cdot 2 \cdot 3 \cdot \cdots \cdot n}{10^{n}} $$ $$ = \frac{1 \cdot 2 \cdot 3 \cdot \cdots \cdot n}{1 \cdot 2 \cdot 3 \cdot \cdots \cdot (n+1)} \cdot \frac{10^{(n+1)}}{10^{n}} $$ $$ = \frac{n!}{(n+1)!} \cdot \frac{10^{(n+1)}}{10^{n}} $$ $$ = \frac{n!}{(n+1)!} \cdot \frac{10^{(n+1)-n}}{1} $$ $$ = \frac{n!}{(n+1)!} \cdot \frac{10}{1} $$ $$ = \frac{n!}{n!(n+1)} \cdot \frac{10}{1} $$ $$ = \frac{10}{(n+1)} $$

$$ \lim_{n \to \infty} \frac{t_{(n+1)}}{t_n} $$ $$ = \lim_{n \to \infty} \frac{10}{n+1} $$

Therefore, the $|\mathbf{r}| < 1$ and the series is con-

EXAMPLE: Test for convergence the series

$$ \frac{2}{1^3} + \frac{2^2}{2^3} + \frac{2^3}{3^3} + \cdots + \frac{2^n}{n^3} + \cdots $$

SOLUTION: The $t_n$ term is

$$ \frac{2^n}{n^3} $$

and the $t_{(n+1)}$ term is

$$ \frac{2^{n+1}}{(n+1)^3} $$

$$ \frac{\frac{2^{n+1}}{(n+1)^3}}{\frac{2^n}{n^3}} $$ $$ = \frac{2^{n+1}}{(n+1)^3} \cdot \frac{n^3}{2^n} $$

$$ = \frac{2^{n+1}}{2^n} \cdot \frac{n^3}{(n+1)^3} $$

$$ =\frac{2}{1}\cdot\frac{n^3}{(n+1)^3} $$

$$ =\frac{2n^3}{(n+1)^3} $$

$$ = 2 \left(\frac{n}{n+1}\right)^3 $$

$$ 2 \left(\frac{n}{n+1}\right)^3 $$

$$ = 2 \left[ \frac{n}{n+1} \cdot \left( \frac{\frac{1}{n}}{\frac{1}{n}} \right) \right]^3 $$

$$ = 2 \left(\frac{1}{1+\frac{1}{n}}\right)^3 $$

$$ \lim_{n\to\infty} 2 \left(\frac{n}{n+1}\right)^3 $$

$$ = 2 \lim_{n \to \infty} \left( \frac{n}{n+1} \right)^3 $$

$$ = 2 \lim_{n \to \infty} \left( \frac{1}{1 + \frac{1}{n}} \right)^3 $$

$$ = 2 (1)^3 $$

$$ |\mathbf{r}| > 1 $$

therefore, the series diverges.

PROBLEMS: Test for convergence by the comparison test:

1\. $$ \frac{1}{1^2+2} + \frac{1}{2^2+2} + \frac{1}{3^2+2} + \cdots + \frac{1}{n^2+2} + \cdots $$

Test for convergence by the ratio test:

2\. $$ \frac{1}{1(3)} + \frac{1}{2(3)^2} + \frac{1}{3(3)^3} + \cdots + \frac{1}{n(3)^n} + \cdots $$

3\. $$ \frac{4}{1^3} + \frac{4^2}{2^3} + \frac{4^3}{3^3} + \cdots + \frac{4^n}{n^3} + \cdots $$

ANSWERS:

- 1\. Convergent
- 2\. Convergent
- 3\. Diverges

# CHAPTER 2 — MATHEMATICAL INDUCTION AND THE BINOMIAL THEOREM

In this chapter we will investigate a method of proof called mathematical induction and then use mathematical induction to verify the binomial theorem for all positive integral values of n. We will also consider this theorem for fractional and negative values of n.

### MATHEMATICAL INDUCTION

Mathematical induction is a proof that follows the idea that if we have a stairway of infinite steps and if we know we can take the first step and also that we can take a single step from any other step, we can, by taking steps one at a time, climb the stairway.

This proof is separated into two parts. First, we prove we can take the first step. Second, we assume we can reach a particular step, then we prove we can take one step from that particular step; therefore, we can climb the stairway.

To illustrate proof by mathematical induction we will prove that the sum of consecutive even integers in a series is equal to n (n + 1), where n represents the number of terms. The series is

We want to prove that

$$ 2 + 4 + 6 + \cdots + 2n = n (n + 1) $$

When n is 1 the formula yields

$$ 1(1+1) $$

= 2

This is true since the first term is shown to be 2. We check the formula when n is 2, although this is not necessary, and find that

$$ 2(2+1) $$

= 6

The sum of the first two terms is

$$ 2 + 4 = 6 $$

which verifies the formula when n equals two. We could verify the formula for as many values of n as we desire but this would not prove the formula for every value of n. We must now show that if the formula holds for the case where n equals K, then it holds for n equals K in

$$ 2 + 4 + 6 + \cdots + 2n = n (n + 1) $$

we have

$$ 2 + 4 + 6 + \cdots + 2K = K(K + 1) $$

This we assume to be true. Then, when n equals (K + 1) we write

$$ 2 + 4 + 6 + \cdots + 2(K + 1) = (K + 1)(K + 1 + 1) $$  
= $(K + 1)(K + 2)$

To show that this is true we add the \$(K+1)^{\rm th}\$ term to both sides of our assumed equality

$$ 2 + 4 + 6 + \cdots + 2K = K(K + 1) $$

which gives

$$ 2 + 4 + 6 + \cdots + 2K + 2(K+1) = K(K+1) + 2(K+1) $$

In order to show that this is equal to

$$ (K + 1)(K + 2) $$

$$ K(K + 1) + 2(K + 1) = (K + 1) (K + 2) $$ $$ K^{2} + K + 2K + 2 = (K + 1) (K + 2) $$ $$ K^{2} + 3K + 2 = (K + 1) (K + 2) $$ $$ (K + 1)(K + 2) = (K + 1) (K + 2) $$

EXAMPLE: Use mathematical induction to prove that for all positive integral values,

$$ 1 + 3 + 5 + \cdots + (2n - 1) = n^2 $$

SOLUTION: First step—Verify that this is true for n = 1. Substitute 1 for n and find that

$$ n^2 = 1^2 $$

= 1 which is the "sum" of the first term.

Second step—Assume the statement is true for n = K, then show it is true for n = K + 1, the next greater term than n = K.

When we assume the statement true for n = K, we may write

$$ 1 + 3 + 5 + \cdots + (2K - 1) = K^2 $$

We now say that if n = K + 1 we may substitute K + 1 for n in the original statement and write

$$ 1+3+5+\cdots+[2(K+1)-1]=(K+1)^2 $$

We must now verify that this is identical to adding the next term to both members of

$$ 1 + 3 + 5 + \cdots + (2K - 1) = K^2 $$

We do this and find

$$ 1 + 3 + 5 + \cdots + (2K - 1) + (2K + 1) = K^2 + 2K + 1 $$

We now verify that

$$ K^2 + 2K + 1 = (K + 1)^2 $$

Factoring the left member we find

$$ K^2 + 2K + 1 = (K + 1)(K + 1) $$  
= $(K + 1)^2$

which completes the verification.

We know that the original statement is true for n = 1. We proceed by letting n = K = 1. We find this is true. If we let K = 2, we find that

$$ 1+3=2^2 $$

and when K = 2, we find that K + 1 = 3 then

$$ 1 + 3 + 5 = (K + 1)^{2} $$ $$ = 3^{2} $$ $$ = 9 $$

Therefore, we may reason it is true for any positive integral value of n.

In general, to prove the validity of a given formula by the use of mathematical induction, we use two steps:

- \(1\) Verify the given formula for n = 1.
- \(2\) Assume the formula holds for n = K, then prove it is valid for n = K + 1 or the next larger value of n.

PROBLEMS: Prove by mathematical induction that the following series are valid for any positive integral value of n. Show steps (1) and (2).

1\. $$ 3+6+9+\cdots+3n=\frac{3n(n+1)}{2} $$

2\. $$ 1^2 + 2^2 + 3^2 + \cdots + n^2 = \frac{n(n+1)(2n+1)}{6} $$

3\. $$ 1+4+7+\cdots+(3n-2)=\frac{n(3n-1)}{2} $$

ANSWERS:

1\. (1) $$ n = 1 $$ then $\frac{3(1)(1+1)}{2} = 3$ (first term)

\(2\) $$ n = K \text{ then } \frac{3K(K+1)}{2} $$

$$ n = K + 1 $$ then $\frac{3(K + 1)(K + 1 + 1)}{2}$

$$ = \frac{3(K+1)(K+2)}{2} $$

$$ \frac{3K(K+1)}{2} + 3(K+1) = \frac{3K(K+1) + 6(K+1)}{2} $$ $$ = \frac{3(K+1)(K+2)}{2} $$

2\. (1) $$ n = 1 $$ then $\frac{1(1+1)(2+1)}{6} = 1$

\(2\) $$ n = K \text{ then } \frac{K(K+1)(2K+1)}{6} $$

$$ n = K + 1 $$ then

$$ \frac{(K+1)(K+1+1)(2K+2+1)}{6} $$

$$ = \frac{(K+1)(K+2)(2K+3)}{6} $$

$$ \frac{K(K+1)(2K+1)}{6} + (K+1)^{2} $$ $$ = \frac{K(K+1)(2K+1) + 6(K+1)^{2}}{6} $$ $$ = (K+1) \left[ \frac{2K^{2} + 7K + 6}{6} \right] $$

$$ = \frac{(K+1)(K+2)(2K+3)}{6} $$

3\. (1) $$ n = 1 $$ then $\frac{1(3-1)}{2} = 1$

\(2\) $$ n = K \text{ then } \frac{K(3K - 1)}{2} $$

n = K + 1 then $$ \frac{(K + 1)(3K + 3 - 1)}{2} $$  
= $\frac{(K + 1)(3K + 2)}{2}$

$$ \frac{K(3K-1)}{2} + (3K+1) = \frac{K(3K-1) + 2(3K+1)}{2} $$ $$ = \frac{3K^2 - K + 6K + 2}{2} $$ $$ = \frac{3K^2 + 5K + 2}{2} $$ $$ = \frac{(K+1)(3K+2)}{2} $$

### BINOMIAL THEOREM

The binomial theorem enables us to write any power of a binomial in the form of a sequence. This theorem is very useful in the study of probability and statistics. It is also useful in many other fields of mathematics.

### EXPANSION

We use the binomial (x + y) to indicate a general binomial, and to expand this binomial we raise it to increasing powers. That is, $(x + y)^n$ where n takes on the values 1, 2, 3, ... It is rather simple to raise the binomial to

$$ (x + y)^0 = 1, $$ $n = 0$  
$(x + y)^1 = x + y,$ $n = 1$

$$ (x + y)^2 = x^2 + 2xy + y^2 $$ , $n = 2$

When we increase the value of n to $3, 4, 5, \ldots$ we find it easier to use repeated multiplication. This results in

$$ (x + y)^3 = x^3 + 3x^2y + 3xy^2 + y^3 $$ $$ (x + y)^4 = x^4 + 4x^3y + 6x^2y^2 + 4xy^3 + y^4 $$

$$ (x + y)^5 = x^5 + 5x^4y + 10x^3y^2 + 10x^2y^3 + 5xy^4 + y^5 $$

If we consider the expansion $(x + y)^5$ , we may determine the following:

- 
- \(1\) There are n + 1 terms in the expansion.(2) x is the only variable in the first term and y is the only variable in the last term.
- \(3\) In both the first and last term the exponent is n.
- \(4\) As we move from left to right the exponent of x decreases by one and the sum of the exponents of each term is equal to n.
- \(5\) The numerical coefficient of each term is determined from the term which precedes it by using the rule: The product of the exponent of x and the numerical coefficient, divided by the number which designates the position of the term, gives the value of the coefficient.
- \(6\) There is symmetry about the middle term or terms of the numerical coefficients.

**EXAMPLE:** Write the expansion of $(x + y)^6$ .

SOLUTION: (1) We know there are n + 1 or 7 terms.

\(2\) and (3) The first term is $x^6$ and the last term is $y^6$ .

\(4\) The terms with their exponents but without their coefficients are

$$ x^6 + x^5y + x^4y^2 + x^3y^3 + x^2y^4 + xy^5 + y^6 $$

The numerical coefficient of the second term (determined by the first term) is

$$ \frac{6\cdot 1}{1}=6 $$

Then, we have $x^6 + 6x^5y$ The numerical coefficient of the third term (determined by the second term, $6x^5y$ ) is

$$ \frac{5\cdot 6}{2}=15 $$

Then, we have

$$ x^6 + 6x^5y + 15x^4y^2 $$

The numerical coefficient of the fourth term is

$$ \frac{15\cdot 4}{3}=20 $$

Then, we have $x^6 + 6x^5y + 15x^4y^2 + 20x^3y^3$ This process is continued to find

$$ x^6 + 6x^5y + 15x^4y^2 + 20x^3y^3 + 15x^2y^4 + 6xy^5 + y^6 $$

EXAMPLE: Write the expansion of $(2x - 3y)^4$ SOLUTION: In this case we consider $(2x - 3y)^4$ to be

$$ [(2x) + (-3y)]^4 $$

We write the terms without coefficients as

$$ (2x)^4 + (2x)^3(-3y) + (2x)^2(-3y)^2 + (2x)(-3y)^3 + (-3y)^4 $$

then determine the numerical coefficients as

$$ (2x)^4 + 4(2x)^3(-3y) + 6(2x)^2(-3y)^2 + 4(2x)(-3y)^3 + (-3y)^4 $$

and carry out the multiplication indicated to find

$$ 16x^4 - 96x^3y + 216x^2y^2 - 216xy^3 + 81y^4 $$

EXAMPLE: Evaluate $(1 + 0.05)^5$ to the nearest hundredth.

$$ (1 + 0.05)^5 = 1^5 + 5(1)^4(0.05) $$ $$ + 10(1)^3(0.05)^2 + 5(1)^2(0.05)^3 $$ $$ + 5(1)^1(0.05)^4 + (0.05)^5 $$

Term by term the values are

$$ 1^{5} = 1 $$ $$ 5(1)^{4}(0.05) = 0.25 $$ $$ 10(1)^{3}(0.05)^{2} = 0.025 $$ $$ 10(1)^{2}(0.05)^{3} = 0.00125 $$ $$ 5(0.05)^{4} = 0.00003125 $$ $$ (0.05)^{5} = 0.0000003125 $$

We are concerned only with hundredths; therefore, we add only the first four terms and find the sum to be

which rounds to

For all positive values of n, the expansion of a binomial $(x + y)^n$ may be accomplished by following the previous rules indicated; that is,

$$ (x + y)^{n} = x^{n} + nx^{n-1}y + \frac{n(n-1)x^{n-2}y^{2}}{1 \cdot 2} + \frac{n(n-1)(n-2)x^{n-3}y^{3}}{1 \cdot 2 \cdot 3} + \cdots + y^{n} $$

PROBLEMS: Write the expansion of the following:

1\. $$ (x + 3y)^3 $$

2\. $$ (2x - y)^4 $$

3\. $$ (n + 3)^5 $$

1\. $$ x^3 + 9x^2y + 27xy^2 + 27y^3 $$

2\. $$ 16x^4 - 32x^3y + 24x^2y^2 - 8xy^3 + y^4 $$

3\. $$ n^5 + 15n^4 + 90n^3 + 270n^2 + 405n + 243 $$

PROBLEMS: Evaluate the following to the nearest hundredth.

1\. $$ (1 + 0.01)^6 $$

2\. $$ (1.03)^5 $$ or $(1 + 0.03)^5$

- 1\. 1.06
- 2\. 1.16

### GENERAL TERM OF $(x + y)^n$

We consider the general term of $(x + y)^n$ as the $r^{th}$ term. When we expand $(x + y)^n$ we have

$$ (x + y)^{n} = x^{n} + nx^{n-1}y + \frac{n(n-1)x^{n-2}y^{2}}{1 \cdot 2} + \frac{n(n-1)(n-2)x^{n-3}y^{3}}{1 \cdot 2 \cdot 3} + \cdots + y^{n} $$

Notice that if we consider the term

$$ \frac{n(n-1)(n-2)(n-3)x^{n-4}y^4}{1\cdot 2\cdot 3\cdot 4} $$

as the r\<sup\>th\</sup\> term, it is really the fifth term. The coefficient is

$$ \frac{n(n-1)(n-2)(n-3)}{1\cdot 2\cdot 3\cdot 4} $$

which is really

$$ \frac{n(n-1)\cdot\cdot\cdot(n-3)}{1\cdot2\cdot3\cdot4} $$

If this is the rth term, then, in the numerator

$$ n - 3 = n - (r - 2) $$  
= $n - r + 2$

and in the denominator

$$ 4 = r - 1 $$

$$ \frac{n(n-1)(n-2)(n-3)}{1\cdot 2\cdot 3\cdot 4} $$

is equal to

$$ \frac{n(n-1)(n-2)\cdots(n-r+2)}{1\cdot 2\cdot 3\cdots (r-1)} $$

and the exponents are

$$ x^{n-4}y^4 $$

or

$$ x^{n-(r-1)}y^{(r-1)} = x^{n-r+1}y^{r-1} $$

Therefore, the $r^{th}$ term where $r = 1, 2, 3, \ldots$ is

$$ \frac{n(n-1)(n-2)(n-3)\cdots(n-r+2)}{1\cdot 2\cdot 3\cdot 4\cdots (r-1)} x^{n-r+1}y^{r-1} $$

At this point, the binomial formula holds for all positive integral values of n. Later, we will prove this to be true.

**EXAMPLE:** Find the $4^{th}$ term in the expansion of $(x + y)^8$ .

$$ n = 8 $$

$$ r = 4 $$

$$ \frac{n(n-1)(n-2)(n-3)\cdots(n-r+2)}{1\cdot 2\cdot 3\cdot 4\cdots(r-1)} x^{n-r+1}y^{r-1} $$ $$ = \frac{8\cdot 7\cdot 6}{1\cdot 2\cdot 3} x^{8-4+1}y^{4-1} $$

$$ 1 \cdot 2 \cdot 3 $$ $$ = \frac{8 \cdot 7 \cdot 6}{1 \cdot 2 \cdot 3} x^5 y^3 $$

$$ = 56x^5v^3 $$

EXAMPLE: Find the $3^{rd}$ term in the expansion of $(a - 3b)^5$ .

$$ n = 5 $$

$$ r = 3 $$

and let

$$ x = a $$

$$ y = -3b $$

Then, using the binomial formula, find that

$$ \frac{n(n-1)(n-2)\cdots(n-r+2)}{1\cdot 2\cdot 3\cdots(r-1)} x^{n-r+1}y^{r-1} $$

$$ =\frac{5\cdot 4}{1\cdot 2} $$ (a) <sup>3</sup> (-3b) <sup>2</sup>

$$ = 10a^3(-3b)^2 $$

$$ = 90a^3b^2 $$

PROBLEMS: Find the indicated term of the following by using the binomial formula:

- 1\. $4^{th}$ term of $(x + y)^9$
- 2\. $9^{th}$ term of $(x + y)^{12}$
- 3\. $3^{rd}$ term of $(a^2 + B^2)^6$
- 4\. $5^{th}$ term of $(2x  3y)^7$

<!-- -->

- 1\. $84x^6y^3$
- 2\. $495x^4y^8$
- 3\. $15(a^2)^4(B^2)^2$ or $15a^8B^4$
- 4\. $35(2x)^3(-3y)^4$ or $22680x^3y^4$

EXPANSION OF $(x + y)^n$ WHEN n IS NEGATIVE OR FRACTIONAL

The expansion of $(x + y)^n$ when n is negative or fractional does not terminate and holds only if y is numerically less than x. This is known as the binomial series.

**EXAMPLE:** Expand $(x + y)^{-2}$ to four terms and simplify

$$ (x + y)^{-2} = x^{-2} - 2x^{-3}y + 3x^{-4}y^{2} - 4x^{-5}y^{3} + \cdots $$ $$ = \frac{1}{x^{2}} - \frac{2y}{x^{3}} + \frac{3y^{2}}{x^{4}} - \frac{4y^{3}}{x^{5}} + \cdots $$

EXAMPLE: Expand $(x + y)^{\frac{1}{2}}$ to four terms and simplify.

$$ (x + y)^{\frac{1}{2}} = \frac{1}{x^2} + \frac{1}{2} x^{-\frac{1}{2}} y $$ $$ + \left( -\frac{1}{8} \right) x^{-\frac{3}{2}} y^2 + \frac{1}{16} x^{-\frac{5}{2}} y^3 + \cdots $$ $$ = x^{\frac{1}{2}} + \frac{1}{2} x^{-\frac{1}{2}} y - \frac{1}{8} x^{-\frac{3}{2}} y^2 . $$ $$ + \frac{1}{16} x^{-\frac{5}{2}} y^3 + \cdots $$

$$ = \mathbf{x}^{\frac{1}{2}} + \underbrace{\frac{y}{\frac{1}{2}}}_{2\mathbf{x}^{\frac{1}{2}}} - \underbrace{\frac{y^{2}}{\frac{3}{2}}}_{16\mathbf{x}^{\frac{5}{2}}} + \underbrace{\frac{y^{3}}{\frac{5}{2}}}_{16\mathbf{x}^{\frac{5}{2}}} + \cdots $$

EXAMPLE: Expand $(1 + y)^{-\frac{1}{2}}$ to four terms and simplify.

$$ (1+y)^{-\frac{1}{2}} = 1^{\frac{-1}{2}} + \left(-\frac{1}{2}\right)(1)^{\frac{-3}{2}}y + \frac{3}{8}(1)^{\frac{-5}{2}}y^{2} $$ $$ + \left(-\frac{5}{16}\right)(1)^{\frac{-7}{2}}y^{3} + \cdots $$ $$ = 1 - \frac{1}{2}y + \frac{3}{8}y^{2} - \frac{5}{16}y^{3} + \cdots $$

The binomial expansion is a useful tool in determining a root of a number to a particular degree of accuracy.

EXAMPLE: Evaluate $\sqrt{23}$ to the nearest tenth.

$$ \sqrt{23} = \sqrt{25 - 2} $$

$$ = (25 - 2)^{\frac{1}{2}} $$

The choice of 25 and 2 is made because 25 is the nearest square to 23. Then,

$$ (25 - 2)^{\frac{1}{2}} = (25)^{\frac{1}{2}} + \frac{1}{2} (25)^{-\frac{1}{2}} (-2) $$ $$ + \left(-\frac{1}{8}\right) (25)^{-\frac{3}{2}} (-2)^2 + \cdots $$ $$ = 5 - \frac{1}{5} - \frac{1}{250} + \cdots $$ $$ = 5 - 0.20 - 0.004 $$ $$ = 4.796 $$ $$ = 4.8 $$

EXAMPLE: Evaluate $\sqrt[5]{35}$ to the nearest tenth.

SOLUTION:

$$ \sqrt[5]{35} = \sqrt[5]{32 + 3} $$ $$ = (32 + 3)^{\frac{1}{5}} $$

The choice of 32 and 3 is made because 32 is $(2)^5$ which is the nearest $5^{th}$ power to 35. Then,

$$ (32 + 3)^{\frac{1}{5}} = (32)^{\frac{1}{5}} + \frac{1}{5} (32)^{-\frac{4}{5}} (3) $$ $$ + \left(-\frac{2}{25}\right) (32)^{-\frac{9}{5}} (5)^2 + \cdots $$ $$ = 2 + \frac{3}{80} - \frac{9}{6400} + \cdots $$ $$ = 2 + 0.037 - 0.001 $$ $$ = 2.036 $$ $$ = 2.04 $$ $$ = 2.0 $$

This answer may be verified by raising 2.04 to the fifth power; that is,

$$ (2.04)^5 = (2 + 0.04)^5 $$ $$ = 2^5 + 5(2)^4 (0.04) + 10(2)^3 (0.04)^2 $$ $$ + 10(2)^2 (0.04)^3 + \cdots $$ $$ = 32 + 3.20 + 0.1280 + 0.00256 + \cdots $$ $$ = 35.33 $$ $$ \approx 35 $$

PROBLEMS: Evaluate the following to the nearest tenth.

- 1\. $\sqrt{30}$
- 2\. $\sqrt[4]{22}$

<!-- -->

- 1\. 5.5
- 2\. 2.2

### PROOF BY MATHE-MATICAL INDUCTION

We have shown that the binomial theorem is indicated (for all positive integral values of n) by

$$ (x + y)^{n} = x^{n} + nx^{n-1}y + \frac{n(n - 1)x^{n-2}y^{2}}{1 \cdot 2} + \frac{n(n - 1)(n - 2)x^{n-3}y^{3}}{1 \cdot 2 \cdot 3} + \cdots + nxy^{n-1} + y^{n} $$

To prove this by mathematical induction we show the two steps of the previous proof. That is, when n equals 1 the formula yields (x + y). This is obvious by inspection.

In step (2) we assume the formula is true for n equals K by writing

$$ (x + y)^{K} = x^{K} + Kx^{K-1}y + \frac{K(K - 1)}{1 \cdot 2} x^{K-2}y^{2} $$ $$ + \frac{K(K - 1)(K - 2)x^{K-3}y^{3}}{1 \cdot 2 \cdot 3} + \cdots + Kxy^{K-1} + y^{K} (1) $$

Then, when n = K + 1, we have

$$ (x + y)^{K+1} = x^{K+1} + (K + 1)x^{K}y $$ + $$ \frac{K(K + 1)x^{K-1}y^{2}}{1 \cdot 2} + \frac{K(K + 1)(K - 1)x^{K-2}y^{3}}{1 \cdot 2 \cdot 3} + \cdots $$ + $$ (K + 1)xy^{K} + y^{K+1} $$ (2)

This is what we wish to verify. In equation (1), to obtain the (K+1) term of $(x+y)^K$ , we must multiply $(x+y)^K$ by (x+y) which gives $(x+y)^{K+1}$ . We must also multiply the right side of this equation by (x+y) in order to maintain our equality. When we multiply the right side of equation (1) by (x+y), we have

$$ \begin{array}{l} (x+y) \left[ \ x^{K} \ + \ Kx^{K-1}y \ + \ \frac{K(K-1)}{1 \cdot 2} \ x^{K-2}y^{2} \right. \\ \\ \left. + \ \frac{K(K-1)(K-2)}{1 \cdot 2 \cdot 3} \ x^{K-3}y^{3} \ + \cdots + \ Kxy^{K-1} \ + y^{K} \, \right] \end{array} $$

which gives

$$ x \left[ x^{K} + Kx^{K-1}y + \frac{K(K-1)}{1 \cdot 2} x^{K-2}y^{2} + \frac{K(K-1)(K-2)}{1 \cdot 2 \cdot 3} x^{K-3}y^{3} + \dots + Kxy^{K-1} + y^{K} \right] $$ $$ + y \left[ x^{K} + Kx^{K-1}y + \frac{K(K-1)}{1 \cdot 2} x^{K-2}y^{2} + \frac{K(K-1)(K-2)}{1 \cdot 2 \cdot 3} x^{K-3}y^{3} + \dots + Kxy^{K-1} + y^{K} \right] $$

By carrying out the indicated multiplication and then combining terms we have

$$ \begin{array}{l} x^{K+1} + (K+1)x^{K}y + \frac{K(K+1)}{1 \cdot 2} \ x^{K-1}y^{2} \\ \\ + \ \frac{K(K+1)(K-1)}{1 \cdot 2 \cdot 3} \ x^{K-2}y^{3} + \dots + (K+1)xy^{K} + y^{K+1} \end{array} $$

which is identical to equation (2) and the validity of the theorem is proved.

### PASCAL'S TRIANGLE

When we expand $(x + y)^n$ for n = 0, 1, 2, ... we find

$$ (x + y)^{0} = 1 $$ $$ (x + y)^{1} = 1x + 1y $$ $$ (x + y)^{2} = 1x^{2} + 2xy + 1y^{2} $$ $$ (x + y)^{3} = 1x^{3} + 3x^{2}y + 3xy^{2} + 1y^{3} $$ $$ (x + y)^{4} = 1x^{4} + 4x^{3}y + 6x^{2}y^{2} + 4xy^{3} + 1y^{4} $$

We could continue this indefinitely but for explanation purposes we will stop at the point where n = 4.

If we remove everything except the numerical coefficients of each term we have

whose border forms an isosceles triangle bounded by 1's on two sides. This triangle is named for Blaise Pascal who discovered it. Pascal's triangle gives the numerical coefficients of the expansion of a binomial.

Each row, after the first, is formed from the row above it and there are n+1 terms in each row. A row is formed by writing 1 as the first term and then adding the two numbers above and nearest to the number desired; that is,

$$ n = 0, $$ $1$ $n = 1,$ $1$ $n = 2,$ $1$ $n = 3,$ $1$ $n = 4,$ $1$ $1$ $1$ $1$ $1$ $1$ $1$ $1$

EXAMPLE: Find the coefficients of $(x + y)^n$ when n equals 7.

Notice there are n + 1 terms in each row.

# CHAPTER 3 DESCRIPTIVE STATISTICS

Statistics is the collection of great masses of numerical information which is summarized and then analyzed for the purpose of making decisions; that is, the use of past information is used to predict future actions. In this chapter we will assume that the numerical data has been collected (by various processes) and will discuss distribution and measures of central tendency and variability.

### FREQUENCY DISTRIBUTION

When we classify, by order, many variables into classes by size and put this information into table form, we have created a frequency distribution table.

### ORDER

The grades in a mathematics class, as shown in table 3-1, are written in descending order; that is, the highest grade first, the next highest grade second, etc. We refer to this set of grades as an ordered array. If we had the grades shown in table 3-2, with the occurrences shown, we would refer to this as a frequency distribution; that is, we have shown the grades and the number of occurrences of each.

The data in table 3-2 are discrete variables and are naturally classified. By discrete variables, we mean a finite number of variables. By naturally ordered, we mean the variables are listed in increasing or decreasing order of value.

When dealing with continuous variables, we usually classify them; that is, we group them according to some class boundaries. If we were forming a frequency distribution table of weights of 100 individuals, we would determine the heaviest (231 lb) and lightest (109 lb), then divide the weights into from 10 to 20 classes. We subtracted 109 from 231 and found the difference to be 122. If we used 10 classes, each class interval would be

$$ \frac{122}{10} = 12.2 $$

Table 3-1.-Array of values.

|                             |
|-----------------------------|
| Table 5-1.—Array of values. |
| Grades                      |
| 99                          |
| 98                          |
| 97                          |
| 97                          |
| 96                          |
| 94                          |
| 92                          |
| 90                          |
| 88                          |
| 88                          |
| 83                          |
| 80                          |
| 80                          |
| 78                          |
| 76                          |
| 71                          |
| 71                          |
| 68                          |
| 60                          |

Table 3-2.—Frequency distribution.

|       |             |           |
|-------|-------------|-----------|
| Grade | Occurrences | Frequency |
| 99    | \| \|       | 1         |
| 98    | H           | 2         |
| 96    | 1111        | 4         |
| 92    | THT II      | 7         |
| 90    | MT.         | 5         |
| 88    | M M III     | 13        |
| 86    | IM MI       | 11        |
| 83    | M 11        | 7         |
| 80    | 1411        | 5         |
| 78    | 1111        | 4         |
| 75    | 111         | 3         |
| 60    | 1           | 1         |

If we used 20 classes, each class interval would be

$$ \frac{122}{20} = 6.1 $$

We may choose any number between 6.1 and 12.2, and we find it convenient to use 10 as the class interval. We know the smallest number must fall into the lowest class; therefore, we assign the lower limit of the first class as 108.5 which is one-half unit beyond the accuracy of the weights. This prevents any weight falling on a boundary. The first class interval is 108.5 (the lower boundary) plus the interval of 10 which gives 108.5 - 118.5. The next class interval is 118.5 - 128.5, etc.

Now as we determine each individual weight, we make a mark beside the proper class interval. We determine class marks by finding the midpoint of each class interval. The frequency column is the number of tally marks in the occurrence column. This is shown in table 3-3.

The class marks (x) indicate that we have assigned each weight in that class interval the weight of that class mark. The frequencies (f) indicate the number of occurrences.

### HISTOGRAM

The information in table 3-3 would be easier to visualize if it were shown graphically. This is shown in figure 3-1.

The class boundaries are indicated on the horizontal axis and the frequencies are indicated on the vertical axis. If the width of the bars is considered unity, then the area of each rectangle is representative of the frequency. The total area of all the rectangles, then, represents the total frequency. Figure 3-1 is a histogram of the information in table 3-3.

### POLYGON

Another method of representing the information in table 3-3 is shown in figure 3-2. This figure is developed by connecting the midpoints of the tops of adjacent rectangular bars of figure 3-1 together. These midpoints are in actual practice the class marks of the classes. The area under the curve of the polygon is the same as the area under the curve of the histogram. This may be seen by examining one of the rectangles and noting that there is the same amount of area, cut into a triangle, outside the bar as there is inside the bar. This is shown in the shaded area of figure 3-2.

Both the histogram and the polygon present a graphical representation of data which is easy to visualize. These are used to quickly compare one set of data with another set of data.

### MEASURES OF CENTRAL TENDENCY

The previously mentioned frequency distribution tables dealt with the variables specifically. To summarize the tendencies of the variables we use the idea of central tendency. Several ways of describing the central tendency are by use of the arithmetic mean, the median, the mode, and the geometric and harmonic means. These are discussed in this section.

### ARITHMETIC MEAN

We will use the term mean to indicate the arithmetic mean which is the commonly used idea of average.

|                  |                |                |             |
|------------------|----------------|----------------|-------------|
| Class boundaries | Occurrences    | Class marks: x | Frequencies |
| 108.5 - 118.5    |                | 113.5          | 1           |
| 118.5 - 128.5    | \[\]\]         | 123.5          | 3           |
| 128.5 - 138.5    | \[\]\]\]       | 133,5          | 4           |
| 138.5 - 148.5    | J#W            | 143.5          | 5           |
| 148.5 - 158.5    | HU 1111        | 153.5          | 9           |
| 158.5 - 168.5    | II III III III | 163.5          | 17          |
| 168.5 - 178.5    | m m m m        | 173.5          | 20          |
| 178.5 - 188.5    | m m m          | 183.5          | 15          |
| 188.5 - 198.5    | THI THI        | 193.5          | 10          |
| 198.5 - 208.5    | JHT 11.1       | 203.5          | 8           |
| 208.5 - 218.5    | l mi           | 213.5          | 5           |
| 218.5 - 228.5    | 11             | 223.5          | 2           |
| 228.5 - 238.5    | 1              | 233.5          | 1           |

Table 3-3.—Frequency distribution with class boundaries.

[Figure, page 41]

Figure 3-1.—Histogram.

[Figure, page 41]

Figure 3-2.—Polygon.

The mean is defined as the sum of a group of values divided by the number of values.

If we have the test scores of 70, 66, 85, 95, 90, and 80, we find the mean by adding the scores and then dividing the sum by the number of scores we have; that is,

$$ 486 \div 6 = 81 $$

which is the mean. If $\overline{X}$ is the mean, then

$$ \overline{X} = \frac{X_1 + X_2 + X_3 + \dots + X_n}{n} $$

or

$$ \overline{X} = \frac{\sum_{i=1}^{n} X_{i}}{n} $$

Sigma $(\Sigma)$ is the summation symbol and i=1 to n indicates that the values of $X_i$ from i=1 to i=n are added. This sum is then divided by n, the number of scores involved.

EXAMPLE: Find the mean of 78, 92, 63, 76, 83, 82, and 79.

SOLUTION: In the formula

$$ \overline{\mathbf{X}} = \frac{\sum_{i=1}^{n} \mathbf{X}_{i}}{n} $$

the sum of the scores is 553 and n equals 7, therefore,

$$ \overline{X} = \frac{\sum_{i=1}^{n} X_{i}}{n} $$

$$ =\frac{553}{7} $$

In cases such as shown in table 3-4, the mean could be found by adding each grade (notice there are three 72's, six 80's, etc.) then dividing by the total number of grades. It would be far easier to multiply each grade by the number of times it occurred and then adding these products to find the sum. This sum is then divided by the total number of grades. This is shown in the formula

$$ \overline{X} = \frac{\sum_{i=1}^{n} fX_{i}}{n} $$

f = frequency of each grade n = total number of grades

This gives

$$ \overline{X} = \frac{1(60) + 3(72) + 6(80) + 4(92) + 2(96)}{16} $$ $$ = \frac{60 + 216 + 480 + 368 + 192}{16} $$

= 82.25

Table 3-4.—Sample frequency distribution.

|        |           |                    |
|--------|-----------|--------------------|
| Grades | Frequency | f(X <sub>i</sub> ) |
| 60     | 1         | 60                 |
| 72     | 3         | 216                |
| 80     | 6         | 480                |
| 92     | 4         | 368                |
| 96     | 2         | 192                |
|        | 16        | 1316               |

### Computation of Mean by Coding

Our computations to this point Mave dealt with a relatively small number of values. When the number of values becomes large, we may resort to the use of coding to determine the mean.

Before discussing the actual coding process, we will examine a few related type procedures. If we were to find the mean of the values 92, 87, 85, 80, 78, and 65, we could assume a mean of (80) and determine the deviation of each value from this mean as follows:

|              |           |
|--------------|-----------|
| <u>Value</u> | Deviation |
| 92           | \+ 12     |
| 87           | \+ 7      |
| 85           | \+ 5      |
| 80 assumed   | 0         |
| mean         |           |
| 78           | \- 2      |
| 65           | \- 15     |

We then algebraically add the deviations and find the sum to be +7. Divide +7 by 6, the number of values, and find the quotient to be +1.16. We then add, algebraically, the mean of the deviations (+1.16) to the assumed mean of the values (80) and find the actual mean of the values to be (80) + (+1.16) or 81.16.

If we were to find the mean of 90, 80, 70, 60, 50, and 40, we could assume the mean to be 70 and write

|              |           |
|--------------|-----------|
| <u>Value</u> | Deviation |
| 90           | \+ 20     |
| 80           | \+ 10     |
| 70 assumed   | 0         |
| mean         |           |
| 60           | \- 10     |
| 50           | \- 20     |
| 40           | \- 30     |

Then find the mean of the deviations to be

$$ \frac{-30}{6} = -5 $$

and the actual mean of the values is the algebraic sum of the assumed mean and the mean of the deviations which is assumed mean of deviations = $$ \frac{\text{actual}}{\text{mean}} $$ + $\frac{1}{\text{deviations}}$ = $\frac{1}{\text{mean}}$

Notice in the preceding example that all deviations are multiples of ten. By dividing each by ten we would have deviations of 2, 1, 0, -1, -2, -3. Once again we shall assume 70 as the mean. We now have the following deviations and values:

|              |           |
|--------------|-----------|
| <u>Value</u> | Deviation |
| 90           | \+ 2      |
| 80           | \+ 1      |
| 70           | 0         |
| 60           | \- 1      |
| 50           | \- 2      |
| 40           | \- 3      |

The algebraic mean of the deviations is equal to

$$ \frac{-3}{6} = -0.5 $$

Now we must multiply -0.5 by ten to arrive at the same mean of deviations we found in the previous example. This may be done because the difference in the deviations is a constant, and this was due to the values having a constant difference.

As we have seen, the computation of the mean by use of the formula

$$ \overline{X} = \frac{1}{n} \sum_{i=1}^{n} X_{i} f_{i} $$

is rather simple when the number of values and their frequencies are small. When $X_i$ and $f_i$ are large we may resort to the use of coding. We will use u to designate the coding variable. When we have a set of variables as shown in table 3-5, we represent the class marks by both positive and negative integers. The zero may be placed opposite any value near the middle of the distribution. We choose 163.5 as the value to correspond to u = 0.

To find the mean of the values, using the code, we find the algebraic sum of column u to be -3. The mean of the u's then, is

Table 3-5.—Coded distribution.

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<tbody>
<tr>
<th>Class boundaries</th>
<th>Frequency<br />
f</th>
<th>Class mark<br />
x</th>
<th>Code<br />
u</th>
</tr>
<tr>
<th>128.5 - 138.5</th>
<th>1</th>
<th>133.5</th>
<th>- 3</th>
</tr>
&#10;<tr>
<td>138.5 - 148.5</td>
<td>1</td>
<td>143.5</td>
<td>- 3</td>
</tr>
<tr>
<td>148.5 - 158.5</td>
<td>1</td>
<td>153.5</td>
<td>- 1</td>
</tr>
<tr>
<td>158.5 - 168.5</td>
<td>1</td>
<td>163.5</td>
<td>0</td>
</tr>
<tr>
<td>168.5 - 178.5</td>
<td>1</td>
<td>173.5</td>
<td>+ 1</td>
</tr>
<tr>
<td>178.5 - 188.5</td>
<td>1</td>
<td>183.5</td>
<td>+ 2</td>
</tr>
</tbody>
</table>

The differences in class marks is 10; therefore, we multiply (-0.5) by 10 and find this equal to -5. The -5 is added to the value corresponding to u equal 0. Thus,

$$ 163.5 + (-5) = 158.5 $$

which is the mean of the class marks.

If we use $\mathbf{x}_0$ to designate the value corresponding to $\mathbf{u}=0$ , and if we use C to indicate the class interval (difference between adjacent class marks), we may show the relationship between the x's and u's by

$$ x_i = Cu_i + x_0 $$

In table 3-5, the length of the class interval is 10; therefore,

$$ x_i = 10u_i + x_o $$

We may verify this formula by choosing any class mark in table 3-5. Let us test

$$ x_i = 143.5 $$

$$ x_i = 10u_i + x_o $$

$$ 143.5 = 10 (-2) + 163.5 $$ $$ = -20 + 163.5 $$ $$ = 143.5 $$

To compute the value for $\overline{x}$ we substitute $\overline{x}$ for $x_i$ and $\overline{u}$ for $u_i$ in the formula

$$ \mathbf{x}_{i} = \mathbf{C}\mathbf{u}_{i} + \mathbf{x}_{o} $$

and find

$$ \bar{\mathbf{x}} = \mathbf{C}\bar{\mathbf{u}} + \mathbf{x}_0 $$

$$ C = 10 $$

$$ \overline{u} = \frac{-3}{6} = -0.5 $$

$$ x_0 = 163.5 $$

$$ \overline{x} = C\overline{u} + x_0 $$ $$ = 10 (-0.5) + 163.5 $$ $$ = -5 + 163.5 $$ $$ = 158.5 $$

We may verify this by writing

$$ \overline{x} = \sum_{i=1}^{n} \frac{x_i}{n} $$ $$ = 133.5 + 143.5 + 153.5 + 163.5 + 173.5 + 183.5 $$ $$ = \frac{951.0}{6} $$ $$ = 158.5 $$

The reason we may substitute $\overline{\mathbf{x}}$ for $\mathbf{x}_i$ and $\overline{\mathbf{u}}$ for $\mathbf{u}_i$ is shown as follows:

We have shown that

$$ \overline{\mathbf{x}} = \frac{1}{n} \sum_{i=1}^{n} \mathbf{x}_{i} \mathbf{f}_{i} $$ (1)

$$ \mathbf{x}_{i} = \mathbf{C}\mathbf{u}_{i} + \mathbf{x}_{0} \tag{2} $$

Then by substituting (2) into (1) we have

$$ \bar{\mathbf{x}} = \left(\frac{1}{n}\right) \sum_{i=1}^{n} \left(\mathbf{C}\mathbf{u}_{i} + \mathbf{x}_{o}\right) \mathbf{f}_{i} $$ $$ = \left(\frac{1}{n}\right) \sum_{i=1}^{n} \left(\mathbf{C}\mathbf{u}_{i} \mathbf{f}_{i} + \mathbf{x}_{o} \mathbf{f}_{i}\right) $$

$$ = \left(\frac{1}{n}\right) \sum_{i=1}^{n} Cu_{i} f_{i} + \left(\frac{1}{n}\right) \sum_{i=1}^{n} x_{o} f_{i} $$

$$ = C \left(\frac{1}{n}\right) \sum_{i=1}^{n} u_{i} f_{i} + x_{o} \left(\frac{1}{n}\right) \sum_{i=1}^{n} f_{i} $$

Now,

$$ \bar{\mathbf{u}} = \left(\frac{1}{n}\right) \sum_{i=1}^{n} \mathbf{u}_{i} \mathbf{f}_{i} $$

$$ \left(\frac{1}{n}\right)\sum_{i=1}^{n} f_{i} = 1 $$ , where $n = \sum_{i=1}^{n} f_{i}$

$$ C \left(\frac{1}{n}\right) \sum_{i=1}^{n} u_{i} f_{i} $$

$= C\bar{u}$

$$ \mathbf{x}_{o} \left(\frac{1}{n}\right) \sum_{i=1}^{n} \mathbf{f}_{i} = \mathbf{x}_{o} $$

$$ \overline{x} = C \left(\frac{1}{n}\right) \sum_{i=1}^{n} u_{i} f_{i} + x_{o} \left(\frac{1}{n}\right) \sum_{i=1}^{n} f_{i} $$

$$ = C\overline{u} + x_0 $$

The previous example which used table 3-5 dealt with values which all had a frequency of one. To compute the mean of the values shown in table 3-6 will involve varied frequencies and is done as follows:

We use the formula

$$ \bar{\mathbf{x}} = \mathbf{C}\bar{\mathbf{u}} + \mathbf{x}_{0} \tag{3} $$

and by inspection of table 3-6 find that

$$ C = 10 $$

$$ x_0 = 163.5 $$

The next step is to determine u; that is,

$$ \overline{\mathbf{u}} = \left(\frac{1}{n}\right) \sum_{i=1}^{n} \mathbf{u}_{i} \mathbf{f}_{i} $$

$$ n = 42 $$

$$ \sum_{i=1}^{n} u_i f_i = +9 $$

$$ \overline{u} = \frac{1}{42} \left( + \frac{9}{1} \right) $$ $$ = \frac{9}{42} $$

Table 3-6.—Coded frequency distribution.

<table>
<colgroup>
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
</colgroup>
<tbody>
<tr>
<th>Class boundaries</th>
<th>Frequency<br />
f</th>
<th>Class marks<br />
x</th>
<th>Code<br />
u</th>
<th>(Code) (Freq.)<br />
uf</th>
</tr>
&#10;<tr>
<td>128.5 - 138.5</td>
<td>2</td>
<td>133.5</td>
<td>- 3</td>
<td>- 6</td>
</tr>
<tr>
<td>138.5 - 148.5</td>
<td>4</td>
<td>143.5</td>
<td>- 2</td>
<td>- 8</td>
</tr>
<tr>
<td>148.5 - 158.5</td>
<td>7</td>
<td>153.5</td>
<td>- 1</td>
<td>- 7</td>
</tr>
<tr>
<td>158.5 - 168.5</td>
<td>11</td>
<td>163.5</td>
<td>0</td>
<td>0</td>
</tr>
<tr>
<td>168.5 - 178.5</td>
<td>9</td>
<td>173.5</td>
<td>+ 1</td>
<td>+ 9</td>
</tr>
<tr>
<td>178.5 - 188.5</td>
<td>6</td>
<td>183.5</td>
<td>+ 2</td>
<td>+ 12</td>
</tr>
<tr>
<td>188.5 - 198.5</td>
<td><u>3</u></td>
<td>193.5</td>
<td>+ 3</td>
<td>+ 9</td>
</tr>
<tr>
<td></td>
<td>42</td>
<td></td>
<td></td>
<td>+ 9</td>
</tr>
</tbody>
</table>

Substituting into equation (3), find that

$$ \overline{x} = 10 \left(\frac{9}{42}\right) + 163.5 $$ $$ = \frac{90}{42} + 163.5 $$ $$ = 2.14 + 163.5 $$ $$ = 165.64 $$

To show the usefulness of coding, we will now compute (the long way) the mean of the class marks of table 3-6 by use of the formula

$$ \mathbf{x} = \frac{1}{n} \sum_{i=1}^{n} \mathbf{x}_{i} \mathbf{f}_{i} $$ $$ = \frac{1}{42} \sum_{i=1}^{n} \mathbf{x}_{i} \mathbf{f}_{i} $$

and the products of the $x_i f_i$ 's are

$$ 133.5 \times 2 = 267.0 $$ $$ 143.5 \times 4 = 574.0 $$ $$ 153.5 \times 7 = 1074.5 $$ $$ 163.5 \times 11 = 1798.5 $$ $$ 173.5 \times 9 = 1561.5 $$ $$ 183.5 \times 6 = 1101.0 $$ $$ 193.5 \times 3 = 580.5 $$

$$ \frac{1}{42} \sum_{i=1}^{n} x_i f_i $$ $$ = \frac{1}{42} (6957.0) $$ $$ = \frac{6957.0}{42} $$ $$ = 165.64 $$

Notice that $\bar{\mathbf{x}}$ was the same in each case, but in the first case far less computation was required.

1\. Find $\bar{x}$ in table 3-7 by completing the indicated columns and using coding, and check your answer by using the formula

$$ \bar{\mathbf{x}} = \frac{1}{n} \sum_{i=1}^{n} \mathbf{x}_{i} \mathbf{f}_{i} $$

2\. Compute, by coding, $\bar{x}$ in table 3-3.

1\. $$ \bar{x} = 182.42 $$

2\. $$ \bar{x} = 174.3 $$

Table 3-7.-Practice problem.

<table>
<colgroup>
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
</colgroup>
<tbody>
<tr>
<th>Class boundaries</th>
<th>Frequency</th>
<th>Class marks</th>
<th>Code</th>
<th>(Code) (Freq.)</th>
</tr>
&#10;<tr>
<td></td>
<td>f</td>
<td>x</td>
<td>u</td>
<td>uf</td>
</tr>
<tr>
<td>138.2 - 148.2<br />
148.2 - 158.2<br />
158.2 - 168.2<br />
168.2 - 178.2<br />
178.2 - 188.2<br />
188.2 - 198.2<br />
198.2 - 208.2<br />
208.2 - 218.2<br />
218.2 - 228.2</td>
<td>4<br />
6<br />
13<br />
15<br />
17<br />
14<br />
11<br />
8<br />
2<br />
90</td>
<td>143.2<br />
153.2<br />
163.2</td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

### MEDIAN

In an ordered array of values, the value which has as many values above it as below it is called the median. In some cases the median may be a point rather than a value. This occurs when there is an even number of values and will be explained by a following example.

When we have a very large or small value, as compared to the other values in the array, the median is generally superior to the mean as a measure of central tendency. This is because the large or small value will cause the mean to move away from the major grouping of the values.

EXAMPLE: Compare the mean and median of the values 2, 3, 3, 5, 6, 9, 133.

SOLUTION: We find the mean to be

$$ \frac{161}{7} = 23 $$

The median is the middle number in the ordered array which is the number 5. Notice that more of the values cluster above and below the 5 than about the mean of 23.

Also, the median may be used in cases where items are arranged according to merit rather than value. For example, workers may be rated by their ability; then, the median of the abilities of the workers is the rating of the middle worker in the array.

Generally, then, the median is a measure of position rather than a measure of value.

EXAMPLE: Find the median of the following values: 7, 6, 5, 3, 2, 2, 1.

SOLUTION: Arrange the values in an ordered array as

Then, by inspection, find the number which has as many values above it as below it: 3.

EXAMPLE: Find the median of the values 9, 9, 7, 6, 5, 4.

SOLUTION: The values in ordered array form are

We find no middle value; therefore, the median is the mean of the two middle values; that is,

$$ \overline{X} = \frac{7+6}{2} $$ $$ = 6.5 $$

which is the median for the set of values given.

Notice that $\overline{X}$ in this case is the mean of only the two values 6 and 7 and not the entire array. We will designate the median by Md.

EXAMPLE: Find and compare the median of each of the following arrays; that is, A and B:

|          |          |
|----------|----------|
| <u>A</u> | <u>B</u> |
| 9        | 50       |
| 8        | 48       |
| 7        | 10       |
| 6        | 6        |
| 5        | 3        |
| 4        | 2        |
| 3        | 1        |

SOLUTION: The median of both A and B is 6. In this case the median should not be used to compare A and B because of the wide range of B values and the close grouping of A values. In this case the means would give a better comparison. In some cases the median will give a more realistic meaning to a set of values.

EXAMPLE: In a small organization the salaries of the 5 employees are

|          |         |
|----------|---------|
| Employee | Salary  |
| Α        | \$ 7600 |
| В        | \$ 4900 |
| C        | \$ 4700 |
| D        | \$ 4500 |
| E        | \$ 4300 |

The median of the salaries is \$ 4700. The mean of the salaries is

$$ \overline{X} = \frac{7600 + 4900 + 4700 + 4500 + 4300}{5} $$ $$ = \frac{26000}{5} $$ \$\$ = \$5200 \$\$ Notice that with

\$\$ Md = \$4700 \$\$

$$ \overline{X} = \$ 5200 $$

the median is more representative than the mean because four of the five employees have salaries less than the mean.

### MODE

In a distribution the value which occurs most often is called the mode. When two or more values occur most often, rather than just one value, there will be more than one mode.

EXAMPLE: Find the mode of the values 7, 9, 11, 7, 8, 6, 6, 7, 5.

SOLUTION: By inspection, the value which occurs most often is 7; therefore, the mode is 7. It is indicated by writing

$$ Mo = 7 $$

EXAMPLE: Find the mode of the values 18, 20, 17, 17, 16, 16, 15, 16, 17, 20.

SOLUTION: By inspection, the values which occur most often are 16 and 17; therefore,

$$ Mo = 16 $$ and 17

In this case there are two modes.

### RANGE

The range of a set of values or of an array is defined as the difference between the largest and smallest values. The range in the preceding example is the high value (20) minus the low value (15) which is

$$ 20 - 15 = 5 = r \text{ (range)} $$

PROBLEMS: Find the mean, median, mode, and range in the following:

- 1\. 17, 19, 31, 21, 34, 6, 8, 9, 17
- 2\. 100, 60, 80, 80, 60, 60, 70, 50
- 3\. 7.2, 3.7, 6.2, 10.3, 11.9

$$ 1. \quad \overline{X} = 18 $$

$$ Md = 17 $$

$$ Mo = 17 $$

$$ r = 28 $$

$$ 2. \quad \overline{X} = 70 $$

$$ Md = 65 $$

$$ Mo = 60 $$

$$ r = 50 $$

3\. $$ \overline{X} = 7.86 $$

$$ Md = 7.2 $$

$$ Mo = none $$

$$ r = 8.2 $$

### GEOMETRIC MEAN

The geometric mean is sometimes used to average a set of percentages or other ratios. The geometric mean is found in the same manner as the arithmetic mean except that logarithms are used. The geometric mean is also useful when the variables have the characteristics of a geometric progression or sequence. The formula for the geometric mean is

$$ G = \sqrt[n]{X_1 \cdot X_2 \cdot X_3 \cdot \cdot \cdot X_n} $$

This formula may be changed as follows, by taking logarithms on both sides:

$$ \log G = \log \sqrt[n]{X_1 \cdot X_2 \cdot X_3 \cdot \cdots \cdot X_n} $$ $$ = \log (X_1 \cdot X_2 \cdot X_3 \cdot \cdots \cdot X_n)^{\frac{1}{n}} $$ $$ = \left(\frac{1}{n}\right) \log (X_1 \cdot X_2 \cdot X_3 \cdot \cdots \cdot X_n) $$ $$ = \frac{\log (X_1 \cdot X_2 \cdot X_3 \cdot \cdots \cdot X_n)}{n} $$ $$ = \frac{\log X_1 + \log X_2 + \log X_3 + \cdots + \log X_n}{n} $$ $$ \log G = \frac{\sum_{i=1}^{n} \log x_i}{n} $$

By definition, the geometric mean of X is

**EXAMPLE:** Find the arithmetic mean and the geometric mean of the price:earning ratios for the stocks as shown in table 3-8.

SOLUTION: Find the logarithms of X and write the column of log X and find totals.

Table 3-8.—Geometric mean.

<table style="width:99%;">
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<tbody>
<tr>
<th>Stock</th>
<th>Price earning ratio (x)</th>
<th>Log of price:earn-<br />
ing ratio (log x)</th>
</tr>
&#10;<tr>
<td>I<br />
II<br />
III<br />
IV<br />
V</td>
<td>18.2<br />
17.3<br />
16.8<br />
14.5<br />
31.2</td>
<td>1.2601<br />
1.2380<br />
1.2253<br />
1.1614<br />
1.4942</td>
</tr>
<tr>
<td></td>
<td>98.0</td>
<td>6.3790</td>
</tr>
</tbody>
</table>

The arithmetic mean is

$$ \overline{X} = \frac{\sum_{i=1}^{n} x_i}{n} $$ $$ = \frac{98}{5} $$ $$ = 19.6 $$

The geometric mean is

$$ \log G = \frac{\sum_{i=1}^{n} \log x_i}{n} $$ $$ = \frac{6.3790}{5} $$ $$ = 1.2758 $$

PROBLEM: Find the arithmetic and geometric mean of the following:

|      |      |        |
|------|------|--------|
| Item | X    | log X  |
| I    | 32,6 | 1.5132 |
| II   | 17,2 | 1.2355 |
| Ш    | 9.6  | 0.9823 |
| IV   | 21.7 | 1.3365 |
| V    | 33.1 | 1.5198 |
| VI   | 15.8 | 1.1987 |

arithmetic mean is 21.66 geometric mean is 19.84

### HARMONIC MEAN

In certain cases the harmonic mean serves a useful purpose. Although this mean is generally not found in statistics, it is a method of describing a set of numbers and will be explained.

When averages are desired where equal times are involved, the arithmetic mean of speeds is used and when equal distances are given the harmonic mean is useful.

EXAMPLE: An automobile travels for 3 hours at a rate of 60 miles per hour, then travels for 3 hours at a rate of 70 miles per hour. What is the average speed of the automobile?

SOLUTION: Equal times are involved; therefore, the arithmetic mean of the automobile speed is

$$ \overline{X} = \frac{\sum_{i=1}^{n} X_i}{n} $$ $$ \overline{X} = \frac{60 + 70}{2} $$ $$ = \frac{130}{2} $$ $$ = 65 $$

EXAMPLE: An automobile travels 200 miles at a rate of 60 miles per hour and the next 200 miles at a rate of 70 miles per hour. What is the average speed of the automobile?

SOLUTION: Equal distances are involved, resulting in unequal times for the two rates. Therefore, the harmonic mean is more accurate than the arithmetic mean. It is found as follows:

$$ H = \frac{n}{\frac{1}{X_1} + \frac{1}{X_2} + \dots + \frac{1}{X_n}} $$ $$ = \frac{n}{\sum_{i=1}^{n} \frac{1}{X_i}} $$ $$ = \frac{2}{\frac{1}{60} + \frac{1}{70}} $$ $$ = \frac{2}{\frac{130}{4200}} $$ $$ = 2\left(\frac{420}{13}\right) $$ $$ = 64.6 $$

The difference in the averages is explained by the fact that the automobile in the first example traveled a total distance of 390 miles in 6 hours or at an average speed of 65 miles per hour. The automobile in the second example traveled 400 miles in 3.33 hours plus 2.86 hours or 6.19 hours which is an average speed of 64.6 miles per hour.

The fallacy of using "averaging" (arithmetic mean) when times are unequal may be demonstrated even more dramatically by finding the "average" speed of an automobile which travels 595 miles at a speed of 60 miles per hour and travels the final 5 miles of a 600-mile trip at 20 miles per hour.

PROBLEM: An automobile travels 100 miles at a speed of 50 miles per hour, 100 miles at a speed of 45 miles per hour and 100 miles at a speed of 70 miles per hour. What is the average speed of the automobile?

ANSWER: 53.09 miles per hour.

### MEASURES OF VARIABILITY

To this point we have discussed averages or means of sets of values. While the mean is a useful tool in describing a characteristic of a set of values, it does not indicate how the values are dispersed about the mean. That is, the values 20,50, and 80 have the same mean as 45,50, and 55 although in the first case the dispersion and range is much greater. In describing a set of values we need to know not only the mean but also how the values are dispersed about the mean.

Generally, when the dispersion is small, the average is a reliable description of the values; and if the dispersion is great, the average is not typical of the values, unless the number of values is very large.

### MEAN DEVIATION

The mean deviation is defined as the arithmetic mean of the absolute values of the deviations from the mean. In the set of values 45, 50, and 55, the mean deviation, given by the formula

M. D. = $$ \frac{1}{n} \sum_{i=1}^{n} |X_i - \overline{X}| $$

where the mean $(\overline{X})$ is 50, is shown as

|          |                        |               |
|----------|------------------------|---------------|
| values X | $|X_i - \overline{X}|$ | of deviations |
| 55       | \| 55-50 \|            | = 5           |
| 50       | \| 50-50 \|            | = 0           |
| 45       | 45-50                  | **=** 5       |

and the mean of the absolute values of the deviations is

$$ \frac{5+0+5}{3} $$ $$ =\frac{10}{3} $$ $$ =3.33 $$

Notice that the absolute value of the deviations is used because the mean of the deviations would be zero; that is,

$$ X_i - \overline{X} = deviation $$  
$55-50 = 5$  
$50-50 = 0$  
$45-50 = -5$

and the mean would be

$$ \frac{5+0-5}{3} $$ $$ =\frac{0}{3} $$ $$ =0 $$

The mean deviation of the values 20, 50, and 80 is

M. D. = $$ \frac{1}{n} \sum_{i=1}^{n} |X_i - \overline{X}| $$  
= $\frac{1}{3} (30 + 0 + 30)$  
= $\frac{60}{3}$  
= 20

EXAMPLE: Find the mean deviation of the values 72, 60, 85, 90, 63, 80, 90, 93, and 87. SOLUTION: Make an array with columns for X and $|X_1 - \overline{X}|$ as follows:

Determine the mean as

$$ \overline{X} = \frac{1}{n} \sum_{i=1}^{n} X_i $$ $$ = \frac{1}{9} (720) $$ $$ = 80 $$

then complete the column for $|X_i - \overline{X}|$ as

|     |                        |
|-----|------------------------|
| X   | $|X_i - \overline{X}|$ |
| 93  | 13                     |
| 90  | 10                     |
| 90  | 10                     |
| 87  | 7                      |
| 85  | 5                      |
| 80  | 0                      |
| 72  | 8                      |
| 63  | 17                     |
| 60  | 20                     |

Now,

M. D. = $$ \frac{1}{n} \sum_{i=1}^{n} (X_i - \overline{X}) $$  
= $\frac{1}{9} (13 + 10 + 10 + 7 + 5 + 0 + 8 + 17 + 20)$  
= $\frac{90}{9}$  
= 10

PROBLEMS: Find the mean deviation for each set of values given.

- 1\. 7, 9, 11, 20, 15
- 2\. 2, 2, 3, 4, 5

ANSWERS:

- 1\. 4.08
- 2\. 1.04

To this point in our discussion of mean deviation we have dealt with arrays of values. If we desire to find the mean deviation of a frequency distribution, we need only modify the formula for mean deviation; that is,

M. D. = $$ \frac{1}{n} \sum_{i=1}^{n} |X_i - \overline{X}| $$

is written to include frequency (f;) as follows:

M. D. = $$ \frac{1}{n} \sum_{i=1}^{n} |X_i - \overline{X}| f_i $$

EXAMPLE: Find the mean deviation of the following values:

SOLUTION: Write the frequency distribution as follows:

|     |     |                        |                            |
|-----|-----|------------------------|----------------------------|
| X   | f   | $|X_i - \overline{X}|$ | $|X_i - \overline{X}| f_i$ |
| 20  | 1   | 4.6                    | 4.6                        |
| 18  | 1   | 2.6                    | 2.6                        |
| 17  | 2   | 1.6                    | 3.2                        |
| 16  | 1   | 0.6                    | 0.6                        |
| 15  | 2   | 0.4                    | 0.8                        |
| 13  | 3   | 2.4                    | 7.2                        |
| 12  | 1   | 3.4                    | 3.4                        |

where $\overline{X} = 15.4$ and

M. D. = $$ \frac{1}{n} \sum_{i=1}^{n} |X_i - \overline{X}| f_i $$  
= $\frac{1}{11} [1(4.6) + 1(2.6) + 2(1.6) + 1(0.6) + 2(0.4) + 3(2.4) + 1(3.4)]$  
= $\frac{1}{11} (4.6 + 2.6 + 3.2 + 0.6 + 0.8 + 7.2 + 3.4)$  
= 2.04

PROBLEM: Find the mean deviation of the grades in table 3-4.

ANSWER: 8.31

### STANDARD DEVIATION

While the mean deviation is a useful tool in statistics, the standard deviation is the most important measure of variability. The standard deviation is the square root of the mean of the squares of the deviations from the mean; that is,

$$ \sigma = \sqrt{\frac{1}{n} \sum_{i=1}^{n} (X_i - \overline{X})^2} $$

The symbol $\sigma$ (lower case sigma) designates the standard deviation. Notice that instead of using the absolute value of $X_i - \overline{X}$ as in the computation of the mean deviation, we square $X_i - \overline{X}$ and then find the square root of the sum of $(X_i - \overline{X})^2$ divided by n.

EXAMPLE: Find the standard deviation of the values 60, 70, 75, 65, 70, 80.

SOLUTION: Make a table as follows:

|  |  |  |
|----|----|----|
| x | $\mathbf{X}_{\mathbf{i}}$ - $\overline{\mathbf{X}}$ | $(\mathbf{X_i} - \overline{\mathbf{X}})^2$ |
| 80 | \+ 10 | 100 |
| 75 | \+ 5 | 25 |
| 70 | 0 | 0 |
| 70 | 0 | 0 |
| 65 | \- 5 | 25 |
| 60 | \- 10 | 100 |
|  |  | 250 |

$$ \sigma = \sqrt{\frac{1}{n} \sum_{i=1}^{n} (X_i - \overline{X})^2} $$ $$ = \sqrt{\frac{1}{6} (250)} $$ $$ = \sqrt{41.7} $$ $$ = 6.45 $$

This indicates that the standard deviation of the values from the mean of 70 is 6.45.

**EXAMPLE:** Find the standard deviation of the values 2, 2, 3, 4, 5.

|  |  |  |
|----|----|----|
| x | $\mathbf{X_i}$ - $\overline{\mathbf{X}}$ | $(\mathbf{X}_{\mathbf{i}} - \overline{\mathbf{X}})^2$ |
| 2 | -1.2 | 1.44 |
| 2 | -1.2 | 1.44 |
| 3 | -0.2 | 0.04 |
| 4 | +0.8 | 0.64 |
| 5 | +1.8 | 3.24 |
|  |  | 6.80 |

$$ \sigma = \sqrt{\frac{1}{n} \sum_{i=1}^{n} (X_i - \overline{X})^2} $$ $$ = \sqrt{\frac{1}{5} (6.80)} $$ $$ = \sqrt{1.36} $$ $$ = 1.166 $$

In the two previous examples we used n as the divisor, but in many cases, especially where n is small, the formula is modified by the use of n-1 in place of n; that is,

$$ \sigma = \sqrt{\frac{1}{n} \sum_{i=1}^{n} (X_i - \overline{X})^2} $$

is the standard deviation for a large population and

$$ s = \sqrt{\frac{1}{n-1} \sum_{i=1}^{n} (X_i - \bar{X})^2} $$

is the formula for standard deviation when the population is small. In some cases, s is called the sample standard deviation. The latter is commonly used in statistics. In the previous example the value for s is

$$ s = \sqrt{\frac{1}{4}} (6.80) $$ $$ = \sqrt{1.70} $$ $$ = 1.3 $$

and gives a better estimate of the standard deviation of the population from which the sample was taken.

We have shown examples where the frequency of occurrence of each value was considered individually. To use the formula for standard deviation with a frequency distribution, we need only include $f_i$ ; that is,

$$ s = \sqrt{\frac{1}{n-1} \sum_{i=1}^{n} (X_i - \overline{X})^2 f_i} $$

EXAMPLE: Find the standard deviation of the values 80, 75, 75, 70, 65, 65, 65, 60.

|     |     |
|-----|-----|
| X   | f   |
| 80  | 1   |
| 75  | 2   |
| 70  | 1   |
| 65  | 3   |
| 60  | 1   |

$$ \overline{X} = \frac{1}{n} \sum_{i=1}^{n} X_{i} f_{i} $$ $$ = \frac{1}{8} [1(80) + 2(75) + 1(70) + 3(65) + 1(60)] $$ $$ = \frac{1}{8} (80 + 150 + 70 + 195 + 60) $$ $$ = 69.37 $$

Now write the following tabulation:

|  |  |  |  |  |
|----|----|----|----|----|
| x | f | $\mathbf{X}_{\mathrm{i}}$ - $\overline{\mathbf{X}}$ | $(\mathbf{X_i} - \overline{\mathbf{X}})^2$ | $(\mathbf{X_i} - \overline{\mathbf{X}})^2 \mathbf{f_i}$ |
| 80 | 1 | 10.63 | 112.99 | 112.99 |
| 75 | 2 | 5.63 | 31.69 | 63.38 |
| 70 | 1 | .63 | .39 | .39 |
| 65 | 3 | -4.37 | 19.09 | **57.27** |
| 60 | 1 | -9.37 | 87.79 | 87.79 |
|  |  |  |  | 321.82 |

$$ s = \sqrt{\frac{1}{n-1}} \sum_{i=1}^{n} (X_i - \overline{X})^2 f_i $$ $$ = \sqrt{\frac{1}{7} (321.82)} $$ $$ = \sqrt{45.97} $$ $$ = 6.78 $$

In order to simplify our calculations, we resort to the use of coding as we did with the mean. We know that

$$ X_i = Cu_i + X_0 $$

$$ \overline{X} = C\overline{u} + X_0 $$

and by subtracting the second equation from the first equation we have

$$ X_{i} = Cu_{i} + X_{o} $$ $$ (-) \overline{X} = C\overline{u} + X_{o} $$ $$ X_{i} - \overline{X} = Cu_{i} + X_{o} - (C\overline{u} + X_{o}) $$ $$ = Cu_{i} + X_{o} - C\overline{u} - X_{o} $$ $$ = Cu_{i} - C\overline{u} $$ $$ = C(u_{i} - \overline{u}) $$

Substitute

$$ X_i - \overline{X} = C(u_i - \overline{u}) $$

in the formula for standard deviation

$$ s = \sqrt{\frac{1}{n-1} \sum_{i=1}^{n} (X_i - \overline{X})^2 f_i} $$ $$ = \sqrt{\frac{1}{n-1} \sum_{i=1}^{n} [C(u_i - \overline{u})]^2 f_i} $$ $$ = \sqrt{\frac{1}{n-1} \sum_{i=1}^{n} C^2 (u_i - \overline{u})^2 f_i} $$ $$ = C \sqrt{\frac{1}{n-1} \sum_{i=1}^{n} (u_i - \overline{u})^2 f_i} $$

In the previous example, because the difference between values is a constant which is 5, we may write

$\Sigma (\mathbf{u}_i - \bar{\mathbf{u}})^2 \mathbf{f}_i$

= $\Sigma \mathbf{u}_{i}^{2} \mathbf{f}_{i} - 2 \Sigma \mathbf{u}_{i} \mathbf{u} \mathbf{f}_{i} + \Sigma \mathbf{u}^{2} \mathbf{f}_{i}$

= $\Sigma u_i^2 f_i - 2 \overline{u} \Sigma u_i f_i + \overline{u}^2 \Sigma f_i$

\$\$ \begin{array}{ccc \$\$

$$ \bar{u} = \frac{1}{n} \sum_{i=1}^{n} u_{i} f_{i} $$ $$ = \frac{1}{8} (-1) $$ $$ = -\frac{1}{8} $$ $$ = -0.125 $$

$$ s = C \sqrt{\frac{1}{n-1} \sum_{i=1}^{n} (u_i - \bar{u})^2 f_i} $$ $$ = C \sqrt{\frac{1}{n-1} (12.84)} $$ $$ = 5 \sqrt{\frac{12.84}{7}} $$ $$ = 5 \sqrt{1.834} $$ $$ = 5 (1.354) $$ $$ = 6.77 $$

A simpler method for calculating the standard deviation is by changing the formula

$$ s = C \sqrt{\frac{1}{n-1} \sum_{i=1}^{n} (u_i - \bar{u})^2 f_i} $$

by the following algebraic manipulations and, omitting the limits to simplify calculations, we have

$$ = \sum u_i^2 f_i - 2 \left(\frac{1}{n}\right) \left(\sum u_i f_i\right)^2 + \left(\frac{\sum u_i f_i}{n}\right)^2 \sum f_i $$ $$ = \sum u_i^2 f_i - \left(\frac{2}{n}\right) \left(\sum u_i f_i\right)^2 + \left(\sum u_i f_i\right)^2 \frac{\sum f_i}{n^2} $$ $$ = \sum u_i^2 f_i - \left(\frac{2}{n}\right) \left(\sum u_i f_i\right)^2 + \left(\sum u_i f_i\right)^2 \left(\frac{1}{n}\right) $$ $$ = \sum u_i^2 f_i - \left(\frac{1}{n}\right) \left(\sum u_i f_i\right)^2 $$

$$ s = C \sqrt{\frac{1}{n-1} \left[ \sum_{i=1}^{n} u_i^2 f_i - \frac{1}{n} \left( \sum_{i=1}^{n} u_i f_i \right)^2 \right]} $$

The previous example is solved by writing

|     |     |     |           |         |
|-----|-----|-----|-----------|---------|
| X   | f   | u   | uf        | $u^2$ f |
| 80  | 1   | +2  | +2        | 4       |
| 75  | 2   | +1  | +2        | 2       |
| 70  | 1   | 0   | 0         | 0       |
| 65  | 3   | -1  | -3        | 3       |
| 60  | 1   | -2  | <u>-2</u> | 4       |
|     |     |     | -1        | 13      |

$$ s = C \sqrt{\frac{1}{n-1} \left[ \sum u_i^2 f_i - \frac{1}{n} \left( \sum u_i f_i \right)^2 \right]} $$ $$ = 5 \sqrt{\frac{1}{7} \left[ 13 - \frac{1}{8} (1) \right]} $$ $$ = 5 \sqrt{\frac{1}{7} \left( 12 \frac{7}{8} \right)} $$

$$ s = 5\sqrt{\frac{1}{7} \cdot \frac{(103)}{8}} $$ $$ = 5\sqrt{\frac{103}{56}} $$ $$ = 5\sqrt{1.84} $$ $$ = 5(1.36) $$ $$ = 6.80 $$

**EXAMPLE:** Find the standard deviation of the values

|     |     |           |           |           |
|-----|-----|-----------|-----------|-----------|
| X   | f   | u         | uf        | $u^2$ f   |
| 80  | 3   | +2        | 6         | 12        |
| 70  | 4   | +1        | 4         | 4         |
| 60  | 7   | 0         | 0         | 0         |
| 50  | 6   | -1        | -6        | 6         |
| 40  | 4   | -2        | -8        | 16        |
| 30  | \_2 | <u>-3</u> | <u>-6</u> | <u>18</u> |
|     | 26  |           | -10       | 56        |

$$ \mathbf{s} = \mathbf{C} \sqrt{\frac{1}{n-1} \left[ \sum \mathbf{u_i}^2 \mathbf{f_i} - \frac{1}{n} \left( \sum \mathbf{u_i} \mathbf{f_i} \right)^2 \right]} $$

$$ = 10 \sqrt{\frac{1}{25} \left[ 56 - \frac{1}{26} (100) \right]} $$

$$ = 10 \sqrt{\frac{1}{25} \left( 56 - \frac{100}{26} \right)} $$

- $= 10 \sqrt{2.086}$
- = 10 (1.444)
- = 14.4

PROBLEM: Find the standard deviation, by coding, of

|     |     |
|-----|-----|
| x   | f   |
| 86  | 1   |
| 81  | 3   |
| 76  | 11  |
| 71  | 13  |
| 66  | 9   |
| 61  | 4   |
| 56  | 2   |

ANSWER: Approximately 6.6.

When calculating the standard deviation of ungrouped or raw values, we may use, instead of

$$ s = \sqrt{\frac{1}{n-1} \sum_{i=1}^{n} (x_i - \overline{X})^2} $$

the formula

$$ s = \sqrt{\frac{\sum X^2 - \frac{(\sum X)^2}{n}}{n-1}} $$

where X is the symbol representing the original values.

EXAMPLE: Find the standard deviation of the values 80, 75, 75, 70, 65, 65, 65, and 60. SOLUTION: Write

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<th>X</th>
<th>Χ²</th>
</tr>
&#10;<tr>
<td>80</td>
<td>6400</td>
</tr>
<tr>
<td>75</td>
<td>5625</td>
</tr>
<tr>
<td>75</td>
<td>5625</td>
</tr>
<tr>
<td>70</td>
<td>4900</td>
</tr>
<tr>
<td>65</td>
<td>4225</td>
</tr>
<tr>
<td>65</td>
<td>4225</td>
</tr>
<tr>
<td>65</td>
<td>4225</td>
</tr>
<tr>
<td>_60</td>
<td>3600</td>
</tr>
<tr>
<td>555</td>
<td>38825</td>
</tr>
<tr>
<td></td>
<td>80<br />
75<br />
75<br />
70<br />
65<br />
65<br />
65</td>
</tr>
</tbody>
</table>

$$ s = \sqrt{\frac{\sum x^2 - \frac{(\sum x)^2}{n}}{n-1}} $$ $$ = \sqrt{\frac{38825 - \frac{(555)^2}{8}}{7}} $$ $$ = \sqrt{\frac{38825 - 38503}{7}} $$ $$ = \sqrt{\frac{322}{7}} $$ $$ = \sqrt{46} $$ $$ = 6.78 $$

which agrees with a previous problem in which we used the formula

$$ \mathbf{s} = \sqrt{\frac{1}{n-1} \sum_{i=1}^{n} (\mathbf{X}_{i} - \overline{\mathbf{X}})^{2} f_{i}} $$

Notice that $\mathbf{f}_i$ is included in this formula. We could have grouped our values and used the formula

$$ s = \sqrt{\frac{\sum X^2 f_i - \frac{(\sum X f_i)^2}{n}}{n-1}} $$

which is the formula for grouped values.

EXAMPLE: Compare the standard deviation of the values 82, 80, 80, 78, 77, 66, and 62 found by both

$$ s = \sqrt{\frac{1}{n-1} \sum_{i=1}^{n} (X_i - \overline{X})^2 f_i} $$

$$ s = \sqrt{\frac{\sum X^2 f_i - \frac{(\sum X f_i)^2}{n}}{n-1}} $$

\$\$ \begin{array}{ccc \$\$

$$ \overline{X} = \frac{1}{n} \sum X_i f_i $$ $$ = \frac{1}{7} (525) $$ $$ = 75 $$

$$ s = \sqrt{\frac{1}{n-1} \sum_{i=1}^{n} (X_i - \overline{X})^2 f_i} $$ $$ = \sqrt{\frac{1}{6} (362)} $$ $$ = \sqrt{\frac{362}{6}} $$ $$ = \sqrt{60.3} $$ $$ = 7.76 $$

$$ s = \sqrt{\frac{\sum X^2 f_i - \frac{(\sum X f_i)^2}{n}}{n-1}} $$ $$ = \sqrt{\frac{39737 - \frac{275625}{7}}{6}} $$ $$ = \sqrt{\frac{362}{6}} $$ $$ = \sqrt{60.3} $$ $$ = 7.76 $$

Statistical inference is the process of making "inferences," or deductions, concerning large numbers.

Statistical processes are based on studies of large amounts of data. However, it is virtually impossible to examine each person or object in a large group (population). Therefore, the common practice is to select a representative sample group of manageable size for detailed study.

This may be seen in the problem of determining the average height of all 15 year old boys in the United States. It would be impossible to measure each boy; therefore, a representative group is taken from the population and measured, then an inference is made to the population.

Prior to the discussion of sampling we will review combinations, permutations, and probability distributions (which were discussed in Mathematics, Vol. 2, NavPers 10071-B) and the interpretation of standard deviation.

### REVIEW

This section is the brief review of combinations, permutations, and probability. These subjects will be discussed in order that they may be related to distributions.

### COMBINATIONS

A combination is defined as a possible selection of a certain number of objects taken from a group with no regard given to order. For instance, if we choose two letters from A, B, and C, we could write the letters as

The order in which we wrote the letters is of no concern; that is, AB could be written BA but we would still have only one combination of the letters A and B.

The general formula for possible combinations of n objects taken r at a time is

$$ _{n}C_{r} = \frac{n!}{r!(n-r)!} $$

**EXAMPLE:** If we have available seven men and need a working party of four men, how many different groups may we possibly select?

$$ _{n}C_{r} = \frac{n!}{r!(n-r)!} $$

$$ n = 7 $$

$$ r = 4 $$

$$ _{n}^{C}_{r} = \frac{7!}{4!(7-4)!} $$ $$ = \frac{7!}{4!3!} $$ $$ = \frac{5 \cdot 6 \cdot 7}{3 \cdot 2 \cdot 1} $$ $$ = 35 $$

If a selection can be made in n ways, and after this selection is made, a second selection can be made in $n_2$ ways, and so forth for r ways, then the r selections can be made together in

$$ n_1 \cdot n_2 \cdot n_3 \cdot \cdots n_r $$ ways

EXAMPLE: In how many ways can a coach choose first a football team and then a basket-ball team if twenty boys go out for either team?

SOLUTION: The coach first may choose a football team. Write

$$ {}_{n}C_{r} = \frac{20!}{11!(20-11)!} $$ $$ = \frac{20!}{11!9!} $$ $$ = \frac{12 \cdot 13 \cdot 14 \cdot 15 \cdot 16 \cdot 17 \cdot 18 \cdot 19 \cdot 20}{9 \cdot 8 \cdot 7 \cdot 6 \cdot 5 \cdot 4 \cdot 3 \cdot 2 \cdot 1} $$ $$ = 167,960 $$

The coach then chooses a basketball team from the remaining nine boys. Write

$$ {}_{n}C_{r} = \frac{9!}{5!(9-5)!} $$ $$ = \frac{9!}{5!4!} $$ $$ = \frac{6 \cdot 7 \cdot 8 \cdot 9}{4 \cdot 3 \cdot 2} $$ $$ = 126 $$

Then, by the principle of choice, the coach may choose the two teams together in

$$ (167,960)(126) = 21,162,960 $$ ways

### PERMUTATIONS

Permutations are similar to combinations but extend the requirements of combinations by considering order. If we choose the letters A and B, we have only one combination; that is, AB—but we have two permutations. The two permutations are AB and BA where order is considered.

The general formula for possible permutations of n objects taken r at a time is

$$ _{n}p_{r} = \frac{n!}{(n-r)!} $$

EXAMPLE: If six persons are to fill three different positions in a company, in how many ways is it possible to fill the positions?

SOLUTION: Since any person may fill any position, we have a permutation of

$$ _{6}p_{3} = \frac{n!}{(n-r)!} $$ $$ = \frac{6!}{3!} $$ $$ = 4 \cdot 5 \cdot 6 $$ $$ = 120 $$

### Principle of Choice

The principle of choice holds for permutations as well as combinations.

EXAMPLE: Two positions are to be filled from a group of seven people. One position requires two people and the other requires three. In how many ways may the positions be filled?

SOLUTION: The first position may be filled by

$$ p_{r} = \frac{7!}{(7-2)!} $$ $$ = \frac{7!}{5!} $$ $$ = 6 \cdot 7 $$ $$ = 42 $$

and the second position may be filled using the remaining five people; that is,

$$ _{n}p_{r} = \frac{5!}{(5-3)!} $$ $$ = \frac{5!}{2!} $$ $$ = 60 $$

Therefore, both positions may be filled in

$$ (42)(60) = 2520 $$

### PROBABILITY

This section covers a review of probability in a somewhat new or different approach to the subject.

For an event that will result in any of n equally likely ways, with s indicating success and f indicating failure, the probability of success is

$$ p = \frac{s}{s + f} $$

$$ s + f = n $$

EXAMPLE: What is the probability that a die will land with a six showing?

SOLUTION: There is only one successful way the die can land and there are five ways of failure, therefore,

$$ s = 1 $$ $f = 5$

$$ p = \frac{s}{s+f} $$ $$ = \frac{1}{1+5} $$ $$ = \frac{1}{6} $$

If we assign the letter q to be the probability of failure and p the probability of success then,

$$ p = \frac{s}{s+f} $$

$$ q = \frac{f}{s + f} $$

$$ p + q = \frac{s}{s+f} + \frac{f}{s+f} = 1 $$

In the case of the die in the preceding example, the probability of failure of the six showing is

$$ f = 5 $$

$$ q = \frac{f}{s+f} $$ $$ = \frac{5}{1+5} $$

$$ =\frac{5}{6} $$

$$ p + q = \frac{1}{6} + \frac{5}{6} $$ $$ = 1 $$

Although the previous example is not a practical one, we will use this approach in our discussion of probability for the sake of understanding. The same rules we will discuss may be applied to practical situations, especially where the relative frequency is determined on the basis of adequate statistical samples. In these cases relative frequency is a close approximation to probability. Relative frequency is defined as the number of successful events divided by the total number of events. Relative frequency is empirical in nature; that is, it is deduced from previous occurrences.

When a coin is tossed three times, the probability that it falls heads exactly one time is shown in the outcomes as

$$ TTH, THT, HTT $$ (1)

and the other outcomes are

where group (1) are the favorable outcomes and group (2) are the unfavorable outcomes.

The probability that event A occurs is the ratio of the number of times A occurs to the total possible outcomes. If we let $P\{A\}$ denote the probability that event A will occur; let n(A) denote the number of outcomes which produce A; and let N denote the total number of outcomes, we may show this as

$$ P\{A\} = \frac{n(A)}{N} $$

$$ =\frac{3}{8} $$

which is really the favorable outcomes divided by the total number of trials.

In our first example, that of tossing a die, the probability of a six showing face up, if we let B be the event of the six showing, is given by

$$ P\{B\} = \frac{n(B)}{N} $$ $$ = \frac{1}{6} $$

Mutually Exclusive Events

Two or more events are called mutually exclusive if the occurrence of any one of them excludes the occurrence of the others. If two events are A and B, then

$$ P\{A + B\} = \frac{n(A) + n(B)}{N} $$ $$ = \frac{n(A)}{N} + \frac{n(B)}{N} $$

$$ P\{A\} = \frac{n(A)}{N} $$

$$ P\{B\} = \frac{n(B)}{N} $$

$$ P\{A + B\} = P\{A\} + P\{B\} $$

This is called the addition rule.

EXAMPLE: What is the probability of a five or a six showing face up if a die is tossed? SOLUTION: Let A be the five and B be the six. Then,

$$ P\{A\} = \frac{1}{6} $$

$$ P\{B\} = \frac{1}{6} $$

$$ P{A + B} = P{A} + P{B} $$  
= $\frac{1}{6} + \frac{1}{6}$  
= $\frac{1}{3}$

Dependent Events

Two or more events are said to be dependent if the occurrence or nonoccurrence of one of the events affects the probabilities of occurrence of any of the others. If two events are A and B then,

$$ P{AB} = P{A} P{B|A} $$

which indicates that the probability of two events occurring is equal to the probability of the first (A) times the probability of the second (B) when it is known that A has occurred. This is called the multiplication rule and $P\{B|A\}$ is referred to as conditional probability.

EXAMPLE: What is the probability of drawing, in two successive draws (one marble at a time), two black marbles if a box contains three white and two black marbles?

SOLUTION: Let the draws be A and B. Then

$$ P\{AB\} = P\{A\} P\{B|A\} $$

$$ \mathbf{P}\{\mathbf{A}\} = \frac{2}{5} $$

$$ P\{B \mid A\} = \frac{1}{4} $$

$$ P\{AB\} = \frac{2}{5} \cdot \frac{1}{4} $$ $$ = \frac{1}{10} $$

If two events A and B do not affect each other, then A is said to be independent of B and we write

$$ P{AB} = P{A} P{B} $$

where A and B are independent.

EXAMPLE: What is the probability that from a box containing three white and two black marbles we draw a white marble, replace it, and then draw a black marble?

SOLUTION: Let A and B be the events respectively, then

$$ P{AB} = P{A} P{B} $$

because one event does not affect the other event. Then

$$ \mathbf{P}\left\{\mathbf{A}\right\} = \frac{3}{5} $$

$$ P\{B\} = \frac{2}{5} $$

$$ P\{AB\} = \frac{3}{5} \cdot \frac{2}{5} $$ $$ = \frac{6}{25} $$

### DISTRIBUTIONS

In order to analyze the theory of probability through mathematical principles we must first discuss the formation of a mathematical model. While many types of data may be applied to a normal distribution curve, it should not be assumed that all sets of data conform to the curve. Data in the form of height and weight typically conform to the normal distribution curve. It is unlikely that data of a social nature would conform. Coin tossing is a form of data that does conform to the normal probability curve and we will use this type data for our discussion of distributions.

### BINOMIAL

When we toss a coin three times, we list the possible outcomes as

TTT, TTH, THT, HTT, THH, HTH, HHT, HHH

Since each toss of the coin is independent and

$$ P\{H\} = \frac{1}{2} $$

$$ \mathbf{P}\{\mathbf{T}\} = \frac{1}{2} $$

then the probability of TTT is

$$ P\{TTT\} = P\{T\} P\{T\} P\{T\} $$ $$ = \frac{1}{2} \cdot \frac{1}{2} \cdot \frac{1}{2} $$ $$ = \frac{1}{8} $$

The probability of each of the other outcomes is the same.

If we are interested in only the number of heads obtained we let x denote this and we may have 0, 1, 2, or 3 heads. In table form this is shown as

|         |     |     |     |     |     |     |     |     |
|---------|-----|-----|-----|-----|-----|-----|-----|-----|
| Outcome | TTT | ттн | тнт | нтт | тнн | нтн | ннт | ннн |
| x       | 0   | 1   | 1   | 1   | 2   | 2   | 2   | 3   |

Now, the probability of different values of $\boldsymbol{x}$ are

$$ P\{0\} = \frac{1}{8} $$ (TTT occurs once in the eight chances)

$$ \mathbf{P}\left\{1\right\} = \frac{3}{8} $$

$$ \mathbf{P}\left\{2\right\} = \frac{3}{8} $$

$$ P\left\{3\right\} = \frac{1}{8} $$

and in table form they appear as

<table>
<colgroup>
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
</colgroup>
<tbody>
<tr>
<th>х</th>
<th>0</th>
<th>1</th>
<th>2</th>
<th>3</th>
</tr>
<tr>
<th>P{x}</th>
<th>18</th>
<th>3 8</th>
<th>3 8</th>
<th>1<br />
8</th>
</tr>
&#10;</tbody>
</table>

If we now put this information into a histogram the distributions will appear as

|  |  |  |  |  |
|----|----|----|----|----|
|  | 1 | 3 8 | 3 8 |  |
|  | $\left[\frac{1}{8}\right]$ |  |  | $\left\lceil \frac{1}{8} \right\rceil$ |
| × | 0 | 1 | -2 | 3 |

and this is a representation of a frequency distribution of the probabilities.

If we toss a die three times and let x become the number of twos showing, we may form the table, where T is the two and N is not a two, by writing

|         |     |     |     |     |     |     |     |     |
|---------|-----|-----|-----|-----|-----|-----|-----|-----|
| Outcome | NNN | TNN | NTN | NNT | TTN | TNT | NTT | TTT |
| ×       | 0   | 1   | 1   | 1   | 2   | 2   | 2   | 3   |

Since the probabilities are different, that is

$$ P\{T\} = \frac{1}{6} $$

$$ P\{N\} = \frac{5}{6} $$

by use of the multiplication rule we may make a table as

|         |                                                       |
|---------|-------------------------------------------------------|
| Outcome | Probability                                           |
| NNN     | $\left(\frac{5}{6}\right)^3$                          |
| TNN     | $\left(\frac{1}{6}\right) \left(\frac{5}{6}\right)^2$ |
| NTN     | $\left(\frac{1}{6}\right) \left(\frac{5}{6}\right)^2$ |
| NNT     | $\left(\frac{1}{6}\right) \left(\frac{5}{6}\right)^2$ |
| TTN     | $\left(\frac{1}{6}\right)^2 \left(\frac{5}{6}\right)$ |
| TNT     | $\left(\frac{1}{6}\right)^2 \left(\frac{5}{6}\right)$ |
| NTT     | $\left(\frac{1}{6}\right)^2 \left(\frac{5}{6}\right)$ |
| TTT     | $\left(\frac{1}{6}\right)^3$                          |

Now, since each of the groups of events are mutually exclusive—for example, where we have two twos and one non-two (TTN, TNT, and NTT)—we add these together to find $P\{x\}$ . Instead of adding the same thing three times we multiply by three. This gives us the table entry for $P\{x\}$ where x = 2. We complete the table as follows:

<table style="width:100%;">
<colgroup>
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
</colgroup>
<tbody>
<tr>
<th>ĺ</th>
<th>х</th>
<th>0</th>
<th>1</th>
<th>2</th>
<th>3</th>
</tr>
<tr>
<th></th>
<th>P{ x}</th>
<th>(5) <sup>3</sup><br />
(6)</th>
<th>3 (1)(5)2</th>
<th>3 (1)2 (5)</th>
<th>(1 <sup>3</sup> )</th>
</tr>
&#10;</tbody>
</table>

$$ P\{0\} = \left(\frac{5}{6}\right)^3 = \frac{125}{216} $$

$$ P{1} = 3 \left(\frac{1}{6}\right) \left(\frac{5}{6}\right)^2 = \frac{75}{216} $$

$$ P{2} = 3 \left(\frac{1}{6}\right)^2 \left(\frac{5}{6}\right) = \frac{15}{216} $$

\$\$ P{3} = {1 \over 6}^3 = {1 \over 216} \$\$

If we let p be the probability of a two and q be the probability of not a two we may write

|      |     |                   |                  |     |
|------|-----|-------------------|------------------|-----|
| х    | 0   | 1                 | 2                | 3   |
| P{x} | q³  | 3q <sup>2</sup> p | 3qp <sup>2</sup> | p 3 |

This approach to frequency distributions is appropriate for small numbers of trials but when large numbers of trials are involved we rely upon the binomial distribution. This is given as

$$ \mathbf{P}\{\mathbf{x}\} = \frac{n!}{\mathbf{x}!(\mathbf{n} - \mathbf{x})!} \mathbf{p}^{\mathbf{X}} \mathbf{q}^{\mathbf{n} - \mathbf{X}} $$

Notice that

$$ \frac{n!}{x!(n-x)!} $$

is really

$$ _{n}C_{x} $$

$$ \mathbf{P}\{\mathbf{x}\} = {}_{\mathbf{n}}\mathbf{C}_{\mathbf{x}} \ \mathbf{p}^{\mathbf{X}} \mathbf{q}^{\mathbf{n} - \mathbf{X}} $$

In the die example the probability of one two showing is

$$ P\{x\} = {}_{n}C_{x} p^{X} q^{n-X} $$

$$ n = 3 $$

$$ p = \frac{1}{6} $$

$$ x = 1 $$

$$ q = \frac{5}{6} $$

$$ P\{1\} = {}_{3}C_{1} p^{1} q^{2} $$ $$ = \frac{3!}{1!(2)!} \left(\frac{1}{6}\right) \left(\frac{5}{6}\right)^{2} $$

$$ = 3 \left(\frac{1}{6}\right) \left(\frac{5}{6}\right)^2 $$

which agrees with our previous answer.

**EXAMPLE:** What is the probability of a single one showing in three tosses of a die?

$$ P\{x\} = {}_{n}C_{x} p^{x} q^{n-x} $$

$$ x = 1 $$

$$ n = 3 $$

$$ p = \frac{1}{6} $$

$$ q = \frac{5}{6} $$

therefore,

$$ P\{1\} = {}_{3}C_{1} \left(\frac{1}{6}\right) \left(\frac{5}{6}\right)^{2} $$ $$ = 3 \left(\frac{1}{6}\right) \left(\frac{5}{6}\right)^{2} $$

$$ =\frac{25}{72} $$

**EXAMPLE:** If a die is tossed five times, find the following probabilities $P\{x\}$ : x = 0, 1, 2, 3, 4, 5.

$$ P\{x\} = {}_{n}C_{x} p^{x} q^{n-x} $$

$$ x = 0, 1, 2, 3, 4, 5 $$ $n = 5$ $p = \frac{1}{6}$ $q = \frac{5}{6}$

$$ P\{0\} = {}_{5}C_{0} \left(\frac{1}{6}\right)^{0} \left(\frac{5}{6}\right)^{5} $$ $$ = 1(1) \left(\frac{5}{6}\right)^{5} $$ $$ = \frac{3125}{7776} $$

$$ P\{1\} = {}_{5}C_{1} \left(\frac{1}{6}\right)^{1} \left(\frac{5}{6}\right)^{4} $$ $$ = 5 \left(\frac{1}{6}\right) \left(\frac{625}{1296}\right) $$ $$ = \frac{3125}{7776} $$

$$ P{2} = {}_{5}C_{2} \left(\frac{1}{6}\right)^{2} \left(\frac{5}{6}\right)^{3} $$ $$ = 10 \left(\frac{1}{36}\right) \left(\frac{125}{216}\right) $$ $$ = \frac{1250}{7776} $$

$$ P{3} = {}_{5}C_{3} \left(\frac{1}{6}\right)^{3} \left(\frac{5}{6}\right)^{2} $$ $$ = 10 \left(\frac{1}{216}\right) \left(\frac{25}{36}\right) $$ $$ = \frac{250}{7776} $$

$$ \mathbf{P}\left\{4\right\} = {}_{5}\mathbf{C}_{4} \left(\frac{1}{6}\right)^{4} \left(\frac{5}{6}\right)^{1} $$ $$ = 5 \left(\frac{1}{1296}\right) \left(\frac{5}{6}\right) $$ $$ = \frac{25}{7776} $$

$$ P{5} = {}_{5}C_{5} \left(\frac{1}{6}\right)^{5} \left(\frac{5}{6}\right)^{0} $$ $$ = 1 \left(\frac{1}{7776}\right) (1) $$ $$ = \frac{1}{7776} $$

EXAMPLE: Find, in the preceding problem, the probability of at least four threes showing, that is

$$ \mathbf{P}\{\mathbf{x} \geq \mathbf{4}\} $$

SOLUTION: We desire the probability of both $P\{4\}$ and $P\{5\}$ . These are mutually exclusive, therefore we use the addition rule and write

$$ P\{x \ge 4\} = P\{4\} + P\{5\} $$ $$ = \frac{25}{7776} + \frac{1}{7776} $$ $$ = \frac{26}{7776} $$

Notice that if we add all the probabilities together, we find the probability that any of the events will happen, which is,

$$ P{0} + P{1} + P{2} + P{3} + P{4} + P{5} $$ $$ = \frac{3125}{7776} + \frac{3125}{7776} + \frac{1250}{7776} + \frac{250}{7776} + \frac{25}{7776} + \frac{1}{7776} $$ $$ = \frac{7776}{7776} = 1 $$

This corresponds with our previous assumption that the sum of successful and failing events equals 1.

EXAMPLE: If a die is tossed eight times, what is the probability that a four will show exactly twice?

$$ P\{x\} = {}_{n}C_{x} {}_{n}x {}_{n}n - x $$

$$ n = 8 $$ $$ x = 2 $$ $$ p = \frac{1}{6} $$ $$ q = \frac{5}{6} $$

$$ P{2} = {}_{8}C_{2} \left(\frac{1}{6}\right)^{2} \left(\frac{5}{6}\right)^{6} $$ $$ = 28 \left(\frac{1}{6}\right)^{2} \left(\frac{5}{6}\right)^{6} $$

EXAMPLE: If a die is tossed four times, what is the probability that a three will show at "most" two times?

SOLUTION: We must find the sum of $P\{0\}$ , $P\{1\}$ , and $P\{2\}$ therefore we write

$$ P\{x\} = {}_{n}C_{x} {}_{p}x {}_{q}n - x $$

n = 4  
x = 0, 1, 2  
$$ p = \frac{1}{6} $$ $$ q = \frac{5}{6} $$

$$ P\{0\} = {}_{4}C_{0} \left(\frac{1}{6}\right)^{0} \left(\frac{5}{6}\right)^{4} $$ $$ = 1 (1) \left(\frac{625}{1296}\right) $$ $$ = \frac{625}{1296} $$ $$ P\{1\} = C_{0} \left(\frac{1}{2}\right)^{1} \left(\frac{5}{2}\right)^{3} $$

$$ P\{1\} = {}_{4}C_{1} \left(\frac{1}{6}\right)^{1} \left(\frac{5}{6}\right)^{3} $$ $$ = 4 \left(\frac{1}{6}\right) \left(\frac{125}{216}\right) $$ $$ = \frac{500}{1296} $$

$$ P{2} = {}_{4}C_{2} \left(\frac{1}{6}\right)^{2} \left(\frac{5}{6}\right)^{2} $$ $$ = 6 \left(\frac{1}{36}\right) \left(\frac{25}{36}\right) $$ $$ = \frac{150}{1296} $$

$$ P\{x \le 2\} = P\{0\} + P\{1\} + P\{2\} $$ $$ = \frac{625}{1296} + \frac{500}{1296} + \frac{150}{1296} $$ $$ = \frac{1275}{1296} $$

In problems of a binomial nature, four properties are required. They are as follows:

- 1\. The number of trials must be fixed.
- 2\. Each trial must result in either a success or a failure.
- 3\. The probability of successes must be identified.
  - 4\. All of the trials must be independent.

[Figure, page 67]

Figure 4-1.—Graph of coefficients of $(x + y)^n$ , n = 6

In the previous problems we have made use of the formula

$$ P\{x\} = {}_{n}C_{x} {}_{p}x {}_{q}n - x $$

When we plot the coefficient of p and q, that is,

we find that the curve will resemble that shown in figure 4-1, depending on the value set for n.

### NORMAL

When information from a large population is examined it will be found that there will be many deviations from the mean. Both positive and negative deviations will occur with nearly the same frequency. Also small deviations will occur more frequently than large deviations.

Many years ago an equation was determined by De Moivre and later it was applied more broadly to areas of measurement by Laplace and Gauss. This equation which exhibits the previous mentioned characteristics of a population, is

$$ y = ke^{-h^2x^2} $$

We will treat h and k as constants of one. The equation then becomes

$$ y = e^{-x^2} $$

where e is the base of the system of natural logarithms and equals approximately $\frac{11}{4}$ . The equation, then, may be written as

$$ y = \left(\frac{4}{11}\right)^{x^2} $$

When we assign values to x and derive the values for y a curve is developed as shown in figure 4-2.

It has been found, when the entire area under the curve equals one, that

[Figure, page 67]

Figure 4-2.—Graph of $y = e^{-x^2}$

$$ \mu \pm 1\sigma = 68 $$ percent of the area

$\mu \pm 2\sigma = 95$ percent of the area

$\mu \pm 3\sigma = 99.7$ percent of the area (These areas are shown in figure 4-2.)

These areas also represent probabilities that a single variable will fall within these intervals. To use the table of areas under the normal curve the transformation formula

$$ z = \frac{x - \mu}{\sigma} $$

must be applied.

We call the value z the standard normal deviate. This indicates the number of standard deviations the variable x is above or below the mean.

EXAMPLE: Find the area under the normal curve from z equal zero to z equal 1.5.

(This area is shown in figure 4-3.)

SOLUTION: In table 4-1 read down the first column to 1.5 then across to 0.00 and find 0.4332.

EXAMPLE: Find the area under the normal curve from z equal -0.4 to z equal 0.5.

(This area is shown in figure 4-4.)

SOLUTION: The table gives only areas from z equal zero to some positive value, therefore we rely on symmetry to find the area from z equal zero to z equal -0.4. Find the area from

$$ z = 0 $$

to z = 0.4 as

Then, the area from

$$ z = 0 $$

to

$$ z = 0.5 $$

as

We now add the area

0.3469 total area desired

EXAMPLE: If we are given the distribution as shown in figure 4-5, what is the area between x equal 110 and x equal 125, if the mean is 120 and the deviation is 5? (We assume normal distribution.)

SOLUTION: We use

$$ z = \frac{x - \mu}{\sigma} $$

to find the values of z which correspond to

$$ x = 110 $$

$$ x = 125 $$

[Figure, page 68]

Figure 4-3.—Normal curve (z = 1.5).

# Chapter 4-STATISTICAL INFERENCE

Table 4-1.--Areas under the normal curve.

|  |  |  |  |  |  |  |  |  |  |  |
|----|----|----|----|----|----|----|----|----|----|----|
| Z | .00 | .01 | .02 | .03 | .04 | .05 | .06 | .07 | .08 | .09 |
| 0.0 | .0000 | .0040 | .0080 | .0120 | .0160 | .0199 | .0239 | .0279 | .0319 | .0359 |
| 0.1 | .0398 | .0438 | .0478 | .0517 | .0557 | .0596 | .0636 | .0675 | .0714 | 0753 |
| 0.2 | .0793 | .0832 | .0871 | .0910 | .0948 | .0987 | .1026 | .1064 | .1103 | .1141 |
| 0.3 | .1179 | .1217 | .1255 | .1293 | .1331 | .1368 | .1406 | .1443 | .1480 | .1517 |
| 0.4 | .1554 | .1591 | .1628 | .1664 | .1700 | .1736 | .1772 | .1808 | .1844 | .1879 |
| 0.4 | .1334 | .1331 | .1020 | .1004 | .1700 | .1730 | .12 | .1000 | .1014 | . 10,0 |
| 0.5 | .1915 | .1950 | .1985 | .2019 | .2054 | .2088 | .2123 | .2157 | .2190 | .2224 |
| 0.6 | .2257 | .2291 | .2324 | .2357 | 2389 | .2422 | .2454 | 2486 | .2517 | .2549 |
| 0.7 | .2580 | .2611 | .2642 | .2673 | .2704 | .2734 | .2764 | .2794 | .2823 | 2852 |
| 0.8 | .2881 | ,2910 | .2939 | .2967 | .2995 | .3023 | .3051 | .3078 | .3106 | .3133 |
| 0.9 | .3159 | .3186 | .3212 | .3238 | .3264 | .3289 | .3315 | .3340 | .3365 | .3389 |
| 0.5 | .3139 | .3130 | .3212 | .3236 | .3204 | .3209 | .5515 | .5540 | .3303 | .3363 |
| 1.0 | .3413 | .3438 | .3461 | .3485 | .3508 | .3531 | .3554 | .3577 | .3599 | .3621 |
| 1.1 | .3643 | .3665 | .3686 | .3708 | .3729 | .3749 | .3770 | .3790 | .3810 | .3830 |
| 1.2 | .3849 | .3869 | .3888 | .3907 | .3925 | .3944 | 3962 | .3980 | 3997 | .4015 |
|  | .4032 | .4049 | .3006 | .3907 | .4099 | .3344 | .3302 | .4147 | .4162 | .4177 |
| 1.3 |  |  |  |  |  | .4265 | .4279 | .4292 | .4306 | .4319 |
| 1.4 | .4192 | .4207 | .4222 | .4236 | .4251 | .4203 | .4219 | .4252 | .4300 | .4319 |
| 1 5 | 4220 | .4345 | .4357 | ,4370 | .4382 | .4394 | .4406 | .4418 | .4429 | .4441 |
| 1.5 | .4332 | .4343 | .4337 | .4370 | .4495 | .4505 | .4515 | .4525 | .4535 | .4545 |
| 1.6 | .4452 |  | \- | 1 - | \- |  |  |  |  | .4633 |
| 1.7 | .4554 | .4564 | .4573 | .4582 | .4591 | .4599 | .4608 | .4616 | .4625 | I - |
| 1.8 | .4641 | .4649 | .4656 | .4664 | .4671 | .4678 | .4686 | .4693 | .4699 | .4706 |
| 1.9 | .4713 | .4719 | .4726 | .4732 | .4738 | .4744 | .4750 | .4756 | .4761 | .4767 |
| 2.0 | .4772 | .4778 | .4783 | .4788 | .4793 | .4798 | .4803 | .4808 | .4812 | .4817 |
| 2.1 | 4821 | .4826 | .4830 | 4834 | .4838 | .4842 | .4846 | .4850 | .4854 | .4857 |
| 2.2 | .4861 | .4864 | 4868 | .4871 | .4875 | 4878 | 4881 | .4884 | .4887 | .4890 |
| 2.3 | .4893 | .4896 | 4898 | 4901 | .4904 | .4906 | 4909 | .4911 | 4913 | 4916 |
| 2.4 | .4918 | .4920 | 4922 | .4925 | .4927 | 4929 | .4931 | 4932 | .4934 | .4936 |
| 2.4 | .4316 | .4520 | .4322 | .4323 | .4327 | .4323 | .4331 | 1.4002 | .4004 | .4330 |
| 2.5 | .4938 | .4940 | .4941 | .4943 | .4945 | .4946 | .4948 | .4949 | .4951 | .4952 |
| 2.6 | .4953 | .4955 | .4956 | .4957 | .4959 | 4960 | .4961 | .4962 | .4963 | .4964 |
| 2.7 | 4965 | .4966 | .4967 | 4968 | .4969 | 4970 | 4971 | .4972 | .4973 | .4974 |
| 2.8 | 4974 | .4975 | .4976 | .4977 | .4977 | .4978 | .4979 | .4979 | .4980 | .4981 |
| 2.9 | 4981 | .4982 | .4982 | 4983 | .4984 | 4984 | 4985 | 4985 | .4986 | .4986 |
| 2,5 | .4361 | .4302 | .4302 | .4303 | .4504 |  | .1300 | 1.1000 | • 1000 | • 1000 |
| 3.0 | .4987 | .4987 | .4987 | .4988 | .4988 | .4989 | .4989 | .4989 | .4990 | .4990 |
| 3.1 | 4990 | 4991 | .4991 | .4991 | 4992 | 4992 | .4992 | .4992 | .4993 | .4993 |
| 3.2 | 4993 | .4993 | .4994 | .4994 | 4994 | 4994 | .4994 | .4995 | .4995 | .4995 |
| 3.3 | 4995 | 4995 | .4995 | .4996 | 4996 | 4996 | 4996 | 4996 | .4996 | .4997 |
| 3.4 | .4997 | .4997 | .4997 | .4997 | .4997 | 4997 | .4997 | 4997 | .4997 | 4998 |
| J . T | \| .4551 | 1 . 4337 | \| • • • • • • • • • • • • • • • • • • • | 1331 | \| •==== | \| •=== | , 355, | \| • • • • • • • • • • • • • • • • • • • | . 1007 | \| • • • • • • • • • • • • • • • • • • • |
| 3.5 | .4998 | .4998 | .4998 | .4998 | .4998 | .4998 | .4998 | .4998 | .4998 | .4998 |
| 3.6 | .4998 | 4998 | 4999 | .4999 | .4999 | 4999 | .4999 | .4999 | .4999 | 4999 |
| 3.7 | .4999 | 4999 | 4999 | .4999 | .4999 | 4999 | .4999 | .4999 | .4999 | .4999 |
| 3.8 | .4999 | .4999 | 4999 | 4999 | .4999 | 4999 | .4999 | 4999 | .4999 | .5000 |
| 3.9 | .5000 | .5000 | .5000 | .5000 | 5000 | .5000 | .5000 | 5000 | 5000 | 5000 |
| J.9 | 1 .3000 | 1 .5000 | 1 .3000 | 1 .5000 | .3000 | 1 .3000 |  | , .5000 | 1.0000 |  |

[Figure, page 70]

Figure 4-4.—Normal curve (z = 0.5).

[Figure, page 70]

Figure 4-5.—Normal curve (x = 110 to 125).

$$ z = \frac{110 - 120}{5} $$ $$ = -\frac{10}{5} $$ $$ = -2 $$

which corresponds to x equal 110. Then,

$$ z = \frac{125 - 120}{5} $$ $$ = \frac{5}{5} $$ $$ = 1 $$

which corresponds to x equal 125. By use of table 4-1 find the area from z equal zero to -2 to be 0.4772 and the area from z equal zero to +1 to be 0.3413. We then add the areas and find

While we have discussed areas under the curve, these areas are also the probabilities of occurrence; that is, in the preceding example, the probability that a single selected value will fall between 110 and 125 is 0.8185. These probabilities hold regardless of the value of the mean or standard deviation as long as the values form a normal distribution.

In problems of the previous type, it is advisable to draw a rough sketch of the curve to picture the areas or probabilities desired.

EXAMPLE: With a set of grades which form a normal distribution and have a mean of 70 and a standard deviation of 6, what is the probability that a grade selected at random will be higher than 78?

SOLUTION: Sketch the curve as shown in figure 4-6. The area or probability we desire is shaded. We find this probability by finding the probability of the grades above 70 then subtracting the probability of the grades from 70 to 78. We write

$$ z = \frac{78 - 70}{6} $$ $$ = \frac{8}{6} $$ $$ = 1.33 $$

In table 4-1

$$ z = 1.33 $$

is

and the probability of grades above 70 is

Therefore, the probability that the grades selected will be higher than 78 is 0.0918.

### POISSON

When we are faced with problems which have more outcomes than those of a binomial nature, that is 0 or 1, yes or no, or true or false, the Poisson distribution may be used. This distribution is defined with respect to a unit of measure where there may be several outcomes within the given unit of measure. It is used when the number of trials is extremely large and the probability of success in any trial is quite small.

The Poisson distribution is useful in quality control. An example may better explain this idea.

If we were to inspect boxes of resistors on a production line we might find 0, 1, 2, or more defective resistors per box. We could count the defective resistors but it would be impractical to count the number of good resistors. In this case we could use the Poisson distribution to find the probability of 0, 1, 2, or more defective resistors in a given box.

The formula for the Poisson probability is

$$ P\{x\} = \frac{e^{-m} m^x}{x!} $$ where x = 0, 1, 2, 3, ...

[Figure, page 71]

Figure 4-6.—Normal curve $(x \ge 78)$ .

x is the number of occurrences per unit, m is the average or mean of the occurrences per unit, and e is the base of the natural logarithms.

One requirement of the Poisson formula of probability is that the number of possible occurrences in any unit is large while the probability of a particular occurrence is small. A second requirement is that the particular occurrences in one unit do not influence the particular occurrences in another unit. Finally, the third requirement is that the average or mean must remain constant.

EXAMPLE: In our example problem suppose that on the average there were 2 defective resistors per box. What is the probability that there will be no defective resistors in a given box?

$$ \mathbf{P}\left\{\mathbf{x}\right\} = \frac{\mathbf{e}^{-\mathbf{m}} \mathbf{m}^{\mathbf{x}}}{\mathbf{x}!} $$

$$ x = 0 $$ $$ e = 2.7 $$ $$ m = 2 $$

$$ P\{0\} = \frac{2.7^{-2} \cdot 2^{0}}{0!} $$ $$ = \frac{2^{0}}{2.7^{2}} $$ $$ = \frac{1}{7.29} $$ $$ = 0.137 $$

Notice that only the average or mean is a parameter of the Poisson distribution.

To continue our problem further, the probability of a random selected box having 3 defective resistors is

$$ P{3} = \frac{e^{-2} 2^{3}}{3!} $$ $$ = \frac{2.7^{-2} 8}{6} $$

$$ = \frac{8}{7.29 (6)} $$ $$ = \frac{8}{43.74} $$ $$ = 0.18 $$

In the example given we have used the formula to determine the probabilities. Tables of the Poisson probabilities have been determined to alleviate this laborious process.

EXAMPLE: If on the average one person entered a store every 5 seconds and persons entered at random, what is the probability that in a selected 5-second period of time 3 people enter the store?

$$ P\{x\} = \frac{e^{-m} m^x}{x!} $$

$$ e = 2.7 $$ $x = 3$ $m = 1$

$$ P{3} = \frac{e^{-1} 1^{3}}{3!} $$ $$ = \frac{2.7^{-1} (1)}{6} $$ $$ = \frac{1}{2.7(6)} $$ $$ = 0.06 $$

Rather than solve this problem by use of the formula we could have used table 4-2. The table is formed with the value of x versus the value of m. In this problem we would have followed x equal 3 down until it fell in the row where m equals 1 which gives 0.061.

EXAMPLE: If aircraft arrive randomly at a field on the average of two every fifteen minutes, what is the probability that six aircraft will arrive in a given quarter-hour?

Table 4-2.--Poisson distribution (partial table).

|                                |
|--------------------------------|
| e <sup>-m</sup> m <sup>x</sup> |

<table style="width:99%;">
<colgroup>
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
</colgroup>
<tbody>
<tr>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
<th>X</th>
<th>·<br />
</th>
<th></th>
<th></th>
<th></th>
<th></th>
</tr>
<tr>
<th>×</th>
<th>0</th>
<th>1</th>
<th>2</th>
<th>3</th>
<th>4</th>
<th>5</th>
<th>6</th>
<th>7</th>
<th>8</th>
<th>9</th>
</tr>
<tr>
<th>0.10<br />
0.15<br />
0.20<br />
0.25<br />
0.30<br />
0.40<br />
0.50<br />
0.60<br />
0.70<br />
0.80<br />
0.90<br />
1.00<br />
1.10<br />
1.20<br />
1.30<br />
1.40<br />
1.50<br />
1.60<br />
1.70<br />
1.80<br />
1.90<br />
2.00<br />
2.10<br />
2.20<br />
2.30<br />
2.40<br />
2.50<br />
2.60</th>
<th>905<br />
861<br />
819<br />
779<br />
741<br />
670<br />
607<br />
549<br />
407<br />
368<br />
333<br />
301<br />
273<br />
247<br />
222<br />
183<br />
165<br />
150<br />
135<br />
122<br />
111<br />
100<br />
091<br />
092<br />
074</th>
<th>090<br />
129<br />
164<br />
195<br />
222<br />
268<br />
303<br />
329<br />
348<br />
359<br />
366<br />
361<br />
354<br />
345<br />
323<br />
311<br />
298<br />
284<br />
271<br />
257<br />
244<br />
231<br />
218<br />
205<br />
193</th>
<th>005<br />
010<br />
016<br />
024<br />
033<br />
054<br />
076<br />
099<br />
122<br />
144<br />
165<br />
184<br />
201<br />
217<br />
230<br />
242<br />
251<br />
258<br />
265<br />
268<br />
270<br />
271<br />
270<br />
268<br />
265<br />
261<br />
257<br />
251</th>
<th>001<br />
002<br />
003<br />
007<br />
013<br />
020<br />
028<br />
038<br />
049<br />
061<br />
074<br />
087<br />
100<br />
113<br />
126<br />
138<br />
150<br />
161<br />
171<br />
180<br />
189<br />
197<br />
203<br />
209<br />
214<br />
218</th>
<th>001<br />
002<br />
003<br />
005<br />
008<br />
011<br />
015<br />
020<br />
026<br />
032<br />
039<br />
047<br />
055<br />
063<br />
072<br />
081<br />
090<br />
099<br />
108<br />
117<br />
125<br />
134</th>
<th>001<br />
001<br />
002<br />
003<br />
004<br />
006<br />
008<br />
011<br />
014<br />
018<br />
022<br />
026<br />
031<br />
036<br />
042<br />
048<br />
054<br />
060<br />
067<br />
074</th>
<th>001<br />
001<br />
002<br />
003<br />
004<br />
005<br />
006<br />
008<br />
010<br />
012<br />
015<br />
017<br />
024<br />
028<br />
032</th>
<th>001<br />
001<br />
001<br />
002<br />
003<br />
004<br />
005<br />
007<br />
008<br />
010<br />
012</th>
<th>001<br />
001<br />
001<br />
002<br />
002<br />
002<br />
003<br />
004</th>
<th>001<br />
001<br />
001</th>
</tr>
&#10;</tbody>
</table>

$$ \mathbf{P}\{\mathbf{x}\} = \frac{\mathbf{e}^{-\mathbf{m}} \mathbf{m}^{\mathbf{x}}}{\mathbf{x}!} $$

$$ x = 6 $$

$$ m = 2 $$

then, by use of table 4-2 find that

$$ P\{6\} = 0.012 $$

EXAMPLE: A certain type aircraft averages 1.1 failures per squadron requiring ground maintenance for every 24 hour day. What is the probability of a squadron having 4 or more aircraft grounded for maintenance on a particular day?

SOLUTION: We must find the probabilities of x equal 4, 5, 6, $\dots$ By use of table 4-2 we find

$$ \mathbf{P}\left\{4\right\} = 0.020 $$

$$ P{5} = 0.004 $$

$$ P{6} = 0.001 $$

$$ P{7} = 0.000 $$

$$ P\{x \ge 4\} = 0.020 + 0.004 + 0.001 $$ $$ = 0.025 $$

### Poisson to Binomial Approximation

The Poisson approximation to the binomial holds if the value of n is large and the value of p is small. Generally, if the ratio of n to p is near 1000 we can use the Poisson to approximate the binomial; that is, if n is greater than 10 and p is less than 0.01 the ratio of n/p is 1000.

In order to approximate a binomial we set np equal to m and use the Poisson table. That is, if we are sampling 50 items which have a probability of defect of 0.05 on the average, we write

$$ n = 50 $$ $$ p = 0.05 $$

$$ np = m $$ $(50)(0.05) = 2.5$

then we may estimate the probability of a number of defects by using table 4-2. In this case

$$ P{0} = 0.082 $$  
$P{1} = 0.205$  
$P{2} = 0.257$

### Normal to Binomial Approximation

When n was large and p was small, the Poisson distribution could be used to approximate the binomial. When n is large and p is neither small nor large (not close to 1 or 0), we can use the normal to approximate the binomial. To use this approximation the product of np should be equal to or greater than 5; that is, if n were 20 then

$$ np \geq 5 $$ $$ 20 p \geq 5 $$ $$ p \geq \frac{5}{20} $$ $$ \geq \frac{1}{4} $$ $$ \geq 0.25 $$

With n equal to 20, p should be 0.25 or greater in order that the distribution be nearly normal. Steps in using the approximation are:

- 1\. Let np equal $\mu$ .
- 2\. Let $\sqrt{\text{npq}}$ equal $\sigma$ .
- 3\. If finding the probabilities of the same number or less successes add 0.5 to x and if finding more successes subtract 0.5 from x (this is due to the binomial being a discrete distribution).
  - 4\. Use the normal table.

EXAMPLE: If the probability of a defective item is 0.2 and we use a sample of 500 items from a large population, what is the probability of 120 or more defective items?

SOLUTION: Write  
$$ \mu = np $$  
= 500(0.2)  
= 100

$$ \sigma = \sqrt{\text{npq}} $$ $$ = \sqrt{500 \ (0.2) \ (0.8)} $$ $$ = \sqrt{80} $$ $$ = 8.9 $$

$$ z = \frac{x - \mu}{\sigma} $$ $$ = \frac{119.5 - 100}{8.9} $$ $$ = 2.19 $$

Using table 4-1 find that the probability

$$ P\{z > 2.19\} = 0.5000 - 0.4857 $$ $$ = 0.0143 $$

In this same example, what is the probability of exactly 120 defective items? Since the probability of more than 120 defective items in the binomial distribution is the same as 120.5 defective items in the normal distribution we use x equal 120.5. (Again, this is due to the binomial being a discrete distribution.) Then

$$ \mu = 100 $$ SOLUTION: Write $$ x = 120.5 $$ $$ \sigma = 8.9 $$ $$ p = \frac{1}{3} $$ and we write $$ q = \frac{2}{3} $$ $$ z = \frac{120.5 - 100}{8.9} $$ and $$ = \frac{20.5}{8.9} $$ $$ = 2.3 $$ $$ \mu = np $$ $$ = 15\left(\frac{1}{3}\right) $$ Using table 4-1 find that

$$ P{z > 2.3} = 0.5000 - 0.4893 $$ $$ = 0.0107 $$

The probability of exactly 120 defective items is

$$ P{2.19 < z < 2.3} = 0.0143 - 0.0107 $$  
= 0.0036

The preceding example is illustrated in figure

EXAMPLE: If the probability of success in a single try is $\frac{1}{3}$ , what is the probability of at least 6 successes in 15 tries?

$$ \sigma = \sqrt{\text{npq}} $$ $$ = \sqrt{15 \cdot \frac{1}{3} \cdot \frac{2}{3}} $$ $$ = \sqrt{\frac{30}{9}} $$ $$ = 1.825 $$

$$ z = \frac{x - \mu}{\sigma} $$

[Figure, page 75]

Figure 4-7.—Normal curve (x = 120.5).

(where 0.5 is subtracted from x)

$$ z = \frac{6 - 0.5 - 5}{1.825} $$ $$ = \frac{5.5 - 5}{1.825} $$ $$ = \frac{.5}{1.825} $$ $$ = 0.27 $$

and by use of table 4-1 find that

$$ P\{z > 0.27\} = 0.5000 - 0.1064 $$ $$ = 0.3936 $$

### INTERPRETATION OF STANDARD DEVIATION

We have discussed distribution and how special cases may approximate the normal distribution. When a normal distribution is determined the standard deviation ( $\sigma$ ) enables us to determine characteristics of the distribution. It has been found that 99.7 percent of all items of a normal distribution fall within three standard deviations of the mean.

In table 4-3 the f column is the fractional part of the standard deviation and the A column is the area under the normal curve for $\pm$ the fractional part indicated. That is, the area under the normal curve which falls within $\pm 1.3~\sigma$ is 0.807 or 80.7 percent.

Table 4-3.—Values for $\pm$ standard deviations.

|     |       |     |       |
|-----|-------|-----|-------|
| f   | A     | f   | A     |
| 0.1 | 0.080 | 1.6 | 0.891 |
| 0.2 | 0.159 | 1.7 | 0.911 |
| 0.3 | 0.236 | 1.8 | 0.928 |
| 0.4 | 0.311 | 1.9 | 0.943 |
| 0.5 | 0.383 | 2.0 | 0.955 |
| 0.6 | 0.451 | 2.1 | 0.964 |
| 0.7 | 0.516 | 2.2 | 0.972 |
| 0.8 | 0.576 | 2.3 | 0.979 |
| 0.9 | 0.632 | 2.4 | 0.984 |
| 1.0 | 0.683 | 2.5 | 0.988 |
| 1.1 | 0.729 | 2.6 | 0.991 |
| 1.2 | 0.770 | 2.7 | 0.993 |
| 1.3 | 0.807 | 2.8 | 0.995 |
| 1.4 | 0.838 | 2.9 | 0.996 |
| 1.5 | 0.866 | 3.0 | 0.997 |

In a set of data which is normally distributed and has a mean of 78 and a standard deviation of 6; that is,

$$ \bar{\mathbf{x}} = 78 $$

$$ \sigma = 6 $$

the area under the curve between +0.5 $\sigma$ and -0.5 $\sigma$ is 0.383. This means that 38.3 percent of the data will fall within the range of

$$ \overline{x} + 0.5 \sigma $$ and $\overline{x} - 0.5 \sigma$

or within

$$ 78 + 0.5(6) $$ and $78 - 0.5(6)$

which is

81 and 75

### STANDARD SCORES

In many cases it is necessary to combine scores or achievement ratings from different tests into a single grade or rating. To combine raw scores from different tests is not statistically sound unless the means and standard deviations of the different tests are the same. The probability of this occurring is quite small; therefore, we resort to the standard score.

When we change raw scores into standard scores, we assume the raw scores form a normal distribution. The standard scores are expressed in standard deviations with a mean of zero and a standard deviation of one.

Standard scores may be added and averaged with equal weight given to each different score. As an example, we may desire an overall merit rating of persons who were given several tests. While some would score high in a particular field they may score low in others and furthermore, the difficulty of one test may vary from the difficulty of another. What we desire is a rating for each area tested in a form that can be compared with ratings of other areas tested. For this we use the standard score.

The standard score, for a particular test, is determined by the formula

Standard Score = $$ \frac{\text{Raw Score - Mean}}{\text{Standard Deviation}} $$  
= $\frac{x - \overline{x}}{s}$

**EXAMPLE:** If the raw scores on an examination were 68, 70, 73, 76, 81, 90, and 95, convert these to standard scores.

SOLUTION: We must find $\bar{x}$ and s. Write

$$ \overline{x} = \sum_{i=1}^{n} \frac{x_i}{n} $$ $$ = \frac{553}{7} $$ $$ = 79 $$

$$ s = \sqrt{\frac{1}{n-1} \sum_{i=1}^{n} (x_i - \bar{x})^2} $$ $$ = \sqrt{\frac{1}{6} (628)} $$ $$ = \sqrt{104.66} $$ $$ \approx 10.23 $$

### Then write

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<tbody>
<tr>
<th>¥</th>
<th>x - x</th>
<th>$\frac{x-\overline{x}}{s}$</th>
<th>Standard<br />
Score</th>
</tr>
&#10;<tr>
<td>95</td>
<td>16</td>
<td>16 ÷ 10.23</td>
<td>1.56</td>
</tr>
<tr>
<td>90</td>
<td>11</td>
<td>11 ÷ 10.23</td>
<td>1.07</td>
</tr>
<tr>
<td>81</td>
<td>2</td>
<td>2 ÷ 10.23</td>
<td>0.19</td>
</tr>
<tr>
<td>76</td>
<td>-3</td>
<td>-3 ÷ 10.23</td>
<td>-0.29</td>
</tr>
<tr>
<td>73</td>
<td>-6</td>
<td>−6 ÷ 10.23</td>
<td>-0.58</td>
</tr>
<tr>
<td>70</td>
<td>-9</td>
<td>−9 ÷ 10.23</td>
<td>-0.87</td>
</tr>
<tr>
<td>68</td>
<td>-11</td>
<td>−11 ÷ 10.23</td>
<td>-1.07</td>
</tr>
</tbody>
</table>

The positive standard scores indicate that factor of standard deviations above the mean of the raw scores and negative scores indicate that factor of standard deviations below the mean of the raw scores.

If a person, on five different tests, had standard scores of +1.32, -0.93, +2.03, +0.20, and -1.20, his average standard score would be

or

$$ \frac{+1.43}{5} = +0.28 $$

which indicates an achievement of 0.28 standard deviations above the mean.

When standard scores with a standard deviation of one and a mean of zero are determined they involve the use of positive and negative decimals. To eliminate the use of negative scores and decimals a linear transformation may be made by the use of a greater mean and a greater standard deviation.

An example of this type transformation is made on the Graduate Record Examination. The scores on the G.R.E. are expressed using a standard deviation of 100 and a mean of 500.

To change a standard score to a corrected standard score with a mean of 500 and a standard deviation of 100 write

Standard Score = $$ \frac{x - \overline{x}}{s} (s_c) + \overline{x}_c $$

s\<sub\>c\</sub\> = new standard deviation (100 in our case)

$$ \bar{\mathbf{x}}_{c} $$ = new mean (500 in our case)

Therefore, if the standard score is 0.6 then the corrected standard score is

$$ 0.6 (\sigma_c) + \overline{x}_c $$

= 0.6 (100) + 500

= 60 + 500

= 560

**EXAMPLE:** Change the standard score of -1.3 to a distribution with a mean of 500 and a standard deviation of 100.

Standard Score (5.S.) = -1.3

$\sigma_{c} = 100$

$\overline{\mathbf{x}}_{c} = 500$

then the corrected standard score is

$$ -1.3(100) + 500 $$

= -130 + 500

= 370

PROBLEMS: Find the corrected standard score in the distribution indicated of the given standard scores.

- 1\. 1.3 in distribution with $\bar{x}_c = 50$ and $\sigma_c = 10$ .
- 2\. -2.4 in distribution with $\overline{\mathbf{x}}_{\mathrm{c}}$ = 50 and $\sigma_{\mathrm{c}}$ = 10.
- 3\. -0.3 in distribution with $\overline{x}_c$ = 100 and $\sigma_c$ = 20.

<!-- -->

- 1\. 63
- 2\. 26
- 3, 94

### SAMPLING

When sampling a population one should be careful not to allow any preventable bias from becoming part of the sample data.

If a sample of the population were being taken to determine the average height of 16-year-old boys a bias would be introduced if the sample came from basketball players because they would probably be the tallest boys in the population. Bias in a sample will cause the predicted results to be in error.

A classic example of bias in a sample was encountered in the Literary Digest poll conducted in 1936 which resulted in the prediction that Landon would be elected President. Roosevelt was elected and upon investigation of the methods of sampling it was found that the sample was taken from persons who had a telephone and from those who had an automobile. This resulted in only a certain income group being polled which introduced a bias.

In order to select a random sample which will have little bias, the conscious selection of sample must not enter into the selection process. The use of a table of random numbers will aid in the removal of bias from the sample.

One use of a sample is to make a prediction about the population. It is known that the means of samples follow the normal distribution even though the population may vary somewhat from a normal distribution. Our predictions, from a sample, about the population are made with a certain level of confidence. The standard error of the mean allows us to give a level of confidence concerning the sample mean.

The standard error of the mean is

$$ \sigma_{\overline{X}} = \frac{\sigma}{\sqrt{N}} $$

where N is the number in the sample and $\sigma$ is the standard deviation. Since the sample means follow the normal distribution curve we may use table 4-1. Note that N should be greater than 25

We have previously determined that $\bar{x} \pm 1\sigma$ contains about 68 percent of the items. We determine this from table 4-1 by finding 1.0 and reading .3413. Our table gives only the positive values above the mean; therefore, we double this figure (because of symmetry) and find

.3413

.3413

.6826 or 68 percent

When we speak of some level of confidence, such as 5 percent, we mean there is less than a 5 percent chance that the sample mean will differ from the population mean by some given amount.

We will use an example to illustrate the preceding statements. If we desired to find the average height of 16-year-old boys in a certain city we could select at random 36 boys and measure their heights. From the data collected suppose we find that $\overline{\mathbf{x}}=66$ inches and $\sigma=2$ inches. Our problem now is to estimate the mean and standard deviation of the population. The standard error of the mean is

$$ \sigma_{\mathbf{X}} = \frac{\sigma}{\sqrt{N}} $$ $$ = \frac{2}{\sqrt{36}} $$ $$ = \pm \frac{2}{6} $$ $$ = \pm 0.3 $$

We may now state that there is a .68 probability that the population mean is within the range of

$$ \overline{x} \pm 1\sigma_{\overline{x}} $$

or

$$ 66 \pm (1)(.3) $$

or

Our level of confidence is 32 percent which means that there is less than 32 percent chance that the sample mean differs from the true mean by $\overline{x} \pm 1\sigma_x$ .

If we increase the size of the sample we will obtain a smaller range for our confidence level of 32 percent. Suppose we increase our sample from 36 to 100. Then

$$ \overline{\mathbf{x}} = 66 $$

$$ \sigma = 2 $$

$$ \sigma_{\overline{x}} = \frac{2}{\sqrt{100}} $$ $$ = \pm \frac{2}{10} $$

$$ = 0.2 $$

and we now have a .68 probability that the population mean is within the range of

$$ \bar{\mathbf{x}} \pm \mathbf{1}\sigma_{\bar{\mathbf{x}}} $$

or

or

as compared to

when our sample number was 36.

In the preceding discussion it must be understood that the population should be large compared to the sample size.

**EXAMPLE:** Given a sample where $\bar{x} = 70$ and $\sigma = 4$ and N = 100 find the range about the mean which gives a 5 percent confidence level.

SOLUTION: We want a .95 probability that the true mean will be within a range to be determined.

Write

$$ \overline{x} = 70 $$

$$ \sigma = 4 $$

$$ N = 100 $$

$$ \sigma_{\overline{X}} = \frac{\sigma}{\sqrt{N}} $$

$$ =\frac{4}{\sqrt{100}} $$

$$ = \pm \frac{4}{10} $$

$$ = \pm .4 $$

We desire .95 probability; therefore, we divide by 2 because our table values are for one-half the total area.

$$ \frac{.95}{2} = .475 $$

and find in table 4-1 that .475 is given for a factor of $\sigma_{\overline{X}}$ of 1.96. Then, the range we desire is

$$ \overline{x} \pm 1.96 \sigma_{\overline{x}} $$

or

$$ 70 \pm 1.96 (.4) $$

which is

$$ 70 \pm .784 $$

or

70.784 and 69.216

Thus, the probability is .95 that the true mean lies in the range

### 70.784 and 69.216

PROBLEM: A random sample of forty resistors from an extremely large supply reveals a mean resistance of 1000 ohms and a standard deviation of 5 ohms. Find the standard error of the mean. What is the range about the mean of the sample which will give a .90 probability that the true resistance value of all the resistors will fall within it?

### ANSWER:

- \(a\) $\sigma_{\overline{x}} = .8$
- \(b\) $1000 \pm 1.32$ or 1001.32 and 998.68

# CHAPTER 5 NUMBER SYSTEMS

A number system is a set of symbols or characters which stand for numbers and are used for counting, adding, subtracting, etc. All number systems are related to each other by means of symbols, referred to as digits, although some number systems do not contain all of the same digits of another system. The decimal system will be used as a basis for our discussion of the other number systems.

Two important discoveries have been made since ancient times which greatly simplify the operations of numbers. These are the numeral zero and the principle of place value. The principle of place value consists of giving a numeral a value that depends on its position in the entire number. For example, in the numbers 463, 643, and 364, the 4 has a different value in each by virtue of its position or place value. In the first number it means 4 hundreds, in the second number it means 4 tens, and in the last number it means 4 ones. The zero is used in cases where a number does not have a value for a particular place value; that is, in the number 306 there is no value for tens and the 0 indicates this. We say it is used as a place holder. It would be difficult to express the number three hundred six without using the zero.

We will discuss systems of numbers, basic operations in these systems, and the processes used to convert from one system to another system.

### SYSTEMS

Systems of numbers are identified by their radix or base. The base of a number system is a number indicating how many characters or symbols it possesses, including zero. In the Hindu-Arabic system, the system we use and call the decimal system, there are ten symbols or digits. These are 0, 1, 2, 3, 4, 5, 6, 7, 8, and 9. The proper names along with their corresponding bases for several of the different systems are listed as follows:

|      |                           |     |     |     |
|------|---------------------------|-----|-----|-----|
| Base | <u>Name</u>               |     |     |     |
| 2    | Binary                    |     |     |     |
| 3    | Ternary                   |     |     |     |
| 4    | Quaternary                |     |     |     |
| 5    | Quinary                   |     |     |     |
| 6    | Senary                    |     |     |     |
| 7    | Septenary                 |     |     |     |
| 8    | Octanary (Octal)          |     |     |     |
| 9    | Novenary                  |     |     |     |
| 10   | Decimal                   |     |     |     |
| 12   | Duodecimal                |     |     |     |
| 16   | Sexadecimal (Hexadecimal) |     |     |     |
| 20   | Vicenary (Vigesimal)      |     |     |     |
| 60   | Sexagesimal               |     |     |     |

### DECIMAL SYSTEM

When we count in base ten, or in the decimal system, we begin with 0 and count through 9. When we reach 9 and attempt to count one more unit, we rely on place value; that is, we say 9 and one more is ten. We show this by writing which in place value notation means one group of ten and no groups of one. While we have a proper name for 10, we could call this "onezero" in base ten.

The place value chart for base ten is formed by writing the base in columns and then assigning exponents to the base of each column in ascending order from the right to the left starting with zero; that is,

$$ \cdots $$ (10) <sup>4</sup> (10) <sup>3</sup> (10) <sup>2</sup> (10) <sup>1</sup> (10) <sup>0</sup>

The column with value $(10)^0$ is the column to the left of the decimal point. When we write a number in base ten, we do not use a subscript, whereas in other bases we do make the identification of the base by the subscript. In the number 3762, in the place value columns we have

|                     |                     |       |          |
|---------------------|---------------------|-------|----------|
| \(10\) <sup>3</sup> | \(10\) <sup>2</sup> | (10)1 | \(10\) 3 |
| 3                   | 7                   | 6     | 2        |

which means 3 groups of $(10)^3$ or 3000, 7 groups of $(10)^2$ or 700, 6 groups of $(10)^1$ or 60, and 2 groups of $(10)^0$ or 2. Recall that any number raised to the zero power is equal to one. The previous number may be written in polynomial form as

$$ 3(10)^3 + 7(10)^2 + 6(10)^1 + 2(10)^0 $$

In general, then, if B is the base of a system the place value columns are as follows:

$$ \cdots B^5 B^4 B^3 B^2 B^1 B^0 \cdot B^{-1} B^{-2} \cdots $$

although we will discuss only the values of a base for $\mathbf{B}^0$ and larger; that is, the whole numbers and not fractions.

### QUINARY SYSTEM

When counting in the base five (Quinary) system, we must limit ourselves to the use of only the digits in the system. These digits are 0, 1, 2, 3, and 4. If we start counting with zero, we have

$$ 0_5 $$ , $1_5$ , $2_5$ , $3_5$ , $4_5$ , $10_5$ , $11_5$ , $12_5$ , $13_5$ , $14_5$ , $20_5$ , ...

We identify our system by the subscript of 5. Therefore,

is really, in place value columns,

|     |     |     |                |
|-----|-----|-----|----------------|
| ••• | 52  | 51  | 5 <sup>0</sup> |
|     |     | 1   | 0              |

which means one group of 5 and no groups of 1. Counting is shown as

|     |                |     |       |
|-----|----------------|-----|-------|
| ••• | 5 <sup>2</sup> | 51  | 50    |
|     |                |     | 0     |
|     |                |     | 1     |
|     |                |     | 2     |
|     |                |     | 3     |
|     |                |     | 4     |
|     |                | 1   | 0     |
|     |                | 1   | 1     |
|     |                | 1   | 2     |
|     |                | 1   | 3     |
|     |                | 1   | 4     |
|     |                | 2   | 0     |
|     |                | 2   | 1     |
|     |                | 2   | 2     |
|     |                | 2   | 3     |
|     |                | 2   | 4     |
|     | \~~            | 3   | لمثما |

The number $342_5$ means 3 groups of $5^2$ plus 4 groups of $5^1$ plus 2 groups of $5^0$ . In place value notation it is

|                |     |                |
|----------------|-----|----------------|
| 5 <sup>2</sup> | 51  | 5 <sup>0</sup> |
| 3              | 4   | 2              |

### BINARY SYSTEM

The only digits in the binary system are 0 and 1. We form the place value columns by starting at the radix, or binary, point (analogous to "decimal point") and assign the base (2) the exponent of 0. Then, moving to the left, we increase the exponent by one for each place value column; that is, each column to the left is a multiple of the one on the right. We write

$$ \cdots 2^7 \ 2^6 \ 2^5 \ 2^4 \ 2^3 \ 2^2 \ 2^1 \ 2^0 $$

When we count in base 2, we start with zero and proceed as follows:

|     |                    |     |                    |
|-----|--------------------|-----|--------------------|
| ••• | **2** <sup>2</sup> | 21  | **2** <sup>0</sup> |
|     |                    |     | 0                  |
|     |                    |     | 1                  |
|     |                    | 1   | 0                  |
|     |                    | 1   | 1                  |
|     | 1                  | 0   | 0                  |
|     | 1                  | 0   | 1                  |
| ~   | 1                  | 1   | 0                  |

Notice that the last number counted, that is, $110_2$ , is one group of $2^2$ , one group of $2^1$ , and no groups of one. Written in polynomial form it is

$$ 1(2)^2 + 1(2)^1 + 0(2)^0 $$

In a binary number, each digit has a particular power of the base associated with it. This power of the base is called the positional notation. This is sometimes called the weighting value and depends upon the position of its digit. In the number $101_2$ the weighting value of the leftmost digit is $(2)^2$ . Notice that the weighting value of any digit is the base raised to a power which is equal to the number of digits to the right of the digit being discussed. That is, in the number $101101_2$ , the leftmost digit has five digits to its right; therefore, the weighting value of the leftmost digit is $(2)^5$ . This weighting value is also called the position coefficient.

### OCTAL SYSTEM

In the octal system the digits are 0, 1, 2, 3, 4, 5, 6, and 7. The place value columns, indicated by the weighting values, are

$$ \cdots 8^5 8^4 8^3 8^2 8^1 8^0 $$

The number $2307_8$ means 2 groups of $8^3$ , 3 groups of $8^2$ , 0 groups of $8^1$ , and 7 groups of $8^0$ .

Counting in base eight is as follows:

Notice that after $7_8$ we write $10_8$ which is read ''one-zero'' and not ''ten.''

The number 23078 in polynomial form is

$$ 2(8)^3 + 3(8)^2 + 0(8)^1 + 7(8)^0 $$

In general we may express a number as

$$ a_1(r)^{n-1} + a_2(r)^{n-2} + \cdots + a_n(r)^{n-n} $$

where a is any digit in the number system, r is the radix or base, and n is the number of digits to the left of the radix or base point. (In the decimal system the radix point is the decimal point.) Again, the number 23078 is

$$ a_1(r)^{n-1} + a_2(r)^{n-2} + a_3(r)^{n-3} + a_4(r)^{n-4} $$

or

$$ 2(8)^3 + 3(8)^2 + 0(8)^1 + 7(8)^0 $$

$$ n = 4 $$ $r = 8$ $a_1 = 2$ $a_2 = 3$ $a_3 = 0$ $a_4 = 7$

### DUODECIMAL SYSTEM

In the duodecimal (base 12) system we must create two new symbols. These symbols are needed because as we count in base 12; that is, we find we cannot write the next number as 10 because this would indicate one group of twelve and no groups of one and we have not counted that high. We therefore write

: 7 8 9 t e where t indicates ten and e indicates eleven in the counting process familiar to us. To count further we write where 12 means one group of $(12)^1$ and two groups of $(12)^0$ . The number 1t means one group of $(12)^1$ and ten groups of $(12)^0$ . The place value columns for base twelve are:

$$ \cdots $$ (12) <sup>4</sup> (12) <sup>3</sup> (12) <sup>2</sup> (12) <sup>1</sup> (12) <sup>0</sup>

The number $2t9e6_{12}$ is

$$ 2(12)^4 + t(12)^3 + 9(12)^2 + e(12)^1 + 6(12)^0 $$

### HEXADECIMAL SYSTEM

This system has a base of sixteen; therefore, we need sixteen different symbols. The symbols we use are 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, A, B, C, D, E, and F.

The number 9A6F\<sub\>16\</sub\> means

$$ 9(16)^3 + A(16)^2 + 6(16)^1 + F(16)^0 $$

In this system A is our familiar ten and F is fifteen. Note that the symbol $10_{16}$ is not "ten" but instead means "sixteen." The number systems discussed to this point may be compared by use of figure 5-1. In this table assume you are counting objects in each of the systems. Notice that when our count reaches object number eleven in base ten, this object is identified by $1011_2$ , $21_5$ , $13_8$ , $e_{12}$ , and $B_{16}$ in the various bases.

The operations we will discuss, for various bases, will be the basic arithmetic operations of addition, subtraction, multiplication, and division. Ease in performing these operations will facilitate ease of understanding conversions from one base to another base which will be discussed later in this chapter.

### ADDITION

In general, the rules of arithmetic apply to any number system. Each system has a unique digit addition and digit multiplication table. These tables will be discussed with each system.

Addition facts in base ten are shown in figure 5-2. The sign of operation is given in the upper left corner. The addends are indicated by row A and column B. The sums are shown

|                 |     |       |     |     |     |     |     |
|-----------------|-----|-------|-----|-----|-----|-----|-----|
|                 |     |       | BAS | E   |     |     |     |
| ОВС             | 10  | 2     | 5   | 8   | 12  | 16  |     |
| ECTS            | 0   | 0     | 0   | 0   | 0   | 0   |     |
| COL             | 1   | ì     | 1   | 1   | 1   | 1   |     |
| OBJECTS COUNTED | 2   | 10    | 2   | 2   | 2   | 2   |     |
|                 | 3   | 11    | 3   | 3   | 3   | 3   |     |
|                 | 4   | 100   | 4   | 4   | 4   | 4   |     |
| 1               | 5   | 101   | 10  | 5   | 5   | 5   |     |
|                 | 6   | 110   | 11  | 6   | 6   | 6   |     |
|                 | 7   | 111   | 12  | 7   | 7   | 7   |     |
|                 | 8   | 1000  | 13  | 10  | 8   | 8   |     |
|                 | 9   | 1001  | 14  | 11  | 9   | 9   |     |
|                 | 10  | 1010  | 20  | 12  | t   | A   |     |
|                 | 11  | 1011  | 21  | 13  | e   | В   | )   |
|                 | 12  | 1100  | 22  | 14  | 10  | С   |     |
|                 | 13  | 1101  | 23  | 15  | 11  | D   |     |
|                 | 14  | 1110  | 24  | 16  | 12  | E   |     |
|                 | 15  | 1111  | 30  | 17  | 13  | F   |     |
|                 | 16  | 10000 | 31  | 20  | 14  | 10  |     |
|                 | 17  | 10001 | 32  | 21  | 15  | 11  |     |
|                 | 18  | 10010 | 33  | 22  | 16  | 12  |     |

Figure 5-1.-Number bases.

in the array C. To find the sum C of A + B locate the addends A and B. The sum C will be located where A and B intersect. The commutative principle causes the table to be symmetrical with respect to the diagonal with a negative slope. This is shown by the dotted line.

Quinary addition facts are shown in figure 5-3. The table is symmetrical as was the decimal table. In adding $\mathbf{3}_5$ and $\mathbf{4}_5$ one should mentally add these and find the sum of 7. There is no symbol of 7 in base five, but one group of five and two groups of one will indicate this sum. That is,

$$ + \frac{\mathbf{3}_{5}}{\mathbf{1} \mathbf{2}_{5}} $$

where $12_5$ is really

|                |                    |     |
|----------------|--------------------|-----|
| 5 <sup>1</sup> | **5** <sup>0</sup> |     |
| 1              | 2                  | 5   |

In the decimal system a carry of ten is made, but in the quinary system a carry of five is

EXAMPLE: Add 3245 and 4335.

Then, $\mathbf{4}_5$ plus $\mathbf{3}_5$ is $\mathbf{12}_5$ therefore, write

$$ \begin{array}{r}
    324_5 \\
    + 433_5 \\
    \hline
    2_5
  \end{array} $$

with a carry of one group of five. Then, $2_5$ plus $3_5$ is $10_5$ and the carry brings the total to $11_5$ so we write

\$\$ \begin{array}{r} \$\$

with a carry of one group of $(5)^2$ . This gives $\mathbf{3}_5$ plus $\mathbf{4}_5$ equals $\mathbf{12}_5$ and the carry of one brings the total to 13\<sub\>5\</sub\>. Therefore, we have

$$ \begin{array}{r}
    324_5 \\
    + 433_5 \\
    \hline
    1312_5
  \end{array} $$

EXAMPLE: Add $3042_5$ and $4323_5$ . SOLUTION: Write

|     |      |     |            |     |        |      |      |        |        |       |     |     |
|-----|------|-----|------------|-----|--------|------|------|--------|--------|-------|-----|-----|
| \+  | 0    | 1   | 2          | 3   | 4      | 5    | 6    | 7      | 8      | 9     | \]} | A   |
| 0   | 0 \< | 1   | 2          | 3   | 4      | 5    | 6    | 7      | 8      | 9     | h   |     |
| 1   | 1    | 2\_ | 3          | 4   | 5      | 6    | 7    | 8      | 9      | 10    | 11  |     |
| 2   | 2    | 3   | **~** ~4\_ | 5   | 6      | 7    | 8    | 9      | 10     | 11    | П   |     |
| 3   | 3    | 4   | 5          | 6\_ | 7      | 8    | 9    | 10     | 11     | 12    | Ш   |     |
| 4   | 4    | 5   | 6          | 7   | \`-8\_ | 9    | 10   | 11     | 12     | 13    | I۶  | С   |
| 5   | 5    | 6   | 7          | 8   | 9      | 10\_ | 11   | 12     | 13     | 14    | Ш   |     |
| 6   | 6    | 7   | 8          | 9   | 10     | 11   | 12\_ | 13     | 14     | 15    | Ш   |     |
| 7   | 7    | 8   | 9          | 10  | 11     | 12   | 13   | \_14\_ | 15     | 16    | Ш   |     |
| 8   | 8    | 9   | 10         | 11  | 12     | 13   | 14   | 15     | \_16\_ | 17    | Ш   |     |
| 9   | 9    | 10  | 11         | 12  | 13     | 14   | 15   | 16     | 17     | \`~18 | IJ  |     |
| B   |      |     |            |     |        |      |      |        |        |       | •   |     |

Figure 5-2.—Decimal addition.

[Figure, page 86]

Figure 5-3.—Quinary addition.

Then, in steps, with the carry indicated, we have

$$ \begin{array}{r}
    1 \\
    3042_5 \\
    + 4323_5 \\
    \hline
    0_5
  \end{array} $$

$$ \begin{array}{r}
    1 \\
    3042_5 \\
    + 4323_5 \\
    \hline
    20_5
  \end{array} $$

$$ \begin{array}{r}
    0 \\
    3042_5 \\
    + 4323_5 \\
    \hline
    420_5 \\
    \hline
    4323_5 \\
    + 4323_5 \\
    \hline
    12420_5
  \end{array} $$

This process is quite satisfactory until we try to add, in base five, the following (omit subscripts for simplicity):

We add the $5^0$ column and find we have a sum of 28 or $103_5$ . ( $103_5$ may be found by counting 28 objects.) Our problem is, what do we carry? In this case we carry $10_5$ which is 5. Then the next column sum is 26 which is $101_5$ . Therefore, we write the sum as

10135

PROBLEMS: Add the following base five numbers.

[Figure, page 87]

Binary addition facts are shown in figure 5-4. Notice that a binary digit has only two possible values, 0 and 1. A carry of two is involved in binary addition. That is, when we add one and one the sum is two, but we have no two so we write $10_2$ which indicates one group of $(2)^1$ and no group of one.

**EXAMPLE:** Add 1011\<sub\>2\</sub\> and 1101\<sub\>2\</sub\>.

Then, one and one are two, but "two" is

[Figure, page 87]

Figure 5-4.—Binary addition.

### so we write

$$ \begin{array}{r}
    1 \\
    1011_2 \\
    + 1101_2 \\
    \hline
    0
  \end{array} $$

and carry a one. The following steps, with the carry indicated, show the completion of our addition.

$$ \begin{array}{r}
    1 \\
    1011_2 \\
    + 1101_2 \\
    \hline
    0_2
  \end{array} $$

\$\$ \begin{array}{r} \$\$

$$ \begin{array}{r}
    1 \\
    1011_2 \\
    + 1101_2 \\
    \hline
    000_2 \\
    \hline
    1011_2 \\
    + 1101_2
  \end{array} $$

Notice in the last step we added three ones which total three, and "three" is written as

110002

EXAMPLE: Add $111_2$ , $101_2$ , and $11_2$ .

$$ \begin{array}{c}
1\\111_2\\101_2\\+&11_2\\\hline\\1_2\\\hline\\1111_2\\101_2\\+&11_2\\\hline\\111_2\\101_2\\+&11_2\\\hline\\1111_2\\101_2\\+&11_2\\\hline\\\end{array} $$

We may verify this by writing

$$ 1112 = 7 $$ $$ 1012 = 5 $$ $$ + 112 = 3 $$ $$ 15 $$

and 15 in base two is $1111_2$ .

PROBLEMS: Add the following base two numbers.

- 1\. 11
  - \+ 101
- 2\. 101
  - \+ 1010
- 3\. 11
  - 11

  <!-- -->

  - 11

  <!-- -->

  - \+ 11

ANSWERS:

- 1\. 1000\<sub\>2\</sub\>
- **2.** 1111\<sub\>2\</sub\>
- **3** . 1100\<sub\>2\</sub\>

The octal system has the digits 0, 1, 2, 3, 4, 5, 6, and 7. When an addition carry is made, the carry is eight. The addition facts are shown in figure 5-5.

|     |     |       |     |        |      |        |      |          |             |     |
|-----|-----|-------|-----|--------|------|--------|------|----------|-------------|-----|
| \+  | 0   | 1     | 2   | 3      | 4    | 5      | 6    | 7        | }           | A   |
| 0   | 0\. | 1     | 2   | 3      | 4    | 5      | 6    | 7        | ħ           |     |
| 1 ( | 1   | ~ 2 ~ | 3   | 4      | 5    | 6      | 7    | 10       | $\parallel$ |     |
| 2   | 2   | 3     | 4\_ | 5      | 6    | 7      | 10   | 11       | П           |     |
| 3   | 3   | 4     | 5   | \` 6、 | 7    | 10     | 11   | 12       | \|}         | C   |
| 4   | 4   | 5     | 6   | 7      | 10\_ | 11     | 12   | 13       | Ш           |     |
| 5   | 5   | 6     | 7   | 10     | 11   | \`12\_ | 13   | 14       |             |     |
| 6   | 6   | 7     | 10  | 11     | 12   | 13     | 14\_ | 15       | Ħ           |     |
| 7   | 7   | 10    | 11  | 12     | 13   | 14     | 15   | **~** 16 | ĮJ.         |     |

Figure 5-5.—Octal addition.

When we add $7_8$ and $6_8$ we have a sum of thirteen but thirteen in base eight is one group of eight and five groups of one. We write

$$ \frac{7_8}{6_8} $$

EXAMPLE: Add 7658 and 6758.

$$ \begin{array}{r}
1\\765_8\\+675_8\\\hline
2_8\\1\\765_8\\+675_8\\\hline
62_8
\end{array} $$

$$ 765_{8} + 675_{8} = 1662_{8} $$

we find the sum is twenty and twenty is written as one group of twelve and eight groups of one; that is,

$$ 9_{12} + e_{12} = 18_{12} $$

PROBLEMS: Add the following octal numbers.

The addition facts for the base twelve system are shown in figure 5-6. The t equals ten and the e equals eleven. When a carry is made the carry is twelve. When we add $9_{12}$ and $e_{12}$

В

**EXAMPLE:** Add $8te2_{12}$ and $9e4_{12}$ . SOLUTION: Write

$$ \begin{array}{r}
    & 8 \text{te} 2_{12} \\
    + 9 \text{e} 4_{12} \\
    \hline
    & t6_{12}
  \end{array} $$

$$ \begin{array}{r} 8 \text{te} 2_{12} \\ + & 9 \text{e} 4_{12} \\ \hline & 8 \text{t} 6_{12} \end{array} $$

\$\$ 8\text{te}2\_{12} \\ + 9\text{e}4\_{12} \\ \hline 98\text{t}6\_{12} \$\$

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|
| \+ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | t | e | } | A |
| 0 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | t | e | 5 |  |
| 1 | 1 | \\ \\ \\ \\ 2. | 3 | 4 | 5 | 6 | 7 | 8 | 9 | t | e | 10 | \| |  |
| 2 | 2 | 3 | \- 4 | 5 | 6 | 7 | 8 | 9 | t | e | 10 | 11 |  |  |
| 3 | 3 | 4 | 5 | **\`** ~ 6 | 7 | 8 | 9 | t | e | 10 | 11 | 12 |  |  |
| 4 | 4 | 5 | 6 | 7 ~ | \` ~ 8 \_ | 9 | t | е | 10 | 11 | 12 | 13 | ll |  |
| 5 | 5 | 6 | 7 | 8 | 9 | \`\`t. | e | 10 | 11 | 12 | 13 | 14 | \|≻ | С |
| 6 | 6 | 7 | 8 | 9 | t | e | 10~ | \_11 | 12 | 13 | 14 | 15 | \|\| |  |
| 7 | 7 | 8 | 9 | t | е | 10 | 11 | 12 | \_13 | 14 | 15 | 16 |  |  |
| 8 | 8 | 9 | t | e | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |  |  |
| 9 | 9 | t | e | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |  |  |
| \| t \| | t | e | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |  |  |
| е | е | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | \`1t | ١ |  |

Figure 5-6.—Duodecimal addition.

PROBLEMS: Add the following duodecimal numbers.

1\.

\+ e

2\. 9t6

\+ e45

3\. te7t

\+ 9979

ANSWERS:

β

1\. 19\<sub\>12\</sub\>

2\. 192e\<sub\>12\</sub\>

3\. 18937\<sub\>12\</sub\>

The hexadecimal or base sixteen system addition facts are shown in figure 5-7. There are sixteen symbols needed; therefore, the letters A, B, C, D, E, and F are used for digits greater than 9. In addition in this system groups of sixteen are carried.

EXAMPLE: Add 3A9\<sub\>16\</sub\> and E86\<sub\>16\</sub\>. SOLUTION: Write

3A9\<sub\>16\</sub\> + E86\<sub\>16\</sub\> $F_{16}$

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|
| \+ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | A | В | С | D | E | F | } α |
| 0 | ,o *'* | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | A | В | С | D | E | F | ĺ |
| 1 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | A | В | С | D | E | F | 10 |  |
| 2 | 2 | 3 | \`4, | 5 | 6 | 7 | 8 | 9 | A | В | С | D | E | F | 10 | 11 |  |
| 3 | 3 | 4 | 5 | \`6、 | 7 | 8 | 9 | A | В | С | D | E | F | 10 | 11 | 12 |  |
| 4 | 4 | 5 | 6 | 7 | \`8 | 9 | A | В | С | D | Е | F | 10 | 11 | 12 | 13 |  |
| 5 | 5 | 6 | 7 | 8 | 9 | A | В | С | D | Е | F | 10 | 11 | 12 | 13 | 14 |  |
| 6 | 6 | 7 | 8 | 9 | A | В | ,,c ′ | D | E | F | 10 | 11 | 12 | 13 | 14 | 15 | \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ |
| 7\. | 7 | 8 | 9 | A | В | С | D | \`E\_ | F | 10 | 11 | 12 | 13 | 14 | 15 | 16 |  |
| 8 | 8 | 9 | A | В | С | D | E | F | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |  |
| 9 | 9 | A | В | С | Œ | E | F | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |  |
| Α | A | В | С | D | E | F | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |  |
| В | В | С | D | E | F | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 1A |  |
| С | С | ď | E | F | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 1A | 1B | } |
| D | D | E | F | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 1A | 1B | 1C |  |
| E | Е | F | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 1A | 1B | 1C | **1** D |  |
| F | F | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 1A | 1B | 1C | 1D | 1E |  |

Figure 5-7.—Hexadecimal addition.

$$ \begin{array}{r}
    1 \\
    3A9_{16} \\
    + E86_{16} \\
    \hline
    2F_{16}
\end{array} $$

EXAMPLE: Add BC2\<sub\>16\</sub\> and EFA\<sub\>16\</sub\>.

$$ \begin{array}{c}
0 \\
BC2_{16} \\
+ EFA_{16} \\
\hline
C_{16}
\end{array} $$

$$ \begin{array}{c}
1\\BC2_{16}\\+EFA_{16}\\\hline
BC_{16}
\end{array} $$

$$ \frac{\text{BC2}_{16}}{\text{+ EFA}_{16}} $$ $$ \frac{\text{1ABC}_{16}}{\text{1ABC}_{16}} $$

PROBLEMS: Add the following hexadecimal numbers.

- 1\. 9A6
  - \+ B84
- 2\. ABC
  - \+ EF9
- 3\. 87A2
  - \+ F9EC

ANSWERS:

1\. 152A\<sub\>16\</sub\>

- 2\. 19B5\<sub\>16\</sub\>
- 3\. 1818E\<sub\>16\</sub\>

### SUBTRACTION

Subtraction in any number system is performed in the same manner as in the decimal system. In the process of addition we were faced with the "carry," and in subtraction we are faced with "borrowing."

Since the process of subtraction is the opposite of addition, we may use the addition tables for subtraction facts for the various bases discussed previously.

Figure 5-2 is the addition table for the decimal system. Since this table indicates that

$$ A + B = C $$

we may use this table for subtraction facts by writing

$$ A + B = C $$

$$ C - A = B $$

or

$$ C - B = A $$

To subtract 8 from 15, find 8 in either the A row or B column. Find where this row or column intersects with a value of 15 for C, then move to the remaining row or column to find the remainder.

This problem, when written in the familiar form of

15 minuend

8 subtrahend

7 remainder requires the use of the "borrow"; that is, when we try to subtract 8 from 5 to obtain a positive remainder, we cannot accomplish this. We borrow the 1 which is really one group of ten. Then, one group of ten and 5 groups of one equals 15 groups of one. Then, 15 groups less 8 groups gives the 7 remainder. While this may seem trivial, it nevertheless points out the process used in all number bases. This process may become confusing, when the base is something other than the familiar decimal base.

Figure 5-3 may be used in quinary subtraction in the same manner as figure 5-2 was used in decimal subtraction; that is, $4_5$ from $12_5$ is $3_5$ . To find this difference locate 4 in the A row, move down to $12_5$ in the C array, then across to 3 in the B column. In the familiar form of

$$ \begin{array}{r}
    12_5 \\
    - 4_5 \\
    \hline
    3_5
  \end{array} $$

we find we must borrow the 1 from the left place value. This 1 is really one group of 5, therefore one group of 5 added to 2 is 7 and 4 from 7 is 3.

Notice that we solve the previous problem by thinking in base ten but writing in base five. This is permissible because the previous problem may be shown as follows:

$$ 12_{5} - 4_{5} $$ $$ = 1(5)^{1} + 2(5)^{0} - 4(5)^{0} $$ $$ = 1(4 + 1) + 2(1) - 4(1) $$ $$ = 4 + 1 + 2 - 4 $$ $$ = 4 - 4 + 1 + 2 $$ $$ = 0 + 1 + 2 $$ $$ = 3 $$

where all numbers are in base five. **EXAMPLE** : Subtract 43\<sub\>5\</sub\> from 431\<sub\>5\</sub\>.

Thinking in decimal notation, we borrow 1 group of five from the 3 groups of five and write

and then borrow 1 group of $(5)^2$ from the 4 groups of $(5)^2$ which gives

and we write

Notice that in the indicated "borrow" we write the numeral which indicates the base. This is for explanation purposes only; there is really no numeral 5 in base five. This holds for the following indicated "borrowing" process in the other bases.

PROBLEMS: Find the remainder in the following.

\$\$ \begin{array}{r} - 4\_{5} \\ 2. \$\$

$23_{5}$

ANSWERS:

When subtracting in base two, the addition table in figure 5-4 is used. To subtract 12 from 102 the borrow of two is used. That is,

is one group of $(2)^1$ and no group of $(2)^0$ minus one group of $(2)^0$ . Thinking in base ten, this is 2 minus 1 which is 1. This may be verified by using figure 5-4.

EXAMPLE: Subtract 11\<sub\>2\</sub\> from 101\<sub\>2\</sub\>. SOLUTION: Write

Then, 1 from 1 is 0 and write

$$ \frac{101_2}{-\frac{11_2}{0_2}} $$

Now, borrow the left hand 1 which has the value two when moved to the next column to the right. 1 from 2 is 1, and

PROBLEMS: Perform the indicated operation in the following.

- 1\. $11_2$
  - 1\<sub\>2\</sub\>
- 10112
  - 1019
- 3\. 10009
  - 101\<sub\>2\</sub\>

<!-- -->

- 1\. 10,
- 2\. 1102
- 3\. 11,

Figure 5-5 contains the octal subtraction facts in that

$$ C - B = A $$

or

$$ C - A = B $$

EXAMPLE: Find the remainder when $6_8$ is subtracted from 13\<sub\>8\</sub\>.

SOLUTION: If, in figure 5-5,

$$ C = 13_8 $$

$$ B = 6_8 $$

$$ C - B = A $$

$$ 13_8 - 6_8 = 5_8 $$

EXAMPLE: Subtract 326\<sub\>8\</sub\> from 432\<sub\>8\</sub\>. SOLUTION: Write

then, borrow one group of eight from the 3 which gives eight plus two equals ten. Six from ten is four. Write

and then

$$ \begin{array}{r}
    8 \\
    422_8 \\
    \hline
    - 326_8 \\
    \hline
    104_8
  \end{array} $$

PROBLEMS: Find the remainder in the following.

- 1\. 637\<sub\>9\</sub\>
  - **226** \<sub\>8\</sub\>
- 2\. 3206
  - **2737** \<sub\>8\</sub\>
- 3\. 4006
  - 1767\<sub\>8\</sub\>

<!-- -->

- 1\. 411\<sub\>8\</sub\>
- 2\. 247\<sub\>c\</sub\>
- 3\. 2017\<sub\>S\</sub\>

Through the use of figure 5-6 we find that $13_{12}$ minus $9_{12}$ is $6_{12}$ . This may be explained by writing

We borrow one group of twelve and add it to the three groups of one to obtain fifteen. Then, nine from fifteen is six. Therefore,

$$ 13_{12} - 9_{12} = 6_{12} $$

Here, as before, we think in base ten and write in the base being used.

EXAMPLE: Subtract 2e9\<sub\>12\</sub\> from t64\<sub\>12\</sub\>. SOLUTION: Write

Borrow one group of twelve and add it to four to obtain sixteen. Then nine from sixteen is seven. Write

Then, borrow one group from t, the $(12)^2$ column, and add it to the five groups of $(12)^1$ to obtain seventeen groups of $(12)^1$ minus e groups of $(12)^1$ for a remainder of six groups of $(12)^1$ . Write

then, $\mathbf{2}_{12}$ from $\mathbf{9}_{12}$ is $\mathbf{7}_{12}$ , therefore,

\$\$ \begin{array}{ccc \$\$

PROBLEMS: Find the remainder in the following.

- 1\. 96e\<sub\>12\</sub\>
  - $25t_{12}$
- 2\. 6t9\<sub\>12\</sub\>
  - 37e\<sub\>12\</sub\>
- 3\. $e76_{12}$
  - 9te\<sub\>12\</sub\>

<!-- -->

- 1\. 711\<sub\>12\</sub\>
- 2\. 32t\<sub\>12\</sub\>
- 3\. 187\<sub\>12\</sub\>

In figure 5-7 we use the symbols $\alpha$ (Alpha), $\beta$ (Beta), and $\gamma$ (Gamma) in place of A, B, and C for the row, column, and array, because A, B, and C are used as symbols in the hexadecimal system. If

$$ \alpha + \beta = \gamma $$

$$ \gamma - \beta = \alpha $$

$$ \gamma - \alpha = \beta $$

Subtraction in this system is the same as in the other systems previously discussed except a borrow of sixteen is made when required.

EXAMPLE: Find the remainder when $39E_{16}$ is subtracted from $9C6_{16}$ .

Then, borrow one group of sixteen from C and add it to six to obtain twenty-two. E (fourteen) from twenty-two is eight. Write

\$\$ \begin{array}{ccc \$\$

Then, nine from B (eleven) is two, therefore

and nine minus three is six, then

\$\$ \begin{array}{ccc \$\$

PROBLEMS: Find the remainder in the following.

### Subtraction By Complements

Digital computers are generally unable to perform subtraction in the manner previously discussed because the process of borrowing is inconvenient and expensive to mechanize. Therefore, the process of addition of complements is used in place of subtraction. By complement we mean the number or quantity required to fill or complete something in respect to a known reference.

The nines complement of a decimal number is that number which, when added to an original number, will yield nines in each place value column of the original number; that is, the nines complement of 32 is 67 because when 67 is added to 32 the sum is 99.

If we now add one to the nines complement of 32, that is,

we have the tens complement of 32. Notice that if we add a number (32) and its tens complement (68) we have a sum of 100. Therefore, we define the tens complement of a number as that number which, when added to the original number, yields a 1 in the next higher place value column than the highest contained in the original number. This 1 is followed by zeros in all other place value columns. The tens complement of 39 is

$$ 100 - 39 = 61 $$

Notice that the tens complement is in reference to a power of ten equal to the number of place value columns in the original number. This may be shown as follows:

|        |                 |                 |
|--------|-----------------|-----------------|
| Number | Tens Complement | Reference       |
| 8      | 2               | 10 <sup>1</sup> |
| 36     | 64              | $10^2$          |
| 704    | 296             | $10^3$          |

Rather than subtract the subtrahend from the minuend we may add the tens complement of the subtrahend (found with reference to the power of ten one place value higher than either the subtrahend or minuend) to the minuend and then decrease this sum by the reference power of ten used. A step-by-step process is shown to explain the preceding statement.

EXAMPLE: Subtract 26 from 49 using complements.

The complement of 26 is 74:

$$ 100 - 26 = 74 $$

This may be rearranged as

$$ 100 - 74 = 26 $$

Now, instead of writing

$$ 49 - 26 $$

write

$$ 49 - (100 - 74) $$ $$ = 49 - 100 + 74 $$ $$ = 49 + 74 - 100 $$ $$ = 23 $$

This indicates that the minuend (49) plus the tens complement (74) of the subtrahend are added, then the reference power of ten used (100) is subtracted to give the difference of (23). Notice that we could write

$$ \begin{array}{r}
49 \\
- 26
\end{array} $$ \nequals $$ \begin{array}{r}
49 \\
+ 74 - 100 \\
\hline
123 - 100
\end{array} $$ $$ = 23 $$

We had only to drop the digit (1) found in the left place value column higher than the highest place value column of the subtrahend. Generally, this digit (1), which is developed, indicates that the difference (23) is a positive value.

EXAMPLE: Subtract 36 from 429 using complements.

429 minuend36 subtrahend

429 minuend

\+ 964 tens complement of subtrahend with reference to 10\<sup\>3\</sup\>

Now, rather than drop the 1 in 1393 change it to + which indicates a positive answer of 393.

The procedure for subtracting a larger number from a smaller number is slightly different from the previous example. The 1 developed previously will not be developed and a zero will replace the 1. The zero indicates a negative value but the apparent difference is the complement of the true remainder. This is shown in the following example.

EXAMPLE: Subtract 362 from 127.

127 minuend362 subtrahend

127 minuend

\+ 638 tens complement of subtrahend

0765 apparent remainder

Since there was no 1 generated, we find the true remainder by taking the complement of the apparent remainder and also replacing the 0 with a negative sign to indicate a negative value.

The process of subtraction by using complements in binary is similar to that of decimal. The ones complement of a binary number is found by replacing all ones by zeros and all zeros by ones. This process is called inversion. Therefore, the ones complement of $1001_2$ is $0110_2$ . The twos complement is found by adding a 1 to the ones complement; that is,

<table style="width:99%;">
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<tbody>
<tr>
<th>Number</th>
<th>Ones<br />
Complement</th>
<th>Twos<br />
Complement</th>
</tr>
&#10;<tr>
<td><strong>101</strong> <sub>2</sub></td>
<td>0102</td>
<td> 011 _2 </td>
</tr>
<tr>
<td> 1011 _2 </td>
<td> 0100 _2 </td>
<td>01012</td>
</tr>
<tr>
<td> 1111 _2 </td>
<td>0000<sub>2</sub></td>
<td>0001<sub>2</sub></td>
</tr>
</tbody>
</table>

Notice that the number $101_2$ plus its twos complement $011_2$ equals $1000_2$ which has a 1 developed in the next higher place value column and followed by zeros. The same technique is followed in binary as was used in decimal.

EXAMPLE: Subtract $01101_2$ from $11001_2$ using complements.

$\begin{array}{cc} & 11001_2 & \text{minuend} \\ - & 01101_2 & \text{subtrahend} \end{array}$

$11001_2$ minuend

\+ 10011 $_2$ twos complement of subtrahend

$101100_2$ difference

= + 01100 positive difference

As in the decimal system, the 1 which is developed indicates a positive answer. If a zero is present, it indicates a negative apparent answer and the true answer is the complement of the apparent answer.

**EXAMPLE:** Subtract $1011_2$ from $1001_2$ using complements.

$1001_2$ minuend $1011_2$ subtrahend

1001\<sub\>2\</sub\> minuend

\+ $0101_2$ twos complement of subtrahend

01110\<sub\>2\</sub\> apparent difference twos complement of the apparent difference with the zero indicating a negative difference

CAUTION: When finding the twos complement of a number, do not forget to add a 1 after the inversion process.

PROBLEMS: Subtract in binary using the complements.

1\. 1101 from 1110

2\. 101 from 1011

3\. 1101 from 1001

4\. 111 from 10

ANSWERS:

$1. + 0001_2$

$2. + 0110_{9}$

$3. - 0100_{2}$

4\. - 101\<sub\>9\</sub\>

### MULTIPLICATION

Multiplication in any number system is performed in the same manner as in the decimal system. Each system has a unique digit multiplication table. These tables will be discussed with each system. The rows, columns, and arrays of these tables are labeled in the same fashion as the addition tables. Only the sign of operation and array values are different.

|      |     |     |     |     |     |     |     |     |     |     |      |     |
|------|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|------|-----|
| х    | 0   | 1   | 2   | 3   | 4   | 5   | 6   | 7   | 8   | 9   | \]}  | A   |
| 0    | 0   | 0   | 0   | 0   | 0   | 0   | 0   | 0   | 0   | 0   | ħ    |     |
| 1    | 0   | 1   | 2   | 3   | 4   | 5   | 6   | 7   | 8   | 9   | Ш    |     |
| 2    | 0   | 2   | 4   | 6   | 8   | 10  | 12  | 14  | 16  | 18  | \|\| |     |
| 3    | 0   | 3   | 6   | 9   | 12  | 15  | 18  | 21  | 24  | 27  | II   |     |
| 4    | 0   | 4   | 8   | 12  | 16  | 20  | 24  | 28  | 32  | 36  | \|\> | С   |
| 5    | 0   | 5   | 10  | 15  | 20  | 25  | 30  | 35  | 40  | 45  | ll   |     |
| 6    | 0   | 6   | 12  | 18  | 24  | 30  | 36  | 42  | 48  | 54  | Ш    |     |
| 7 \| | 0   | 7   | 14  | 21  | 28  | 35  | 42  | 49  | 56  | 63  | Ш    |     |
| 8    | 0   | 8   | 16  | 24  | 32  | 40  | 48  | 56  | 64  | 72  | Ш    |     |
| 9    | 0   | 9   | 18  | 27  | 36  | 45  | 54  | 63  | 72  | 81  | Ŋ    |     |
|      |     |     |     | •   |     |     |     |     |     |     | ı    |     |

Figure 5-8.—Decimal multiplication.

In multiplication in the decimal system, certain rules are followed which use the decimal digit multiplication and decimal digit addition tables. These rules are well known and apply to direct multiplication in any number system. Figure 5-8 shows the decimal multiplication facts.

В

The direct method of multiplication of decimal numbers is shown in the following example.

EXAMPLE: Multiply 32 by 25.

25 = 20 + 5

The same problem written as

$$ \frac{x 25}{x 25} $$ gives $$ 32(5) $$ = 160 partial product

The technique generally used is

$$ \begin{array}{r}
    32 \\
    \hline
    x 25 \\
    \hline
    160 \\
    \hline
    64 \\
    \hline
    800
  \end{array} $$

Notice that the 64 really represents 640 but the zero is omitted.

EXAMPLE: Multiply 306 by 762. SOLUTION: Write

|        |                 |
|--------|-----------------|
| 306    | factor          |
| x 762  | factor          |
| 612    | partial product |
| 1836   | partial product |
| 2142   | partial product |
| 233172 | product         |

Figure 5-9 shows the multiplication facts for base five. Notice that when we multiply $3_5$ by $2_5$ we think in base ten and write the product in base five; that is, $3_5 \times 2_5$ is six, and six in base five is one group of $(5)^1$ and one group of $(5)^0$ . Therefore, we write

<table style="width:96%;">
<colgroup>
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
</colgroup>
<tbody>
<tr>
<th></th>
<th></th>
<th></th>
<th>$$ \begin{array}{c}
3 \\
x  2 \\
\hline
11 \\
5
\end{array} $$</th>
<th><u>5</u></th>
<th></th>
<th></th>
<th></th>
</tr>
&#10;<tr>
<td>х</td>
<td>0</td>
<td>1</td>
<td>2</td>
<td>3</td>
<td>4</td>
<td>}</td>
<td>A</td>
</tr>
<tr>
<td>0</td>
<td>0</td>
<td>0</td>
<td>0</td>
<td>0</td>
<td>0</td>
<td>h</td>
<td></td>
</tr>
<tr>
<td>1</td>
<td>0</td>
<td>1</td>
<td>2</td>
<td>3</td>
<td>4</td>
<td></td>
<td></td>
</tr>
<tr>
<td>2</td>
<td>0</td>
<td>2</td>
<td>4</td>
<td>11</td>
<td>13</td>
<td>|}</td>
<td>С</td>
</tr>
<tr>
<td>3</td>
<td>0</td>
<td>3</td>
<td>11</td>
<td>14</td>
<td>22</td>
<td></td>
<td></td>
</tr>
<tr>
<td>4</td>
<td>0</td>
<td>4</td>
<td>13</td>
<td>22</td>
<td>31</td>
<td></td>
<td></td>
</tr>
<tr>
<td><strong>—</strong><br />
В</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

Figure 5-9.—Quinary multiplication.

EXAMPLE: Multiply $304_5$ by $24_5$ . SOLUTION: Write

\$\$ 304_5 \\ \mathbf{x} \\ \mathbf{24}\_5 \$\$

Then, four times four is sixteen and sixteen in base five is $31_5$ . (See fig. 5-9.) Therefore, we write

$$ \begin{array}{r}
    304_{5} \\
    \hline
    x     24_{5} \\
    \hline
    1_{5}
  \end{array} $$

Now, four times zero is zero and the carry of three gives three. Therefore,

$$ \begin{array}{r}
    304_{5} \\
    \hline
    x     24_{5} \\
    \hline
    31_{5}
  \end{array} $$

and $3_5 \times 4_5$ gives $22_5$ . (See fig. 5-9.) The first partial product is

This same procedure is used to find the second partial product as

Then, adding the partial products we find

PROBLEMS: Multiply the following:

ANSWERS:

Figure 5-10 shows the multiplication facts for the binary system. This is the most simple set of facts of any of the number systems and as will be seen the only difficulty in binary multiplication may be in the addition of the partial products.

<table style="width:100%;">
<colgroup>
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
</colgroup>
<tbody>
<tr>
<th></th>
<th>х</th>
<th>0</th>
<th>1</th>
<th>}</th>
<th>A</th>
</tr>
<tr>
<th></th>
<th>0</th>
<th>0<br />
0</th>
<th>0<br />
1</th>
<th>}</th>
<th>С</th>
</tr>
<tr>
<th>•</th>
<th>$\frac{\overline{B}}{B}$</th>
<th>•</th>
<th></th>
<th>•</th>
<th></th>
</tr>
&#10;</tbody>
</table>

Figure 5-10.—Binary multiplication.

**EXAMPLE:** Multiply $101_2$ by $1101_2$ . **SOLUTION:** Write

$$ 1101_2 $$ x $101_2$

The partial products and the products are as follows:

$$ \begin{array}{c|c} 1101_2\\ \hline x & 101_2\\ \hline \hline 1101 & partial product\\ \hline 11010 & partial product\\ \hline 1000001 & product\\ \end{array} $$

As in the addition section, the problem that may be encountered in the addition of the partial products is what to carry. The following example will illustrate this problem.

EXAMPLE: Multiply 1111\<sub\>2\</sub\> by 111\<sub\>2\</sub\> SOLUTION: Write

$$ \begin{array}{c}
1111_{2} \\
\times 111_{2} \\
\hline
1111 \\
1111 \\
1111
\end{array} $$

We add the partial products by writing

\$\$ \begin{array}{r} 1111\_{2} \\ \$\$

and when we add the four ones we find four is written in binary as $100_2$ . We write the zero, then we must carry the $10_2$ . The symbol $10_2$ is really two, thinking in base ten; therefore, we carry two and when two is added to the next three ones we have five. Five is written as $101_2$ ; therefore, we write 1 and carry the $10_2$ or two. Two and two are four so we write zero and carry $10_2$ or two. Finally, two and one are three and we write $11_2$ . The entire addition process is shown as follows:

$$ \begin{array}{r}
    1111 \\
    1111 \\
    \hline
    1111 \\
    \hline
    1101001_{9}
  \end{array} $$

PROBLEMS: Multiply the following.

- 1\. 1010\<sub\>2\</sub\>
  - $x 101_2$
- 2\. 1110\<sub\>2\</sub\>
  - x 111\<sub\>2\</sub\>
- **3** . 11011\<sub\>2\</sub\>
  - x 1101\<sub\>2\</sub\>

ANSWERS:

- 1\. 110010\<sub\>2\</sub\>
- 2\. 1100010\<sub\>2\</sub\>
- **3.** 101011111\<sub\>2\</sub\>

Base eight multiplication facts are given in figure 5-11. When multiplying $6_8$ by $7_8$ we find the product by thinking "six times seven is forty-two" and writing forty-two as five groups of eight and two groups of one or

$$ 6_8 \times 7_8 = 52_8 $$

|                                      |     |     |     |     |     |     |     |     |      |     |
|--------------------------------------|-----|-----|-----|-----|-----|-----|-----|-----|------|-----|
| х                                    | 0   | 1   | 2   | 3   | 4   | 5   | 6   | 7   | }    | A   |
| 0                                    | 0   | 0   | 0   | 0   | 0   | 0   | 0   | 0   | h    |     |
| 1                                    | 0   | 1   | 2   | 3   | 4   | 5   | 6   | 7   | 11   |     |
| 2                                    | 0   | 2   | 4   | 6   | 10  | 12  | 14  | 16  | \[\] |     |
| 3                                    | 0   | 3   | 6   | 11  | 14  | 17  | 22  | 25  | I}\_ | С   |
| 4                                    | 0   | 4   | 10  | 14  | 20  | 24  | 30  | 34  | II   |     |
| 5                                    | 0   | 5   | 12  | 17  | 24  | 31  | 36  | 43  | \|\| |     |
| 6                                    | 0   | 6   | 14  | 22  | 30  | 36  | 44  | 52  | 11   |     |
| 7                                    | 0   | 7   | 16  | 25  | 34  | 43  | 52  | 61  | IJ   |     |
| $\stackrel{\smile}{\Longrightarrow}$ |     |     |     |     |     |     |     |     | )    |     |

Figure 5-11.—Octal multiplication.

EXAMPLE: Multiply $41_8$ by $23_8$ . SOLUTION: Write

В

$$ \begin{array}{r}
41_8 \\
\times 23_8 \\
\hline
143 \\
\underline{102} \\
1163_8
\end{array} $$

PROBLEMS: Multiply the following.

- 1\. 703\<sub\>8\</sub\> x 24\<sub\>8\</sub\>
- 2\. 324\<sub\>8\</sub\>x 103\<sub\>8\</sub\>
- 3\. 762\<sub\>8\</sub\> x 765\<sub\>8\</sub\>

<!-- -->

- 1\. 21474\<sub\>8\</sub\>
- 2\. 33574\<sub\>8\</sub\>
- 3\. 747232\<sub\>8\</sub\>

### Duodecimal

Multiplication facts for the base twelve system are shown in figure 5-12. The process of multiplication is the same as in other bases.

**EXAMPLE:** Multiply $9_{12}$ by $5_{12}$ .

|         |     |     |     |     |     |     |     |     |     |     |     |     |      |     |
|---------|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|------|-----|
| х       | 0   | 1   | 2   | 3   | 4   | 5   | 6   | 7   | 8   | 9   | t   | e   | \]}  | A   |
| 0       | 0   | 0   | 0   | 0   | 0   | 0   | 0   | 0   | 0   | 0   | 0   | 0   | 1    |     |
| 1       | 0   | 1   | 2   | 3   | 4   | 5   | 6   | 7   | 8   | 9   | t   | e   | Ш    |     |
| 2       | 0   | 2   | 4   | 6   | 8   | t   | 10  | 12  | 14  | 16  | 18  | 1t  | 11   |     |
| \| 3 \| | 0   | 3   | 6   | 9   | 10  | 13  | 16  | 19  | 20  | 23  | 26  | 29  | 11   |     |
| 4       | 0   | 4   | 8   | 10  | 14  | 18  | 20  | 24  | 28  | 30  | 34  | 38  | \|}  | С   |
| 5       | 0   | 5   | t   | 13  | 18  | 21  | 26  | 2e  | 34  | 39  | 42  | 47  | Ш    |     |
| 6       | 0   | 6   | 10  | 16  | 20  | 26  | 30  | 36  | 40  | 46  | 50  | 56  | Ш    |     |
| 7       | 0   | 7   | 12  | 19  | 24  | 2e  | 36  | 41  | 48  | 53  | 5t  | 65  | 11   |     |
| 8       | 0   | 8   | 14  | 20  | 28  | 34  | 40  | 48  | 54  | 60  | 68  | 74  | П    |     |
| 9 \|    | 0   | 9   | 16  | 23  | 30  | 39  | 46  | 53  | 60  | 69  | 76  | 83  | \|\| |     |
| \[ t \] | 0   | t   | 18  | 26  | 34  | 42  | 50  | 5 t | 68  | 76  | 84  | 92  | Ш    |     |
| е       | 0   | e   | 1t  | 29  | 38  | 47  | 56  | 65  | 74  | 83  | 92  | t1  | IJ   |     |

Figure 5-12.—Duodecimal multiplication.

Nine times five is forty-five in base ten, and forty-five is written as three groups of twelve and nine groups of one, in base twelve; that is,

\$\$ 9\_{12} \\ x 5\_{12} \\ \hline 39\_{12} \$\$

EXAMPLE: Multiply $5_{12}$ by $7_{12}$ .

$$ \frac{5_{12}}{x 7_{12}} $$

and thirty-five in base ten is written as two groups of twelve and eleven groups of one, in base twelve; therefore,

$$ \begin{array}{c}
    5_{12} \\
    x    7_{12} \\
    \hline
    2e_{12}
\end{array} $$

PROBLEMS: Multiply the following.

- 1\. $29_{12}$ x $32_{12}$
- 2\. t7\<sub\>12\</sub\> x 31\<sub\>12\</sub\>
- 3\. te6\<sub\>12\</sub\> x e\<sub\>12\</sub\>

<!-- -->

- 1\. 886\<sub\>12\</sub\>
- 2\. 2877\<sub\>12\</sub\>
- 3\. $t066_{12}$

### Hexadecimal

Figure 5-13 gives the multiplication facts for base sixteen and figure 5-7 gives the addition facts. By use of both of these tables, the following examples and problems become self-explanatory.

EXAMPLE: Find the product of $6C_{16}$ and $98_{16}$ .

$$ \begin{array}{c}
6C_{16} \\
\times 98_{16} \\
\hline
360 \\
3CC \\
\hline
4020_{16}
\end{array} $$

EXAMPLE: Find the product of 3A7\<sub\>16\</sub\> and

84\<sub\>16\</sub\>. SOLUTION: Write

$$ \begin{array}{r}
    3A7_{16} \\
    \underline{x \ 84_{16}} \\
    \hline
    E9C \\
    \underline{1D38} \\
    1E21C_{16}
  \end{array} $$

PROBLEMS: Find the product of the following.

- 1\. 67\<sub\>16\</sub\> x 31\<sub\>16\</sub\>
- 2\. ABC\<sub\>16\</sub\> x 32\<sub\>16\</sub\>
- 3\. 678\<sub\>16\</sub\> x 302\<sub\>16\</sub\>

<!-- -->

- 1\. 13B7\<sub\>16\</sub\>
- 2\. 218B8\<sub\>16\</sub\>
- 3\. 1374F0\<sub\>16\</sub\>

### DIVISION

The process of division is the opposite of multiplication; therefore, we may use the multiplication tables for the various bases to show division facts. We will define division by writing

<table style="width:90%;">
<colgroup>
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
</colgroup>
<tbody>
<tr>
<th>×</th>
<th>0</th>
<th>1</th>
<th>2</th>
<th>3</th>
<th>4</th>
<th>5</th>
<th>6</th>
<th>7</th>
<th>8</th>
<th>9</th>
<th>A</th>
<th>В</th>
<th>С</th>
<th>D</th>
<th>E</th>
<th>F</th>
<th>} α</th>
</tr>
&#10;<tr>
<td>0</td>
<td>0</td>
<td>0</td>
<td>0</td>
<td>0</td>
<td>0</td>
<td>0</td>
<td>0</td>
<td>0</td>
<td>0</td>
<td>0</td>
<td>0</td>
<td>0</td>
<td>0</td>
<td>0</td>
<td>0</td>
<td>0</td>
<td>h</td>
</tr>
<tr>
<td>1</td>
<td>0</td>
<td>1</td>
<td>2</td>
<td>3</td>
<td>4</td>
<td>5</td>
<td>6</td>
<td>7</td>
<td>8</td>
<td>9</td>
<td>A</td>
<td>В</td>
<td>С</td>
<td>D</td>
<td>E</td>
<td>F</td>
<td>]]</td>
</tr>
<tr>
<td>2</td>
<td>0</td>
<td>2</td>
<td>4</td>
<td>6</td>
<td>8</td>
<td>A</td>
<td>С</td>
<td>Е</td>
<td>10</td>
<td>12</td>
<td>14</td>
<td>16</td>
<td>18</td>
<td>1A</td>
<td>1C</td>
<td>1E</td>
<td></td>
</tr>
<tr>
<td>3</td>
<td>0</td>
<td>3</td>
<td>6</td>
<td>9</td>
<td>С</td>
<td>F</td>
<td>12</td>
<td>15</td>
<td>18</td>
<td>1B</td>
<td>1E</td>
<td>21</td>
<td>24</td>
<td>27</td>
<td>2A</td>
<td>2D</td>
<td></td>
</tr>
<tr>
<td>4</td>
<td>0</td>
<td>4</td>
<td>8</td>
<td>С</td>
<td>10</td>
<td>14</td>
<td>18</td>
<td>1C</td>
<td>20</td>
<td>24</td>
<td>28</td>
<td>2C</td>
<td>30</td>
<td>34</td>
<td>38</td>
<td>3C</td>
<td></td>
</tr>
<tr>
<td>5</td>
<td>0</td>
<td>5</td>
<td>A</td>
<td>F</td>
<td>14</td>
<td>19</td>
<td>1E</td>
<td>23</td>
<td>28</td>
<td>2D</td>
<td>32</td>
<td>37</td>
<td>3C</td>
<td>41</td>
<td>46</td>
<td>4B</td>
<td></td>
</tr>
<tr>
<td>6</td>
<td>0</td>
<td>6.</td>
<td>С</td>
<td>12</td>
<td>18</td>
<td>1E</td>
<td>24</td>
<td>2A</td>
<td>30</td>
<td>36</td>
<td>3C</td>
<td>42</td>
<td>48</td>
<td>4E</td>
<td>54</td>
<td>5A</td>
<td>\<br />
\<br />
\</td>
</tr>
<tr>
<td>7</td>
<td>0</td>
<td>7</td>
<td>E</td>
<td>15</td>
<td>1C</td>
<td>23</td>
<td>2A</td>
<td>31</td>
<td>38</td>
<td>3F</td>
<td>46</td>
<td>4D</td>
<td>54</td>
<td>5B</td>
<td>62</td>
<td>69</td>
<td></td>
</tr>
<tr>
<td>8</td>
<td>0</td>
<td>8</td>
<td>10</td>
<td>18</td>
<td>20</td>
<td>28</td>
<td>30</td>
<td>38</td>
<td>40</td>
<td>48</td>
<td>50</td>
<td>58</td>
<td>60</td>
<td>68</td>
<td>70</td>
<td>78</td>
<td></td>
</tr>
<tr>
<td>9</td>
<td>0</td>
<td>9</td>
<td>12</td>
<td>1B</td>
<td>24</td>
<td>2D</td>
<td>36</td>
<td>3F</td>
<td>48</td>
<td>51</td>
<td>5A</td>
<td>63</td>
<td>6C</td>
<td>75</td>
<td>7E</td>
<td>87</td>
<td></td>
</tr>
<tr>
<td>A</td>
<td>0</td>
<td>A</td>
<td>14</td>
<td>1E</td>
<td>28</td>
<td>32</td>
<td>3C</td>
<td>46</td>
<td>50</td>
<td>5A</td>
<td>64</td>
<td>6E</td>
<td>78</td>
<td>82</td>
<td>8C</td>
<td>96</td>
<td></td>
</tr>
<tr>
<td>В</td>
<td>0</td>
<td>В</td>
<td>16</td>
<td>21</td>
<td>2C</td>
<td>37</td>
<td>42</td>
<td>4D</td>
<td>58</td>
<td>63</td>
<td>6E</td>
<td>79</td>
<td>84</td>
<td>8F</td>
<td>9A</td>
<td>A5</td>
<td></td>
</tr>
<tr>
<td>С</td>
<td>0</td>
<td>С</td>
<td>18</td>
<td>24</td>
<td>30</td>
<td>3C</td>
<td>48</td>
<td>54</td>
<td>60</td>
<td>6C</td>
<td>78</td>
<td>84</td>
<td>90</td>
<td>9C</td>
<td>8A</td>
<td>В4</td>
<td></td>
</tr>
<tr>
<td>D</td>
<td>0</td>
<td>D</td>
<td>1A</td>
<td>27</td>
<td>34</td>
<td>41</td>
<td>4E</td>
<td>5B</td>
<td>68</td>
<td>75</td>
<td>82</td>
<td>8F</td>
<td>9C</td>
<td>A9</td>
<td>В6</td>
<td>С3</td>
<td></td>
</tr>
<tr>
<td>E</td>
<td>0</td>
<td>E</td>
<td>1C</td>
<td>2A</td>
<td>38</td>
<td>46</td>
<td>54</td>
<td>62</td>
<td>70</td>
<td>7E</td>
<td>8C</td>
<td>9A</td>
<td>A8</td>
<td>В6</td>
<td>C4</td>
<td>D2</td>
<td></td>
</tr>
<tr>
<td>F</td>
<td>0</td>
<td>F</td>
<td>1E</td>
<td>2D</td>
<td>3C</td>
<td>4B</td>
<td>5A</td>
<td>69</td>
<td>78</td>
<td>87</td>
<td>96</td>
<td>A5</td>
<td>В4</td>
<td>С3</td>
<td>D2</td>
<td>El</td>
<td></td>
</tr>
<tr>
<td>β</td>
<td>,</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>-</td>
</tr>
</tbody>
</table>

Figure 5-13.—Hexadecimal multiplication.,

$$ \frac{C}{B} = A $$ if, and only if, $AB = C$ , $B \neq 0$

We show this by use of figure 5-8. That is, if

$C \approx 42$

B = 7

A = 6

For the remainder of this section on division we will use examples and problems for the various number bases along with their respective multiplication tables.

Decimal

EXAMPLE: Divide 54 by 9.

6 9/54 54

Notice that the value of C is the intersection of the values of A and B.

EXAMPLE: Divide 252 by 6. SOLUTION: Write

### Quinary

EXAMPLE: Divide $22_5$ by $4_5$ . SOLUTION: Write

**3** \<sub\>5\</sub\> $4/\overline{22}$

EXAMPLE: Divide $2013_5$ by $3_5$ . SOLUTION: Write

321\<sub\>5\</sub\> 3/201314 11 11 03 \_3\_

PROBLEMS: Divide the following.

- 1\. 134\<sub\>5\</sub\> by 4\<sub\>5\</sub\>
- 2\. $2231_5$ by $4_5$
- 3\. $2131_5$ by $3_5$

<!-- -->

- 1\. 21\<sub\>5\</sub\>
- **2.** 304\<sub\>5\</sub\>
- 3\. 342\<sub\>5\</sub\>

### Octal

EXAMPLE: Divide $234_8$ by $6_8$ . SOLUTION: Write

32\<sub\>8\</sub\> 6/234

EXAMPLE: Divide 765\<sub\>8\</sub\> by 4\<sub\>8\</sub\>. SOLUTION: Write

175\<sub\>8\</sub\> 4/76534 25 24 remainder

PROBLEMS: Divide the following.

- 1\. 202\<sub\>8\</sub\> by 5\<sub\>8\</sub\>
- 2\. 1634\<sub\>8\</sub\> by 7\<sub\>8\</sub\>
- 3\. $372_8$ by $12_8$

<!-- -->

- 1\. 32\<sub\>8\</sub\>
- 2\. 204\<sub\>8\</sub\>
- 3\. 31\<sub\>8\</sub\>

### Binary

EXAMPLE: Divide $1111_2$ by $11_2$ . SOLUTION: Write

EXAMPLE: Divide $101_2$ by $10_2$ .

\$\$ \begin{array}{r} 10_2\\ 10/\overline{101}\\ \underline{\phantom{00000000000000000000000000000000000 \$\$

PROBLEMS: Divide the following

- 1\. $10110_2$ by $10_2$
- 2\. $1000001_2$ by $101_2$
- 3\. $100000_2$ by $100_2$

ANSWERS:

- 1\. 1011\<sub\>2\</sub\>
- 2\. 1101\<sub\>2\</sub\>
- **3.** 1000\<sub\>2\</sub\>

Duodecimal

EXAMPLE: Divide $446_{12}$ by $6_{12}$ . SOLUTION: Write

$$ \begin{array}{r}
    89_{12} \\
    \hline
    6/446 \\
    \hline
    40 \\
    \hline
    46 \\
    \hline
    46 \\
    \hline
    0
  \end{array} $$

EXAMPLE: Divide $417_{12}$ by $5_{12}$ . SOLUTION: Write

$$ \begin{array}{r}
    9e_{12} \\
    \hline
    5/417 \\
    \hline
    39 \\
    \hline
    47 \\
    \hline
    0
  \end{array} $$

PROBLEMS: Divide the following.

- 1\. $2e4_{12}$ by $4_{12}$
- 2\. $1e23_{12}$ by $3_{12}$
- 3\. $19t_{12}$ by $2_{12}$

ANSWERS:

- 1\. 8t\<sub\>12\</sub\>
- **2.** 789\<sub\>12\</sub\>
- 3\. te\<sub\>12\</sub\>

Hexadecimal

EXAMPLE: Divide $D4E_{16}$ by $2_{16}$ . SOLUTION: Write

$$ \begin{array}{r}
    6A7_{16} \\
    2\overline{)D4E} \\
    \hline
    14 \\
    14 \\
    \hline
    E \\
    \hline
    0
\end{array} $$

**EXAMPLE:** Divide $13BC_{16}$ by $3_{16}$ .

PROBLEMS: Divide the following

- 1\. 27B5\<sub\>16\</sub\> by 5\<sub\>16\</sub\>
- 2\. $4B24_{16}$ by $7_{16}$
- 3\. $2CCE_{16}$ by $A_{16}$

ANSWERS:

- 1\. 7F1\<sub\>16\</sub\>
- 2\. ABC\<sub\>16\</sub\>
- 3\. 47B\<sub\>16\</sub\>

### CONVERSIONS

It has been shown that place value is the determining factor in evaluating a number. We will make extensive use of this idea in discussing the various methods of conversions.

### NON-DECIMAL TO DECIMAL

In order to convert a non-decimal number to a decimal number we make use of the polynomial form. That is, we write the non-decimal number in polynomial form and then carry out the indicated operations.

EXAMPLE: Convert 6348 to decimal.

$$ 634_8 = 6(8)^2 + 3(8)^1 + 4(8)^0 $$ $$ = 6(64) + 3(8) + 4(1) $$ $$ = 384 + 24 + 4 $$ $$ = 412 $$

EXAMPLE: Convert $7t0e_{12}$ to decimal; that is, if

$$ 7t0e_{12} = X_{10} $$ , then $X_{10} = ?$

$$ 7t0e_{12} = 7(12)^{3} + 10(12)^{2} + 0(12)^{1} + 11(12)^{0} $$ $$ = 7(1728) + 10(144) + 0(12) + 11(1) $$ $$ = 12096 + 1440 + 0 + 11 $$ $$ = 13547 $$

Therefore, $X_{10} = 13547$ .

Another method of non-decimal to decimal conversion is by synthetic substitution. This method is shown in the following example.

EXAMPLE: Convert 6348 to decimal.

Bring down the six

Multiply the six by the base (expressed in decimal form) and carry the decimal product to the next lower place value column.

Add the three and the carried product

Multiply this sum by the base and carry to the next lower place value column.

Add the four and the carried product to find the decimal equivalent of 6348 to be

and 412 is the decimal equivalent of $634_8$ . The entire previous process may be shown, without carrying out the multiplication, as

|     |     |     |     |
|-----|-----|-----|-----|
| 8   | 6   | 3   | 4   |
|     | 6   |     |     |

is

$$ 6(8)^2 + 3(8) + 4 $$

which is really 6348 written in polynomial form. EXAMPLE: Convert 7te\<sub\>12\</sub\> to decimal.

12 7 10 11 $$ 7(12) $$ 12\[7(12) + 10\] 7 $7(12)$ + 10 12\[7(12) + 10\] + 11

$$ 12[7(12) + 10] + 11 $$ $$ = 7(12)^{2} + 10(12)^{1} + 11(12)^{0} $$ $$ = 1008 + 120 + 11 $$ $$ = 1139 $$

A third method of converting a number from non-decimal to decimal is by use of repeated division where the remainders indicate the decimal equivalent. The divisor is ten expressed in the non-decimal number.

EXAMPLE: Convert 6348 to decimal.

SOLUTION: Ten expressed in base eight is 12; therefore, write

$$ 12/\overline{634} $$

This division is carried out in base eight.

\$\$ \begin{array}{r} 51 \\ 12/634 \\ \underline{\phantom{00000000000000000000000000000000 \$\$

The quotient is now divided by 12\<sub\>8\</sub\>.

This process is continued until the quotient is zero.

$$ 0 $$ $$ 12/4 $$ $$ 0 $$ $$ R_0 = 4_0 = 4 $$

Now, if $634_8 = X_{10}$ then

$$ X_{10} = R_3 \quad R_2 \quad R_1 $$

$$ R_1 = 2 $$ $$ R_2 = 1 $$ $$ R_3 = 4 $$

$$ X_{10} = 412 $$

EXAMPLE: Convert 7t0e\<sub\>12\</sub\> to decimal. SOLUTION: Ten expressed in base twelve is t, therefore, write t/7t0e

0 $t/\overline{1}$ 0 $\overline{R_5 = 1_{12} = 1}$

This division is carried out in base twelve.

$\begin{array}{r}
      94t \\
      t / 7 t 0 e \\
      \hline
      40 \\
      \hline
      40 \\
      \hline
      34 \\
      \hline
      8e \\
      \hline
      84 \\
      \hline
      R_1 = 7_{12} = 7
    \end{array}$

Divide the quotient as follows:

$$ \begin{array}{r}\ne3 \\
t/94t \\
\underline{92} \\
2t \\
\underline{26} \\
R_2 = 4_{12} = 4
\end{array} $$

Then, the quotient e3 is divided by t. That is,

\$\$ \begin{array}{r} 11 \\ t/e3 \\ \underline{\phantom{00000000000000000000000000000000000 \$\$

Further division produces

Therefore, if $7t0e_{12} = X_{10}$ and

$$ X_{10} = R_5 \quad R_4 \quad R_3 \quad R_2 \quad R_1 $$

$$ R_1 = 7 $$ $R_2 = 4$ $R_3 = 5$ $R_4 = 3$ $R_5 = 1$

$$ X_{10} = 13547 $$

PROBLEMS: Convert the following non-decimal numbers to decimal using each of the three methods discussed.

- 1\. 342\<sub\>8\</sub\>
- 2\. 431\<sub\>5\</sub\>
- 3\. 6AC\<sub\>16\</sub\>

ANSWERS:

- 1\. 226
- 2\. 116
- 3\. 1708

### DECIMAL TO NON-DECIMAL

To convert a number from decimal to nondecimal the process of repeated division is used and the remainders indicate the nondecimal number. The divisor is the nondecimal base expressed in base ten and the division process is in base ten.

EXAMPLE: Convert 319 to octal; that is, if

319 = $$ X_8 $$ , then $X_8$ = ?

|                    |                                 |
|--------------------|---------------------------------|
| SOLUTION:          | Base eight expressed in decimal |
| is 8, therefore, v | rite                            |

\$\$ \begin{array}{r} \$\$

$$ \frac{2\sqrt{9}}{8} $$ $$ R_2 = 1 = 1_2 $$

$$ \frac{8/39}{82} = 7 = 78 $$

\$\$ 2/4 \over 4 \\ R_3 = 0 = 0_2 \$\$

$$ \frac{8/4}{0} = \frac{8}{R_3} = 4 = 48 $$

$$ \frac{2\sqrt{2}}{2} $$ $$ 2 = 0 = 0 $$

Now, if

$$ 319 = X_8 $$

$$ \frac{2/2}{2} = 0 = 0 $$

$$ x_8 = R_3 R_2 R_1 $$

$\frac{2\sqrt{1}}{0}$ $R_5 = 1 = 1_2$

In this example

$$ R_1 = 7 $$ $R_2 = 7$ $R_3 = 4$

therefore, if $18 = X_2$ and

$$ X_2 = R_5 R_4 R_3 R_2 R_1 $$

$X_8 = 477_8$

$$ R_1 = 0 $$

EXAMPLE: Convert 18 to binary; that is, if

$$ 18 = X_2 $$ , then $X_2 = ?$

$R_2 = 1$ $R_3 = 0$

$$ 18 = X_2 $$ , then $X_2 = 0$

$$ R_4 = 0 $$

SOLUTION: Base two in decimal is 2, therefore, write

$R_5 = 1$

$$ X_2 = 10010_2 $$

Convert 632 to duodecimal. EXAMPLE: That is, if

$$ 632 = X_{12} $$ , then $X_{12} = ?$

SOLUTION: Base twelve expressed in base ten is 12. Write

\$\$ \begin{array}{r} 52 \\ 12/\overline{632} \\ \underline{\phantom{000000000000000000000000000000 \$\$

$$ 0 $$ $$ 12/\overline{4} $$ $$ 0 $$ $$ R_3 = 4 = 4_{12} $$

If

$$ 632 = X_{12} $$

$$ X_{12} = R_3 \quad R_2 \quad R_1 $$

$$ X_{12} = 448_{12} $$

EXAMPLE: Convert 128 to duodecimal. SOLUTION: Write

10 $12/\overline{128}$ $\overline{R_1 = 8 = 8_{12}}$

\$\$ 0 \\ 12/\overline{10} \\ 00 \\ \overline{R_2 = 10 = t\_{12}} \$\$

$$ 128 = t8_{12} $$

The format for the repeated division process may be simplified in cases where the actual division is simple. This is shown in the following example.

**EXAMPLE:** Convert 18 to binary.

SOLUTION: Carry out the repeated division indicating the remainder to the right of the division; that is,

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<th>2/10</th>
<th>Remainder</th>
</tr>
&#10;<tr>
<th>2/18<br />
2/9</th>
<td>0</td>
</tr>
<tr>
<th>2/4</th>
<td>0</td>
</tr>
<tr>
<th>$\frac{2/1}{0}$</th>
<td>1</td>
</tr>
</tbody>
</table>

Now read the remainder from the bottom to the top to find the binary equivalent of the decimal number. In this case the binary number is 10010\<sub\>2\</sub\>.

PROBLEMS: Convert the following decimal numbers to the base indicated.

- 1\. 27 to base two.
- 2\. 123 to base five.
- 3\. 467 to base twelve.
- 4\. 996 to base sixteen.

<!-- -->

- 1\. 110112
- 2\. 4435
- 3\. 32e\<sub\>12\</sub\>
- 4\. 3E4\<sub\>16\</sub\>

### NON-DECIMAL TO NON-DECIMAL

We will consider three approaches to the non-decimal to non-decimal conversions. One method will be through base ten and the other two methods will be direct.

When going through base ten, the polynomial form is used along with repeated division.

EXAMPLE: Convert 21435 to base eight. SOLUTION: Convert 21435 to base ten by writing this number in polynomial form. That is.

$$ 2143_5 = 2(5)^3 + 1(5)^2 + 4(5)^1 + 3(5)^0 $$ $$ = 2(125) + 1(25) + 4(5) + 3(1) $$ $$ = 250 + 25 + 20 + 3 $$ $$ = 298 $$

We now convert 298 from base ten to base eight by repeated division. That is, write

$$ \begin{array}{ccc}
    8 / \underline{298} \\
    8 / \underline{37} & 2 \\
    8 / \underline{4} & 5 \\
    0 & 4 \\
  \end{array} $$

$$ 2143_5 = 452_8 $$

EXAMPLE: Convert $10110_2$ to base twelve. SOLUTION: Write (polynomial form)

$$ 10110_2 = 1(2)^4 + 0(2)^3 + 1(2)^2 + 1(2)^1 + 0(2)^0 $$ $$ = 16 + 0 + 4 + 2 + 0 $$ $$ = 22 $$

Then (repeated division),

\$\$ \begin{array}{ccc \$\$

$$ 10110_2 = 1t_{12} $$

EXAMPLE: Convert 3C7\<sub\>16\</sub\> to base five. SOLUTION: Write (polynomial form)

$$ 3C7_{16} = 3(16)^2 + C(16)^1 + 7(16)^0 $$  
= $768 + 192 + 7$  
= $967$

Then (repeated division),

### Remainder

|                    |     |
|--------------------|-----|
| 5/ <u>967</u>      |     |
| $5\overline{/193}$ | 2   |
| 5/38               | 3   |
| 5/7                | 3   |
| $5\overline{/1}$   | 2   |
| 0                  | 1   |

$$ 3C7_{16} = 12332_5 $$

The second method of converting a nondecimal number to a non-decimal number is by division. The division is carried out by dividing by the base wanted, performing the calculation in the base given.

EXAMPLE: Convert $2143_5$ to base eight. SOLUTION: The base given is five and the base wanted is eight. Therefore, express eight in base five, obtaining $13_5$ . We carry out the division by $13_5$ in base five as follows:

\$4 \\ 13/\overline{122} \\ \underline{112} \\ \overline{R_2 = 10_5 = 5_8}\$

\$\$ 0 \\ 13/4 \\ 0 \\ R_3 = 4_5 = 4_8 \$\$

$$ X_8 = R_3 \quad R_2 \quad R_1 $$

$$ 2143_5 = X_8 $$ $$ = R_3 R_2 R_1 $$ $$ = 452_8 $$

EXAMPLE: Convert $7e6_{12}$ to base five. SOLUTION: The base given is twelve and the base wanted is five. Therefore, five in base twelve is $5_{12}$ . The division is carried out in base twelve. Write

\$\$ \begin{array}{r} 171 \\ 5/7e6 \\ \$\$

$$ \begin{array}{r}
      39 \\
      5/171 \\
      \hline
      13 \\
      \hline
      41 \\
      39 \\
      \hline
      R_2 = 4_{12} = 4_5
  \end{array} $$

$$ \begin{array}{r}
    9 \\
    5/\overline{39} \\
    \hline
    39 \\
    \hline
    R_3 = 0_{12} = 0_5
  \end{array} $$

$$ \begin{array}{r}
    1 \\
    5/9 \\
    \hline
    8_4 = 4_{12} = 4_5
  \end{array} $$

\$\$ 0 \\ 5/\bar{1} \\ 0 \\ \bar{R}\_4 = 1\_{12} = 1_5 \$\$

$$ 7e6_{12} = 14041_5 $$

PROBLEMS: Convert the following without going through base ten.

- 1\. $342_5$ to base two.
- 2\. $t73_{12}$ to base eight.
- 3\. $A62_{16}$ to base five.

<!-- -->

- 1\. 1100001\<sub\>2\</sub\>
- 2\. 27678
- **3.** 41113\<sub\>5\</sub\>

The last method we will discuss is called the explosion method. It consists of the following rules:

- 1\. Perform all arithmetic operations in the desired base.
- 2\. Express the base of the original number in terms of the base of the desired number.
- 3\. Multiply the number obtained in step 2 by the leftmost digit and add the product to the next digit on the right of the original number.

(NOTE: It may be necessary to convert each digit of the original number to an expression conforming to the desired base.)

4\. Repeat step 3 as many times as there are digits. The final sum is the answer.

EXAMPLE: Convert 2143\<sub\>5\</sub\> to base eight. SOLUTION: Write five in base eight = $5_8$ (Rule 2) \$\begin{pmatrix} 2_8 & 1_8 & 4_8 & 3_8 \\ & & & & & \\ & & & & & \\ & &\$

$$ 2143_5 = 452_8 $$

EXAMPLE: Convert 4528 to base five. SOLUTION: Eight expressed in base five is

$13_5$ . 452 expressed in base five, digit by digit, is 4 10 2. Then,

\$\$ \begin{array}{ccc \$\$

$$ 452_8 = 2143_5 $$

EXAMPLE: Convert t62\<sub\>12\</sub\> to base five. SOLUTION: Twelve expressed in base five is 22\<sub\>5\</sub\>. t62 expressed in base five, digit by digit, is 20 11 2. Then,

\$\$ \begin{array}{ccc \$\$

$$ t62_{12} = 22024_5 $$

PROBLEMS: Convert the following to the base indicated.

- 1\. 32\<sub\>5\</sub\> to base two.
- 2\. 3478 to base twelve.
- 3\. te3\<sub\>12\</sub\> to base five.

<!-- -->

- 1\. 10001\<sub\>2\</sub\>
- 2\. 173\<sub\>12\</sub\>
- 3\. 22300\<sub\>5\</sub\>

### SPECIAL CASES OF CONVERSIONS

Changing from base two to base eight is accomplished rather easily because eight is a power of two. That is, 8 equals $2^3$ . We need only group our base two number in groups of three digits (the power of the original which gives the new base) and use each group of three digits as a single place value of base eight.

EXAMPLE: Convert $1011001_2$ to base eight. SOLUTION: Group $1011001_2$ in groups of three starting at the right. That is,

then write each group of three digits in base eight.

Verification may be made by writing

$$ 1011001_2 = 89 $$

$$ 131_8 = 89 $$

$$ 1011001_2 = 131_8 $$

EXAMPLE: Convert $1001101_2$ to base sixteen.

SOLUTION: Sixteen is the fourth power of two so we use groups of four digits. Write

Then write each group of digits in base sixteen.

EXAMPLE: Convert $11011011111_2$ to base sixteen.

0110 1101 1111 $$ _2 $$ = 6 D F $_{16}$

To reverse this process, that is, to convert from base eight to base two, we use three digits in base two to express each digit in base eight. This is because two is the third root of eight.

EXAMPLE: Convert 1328 to base two.

Then write each base eight digit in base two using three digits. That is,

EXAMPLE: Convert 6A7\<sub\>16\</sub\> to base two. SOLUTION: Two is the fourth root of sixteen; therefore, we express each base sixteen digit in base two using four digits. That is,

\$\$ \begin{array}{ccc \$\$

This process may be used when one base is a power or root of the other base.

PROBLEMS: Convert the following to the base indicated.

- 1\. $11011101_2$ to base eight.
- 2\. $4762_8$ to base two.
- 3\. 9B7\<sub\>16\</sub\> to base two.
- 4\. $111110111_2$ to base sixteen.

<!-- -->

- 1\. 335\<sub\>8\</sub\>
- 2\. 100111110010\<sub\>2\</sub\>
- 3\. 100110110111\<sub\>2\</sub\>
- 4\. 1F7\<sub\>16\</sub\>

### DECIMAL TO BINARY CODED DECIMAL

Although the Binary Coded Decimal (BCD) is not truly a number system, we will discuss this code because it is computer related as some of the bases are.

This code, sometimes called the 8421 code, makes use of groups of binary symbols to represent a decimal number. In the decimal system there are only ten symbols; therefore, only ten groups of binary bits (symbols) must be remembered. Each decimal digit is represented by a group of four binary bits. The ten groups to remember are as follows:

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<th>Decimal<br />
Symbol</th>
<th>Binary Coded Decimal (BCD)</th>
</tr>
&#10;<tr>
<td>0</td>
<td>0000</td>
</tr>
<tr>
<td>1</td>
<td>0001</td>
</tr>
<tr>
<td>2</td>
<td>0010</td>
</tr>
<tr>
<td>3</td>
<td>0011</td>
</tr>
<tr>
<td>4</td>
<td>0100</td>
</tr>
<tr>
<td>5</td>
<td>0101</td>
</tr>
<tr>
<td>6</td>
<td>0110</td>
</tr>
<tr>
<td>7</td>
<td>0111</td>
</tr>
<tr>
<td>8</td>
<td>1000</td>
</tr>
<tr>
<td>9</td>
<td>1001</td>
</tr>
</tbody>
</table>

To express a decimal number as a BCD we use a binary group for each decimal symbol we have; that is,

Notice that for every decimal digit we must have one group of binary bits. Thus,

The separation of the BCD groups is shown for ease of reading and does not necessarily need to be written as shown. The number 381 could be written as 001110000001. One advantage of the BCD over true binary is ease of determining the decimal value. This is shown as follows:

The number 934 in true binary is $1110100110_2$ . This in polynomial form is

$$ 1(2)^{9} + 1(2)^{8} + 1(2)^{7} + 0(2)^{6} + 1(2)^{5} + 0(2)^{4} $$ $$ + 0(2)^{3} + 1(2)^{2} + 1(2)^{1} + 0(2)^{0} $$ $$ = 512 + 256 + 128 + 0 + 32 + 0 + 0 + 4 + 2 + 0 $$ $$ = 934 $$

In order to change a decimal to BCD we need only write one group of binary bits to represent each decimal digit; that is,

Decimal 7203 is

To convert a BCD to decimal we group the binary bits in groups of four, from the right, and then write the decimal digit represented by each group. Thus,

|           |                  |      |      |      |     |     |
|-----------|------------------|------|------|------|-----|-----|
| BCD       | 0100100110011000 |      |      |      |     |     |
| = BCD     | 0100             | 1001 | 1001 | 1000 |     |     |
| = Decimal | 4                | 9    | 9    | 8    |     |     |
| = 4998    |                  |      |      |      |     |     |

The ease of converting from decimal to BCD and from BCD back to decimal should be apparent from the following problems.

PROBLEMS: Convert the following decimal numbers to BCD.

- 1\. 6
- 2\. 31
- 3\. 764
- 4\. 3098

ANSWERS:

- 1\. 0110
- 2\. 0011 0001 or 00110001

<!-- -->

- 3\. 0111 0110 0100 or 011101100100
- 4\. 0011 0000 1001 1000 or 0011000010011000

PROBLEMS: Convert the following BCD's to decimals.

- 1\. 0010
- 2\. 10011000
- 3\. 011000110111
- 4\. 0101000001111000

<!-- -->

- 1\. 2
- 2\. 98
- 3, 637
- 4\. 5078

The comparative ease of conversion in BCD is related to the difficulty of conversion in true binary by the following problems.

PROBLEMS: Convert as follows:

- 1\. 438 to binary
- 2\. $100101101_2$ to decimal

<!-- -->

- 1\. 1101101102
- 2\. 301

One serious disadvantage of the BCD is that this code cannot provide a "decimal" carry. The following examples are given to show this.

EXAMPLE: Add the following:

Decimal BCD \$\$ 5 = 0101 \\ + 3 = + 0011 \\ 8 = 1000 \$\$

Notice that we did not have a carry in the decimal addition and the answer in BCD is equal to the answer in decimal. The BCD is in correct notation and does exist.

EXAMPLE: Add the following:

Decimal BCD  
$$ 8 = 1000 $$  
$+5 = +0101$  
$13 = 1101$

Notice that the BCD symbol is the true binary representation of 13 but 1101 does not exist in BCD. The correct BCD answer for 13 is 0001 0011. When a carry is made in decimal the BCD system cannot indicate the correct answer in BCD form.

### EXCESS THREE CODE

The excess three code is used to eliminate the inability of the decimal carry. It is really a modification of the BCD so that a carry can be made.

To change a BCD symbol to excess three add three to the BCD; that is,

The excess three number 1011 is 8 in decimal. The following shows the correspondence between decimal, BCD, and excess three code.

|         |                   |              |
|---------|-------------------|--------------|
| Decimal | $\underline{BCD}$ | Excess Three |
| 0       | 0000              | 0011         |
| 1       | 0001              | 0100         |
| 2       | 0010              | 0101         |
| 3       | 0011              | 0110         |
| 4       | 0100              | 0111         |
| 5       | 0101              | 1000         |
| 6       | 0110              | 1001         |
| 7       | 0111              | 1010         |
| 8       | 1000              | 1011         |
| 9       | 1001              | 1100         |

As previously stated, the excess three code will provide the capability of the decimal carry. The following is given for explanation.

EXAMPLE: Add 6 and 3 in excess three. SOLUTION: Write

### Decimal

\$\$ 6 = 0011 \quad 0011 \quad 1001 \\ + 3 = 0011 \quad 0011 \quad 0110 \$\$

Notice that in the right-hand groups the six and three are given. In the other groups a zero (0011) is indicated.

Our answer is in excess six; therefore, we must subtract three from each group in order to return our answer to excess three; that is,

When a carry is developed in any group, the following procedure is used.

EXAMPLE: Add 9 and 3 in excess three. SOLUTION: Write

|         |      |      |        |                |
|---------|------|------|--------|----------------|
| Decimal |      |      | cess 1 |                |
| 9       | 0011 | 0011 | 1100   | (excess three) |
| \+ 3    | 0011 | 0011 | 0110   | (excess three) |
| 12      | 0110 | 0111 | 0010   | (excess six)   |

NOTE: Since the right-hand group created a carry, as shown, three must be ADDED instead of subtracted in order to place this group into excess three. The other groups follow the previous example; that is,

|         |       |       |                |
|---------|-------|-------|----------------|
| 0110    | 0111  | 0010  | (excess six)   |
| \- 0011 | -0011 | +0011 |                |
| 0011    | 0100  | 0101  | (excess three) |
| 0       | 1     | 2     | decimal        |

PROBLEMS: Add the following in excess three.

- 1\. 5 and 3.
- 2\. 9 and 8.
- 3\. 22 and 56.
- 4\. 58 and 77.

<!-- -->

- 1\. 0011 0011 1011
- 2\. 0011 0100 1010
- 3\. 0011 1010 1011
- 4\. 0100 0110 1000

A further advantage of the excess three code is the ease with which the nines complement of a number indicated in excess three may be found. That is, the nines complement of seven, indicated in excess three as 1010, is found by inverting each digit in 1010 to read 0101. This 0101, in excess three represents decimal two which is the nines complement of seven.

The following shows the nines complement of the decimal digits.

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<tbody>
<tr>
<th>Decimal</th>
<th>Excess<br />
Three</th>
<th>Excess Three Nines Complement</th>
<th></th>
</tr>
&#10;<tr>
<td>0</td>
<td>0011</td>
<td>1100</td>
<td>9</td>
</tr>
<tr>
<td>1</td>
<td>0100</td>
<td>1011</td>
<td>8</td>
</tr>
<tr>
<td>2</td>
<td>0101</td>
<td>1010</td>
<td>7</td>
</tr>
<tr>
<td>3</td>
<td>0110</td>
<td>1001</td>
<td>6</td>
</tr>
<tr>
<td>4</td>
<td>0111</td>
<td>1000</td>
<td>5</td>
</tr>
<tr>
<td>5</td>
<td>1000</td>
<td>0111</td>
<td>4</td>
</tr>
<tr>
<td>6</td>
<td>1001</td>
<td>0110</td>
<td>3</td>
</tr>
<tr>
<td>7</td>
<td>1010</td>
<td>0101</td>
<td>2</td>
</tr>
<tr>
<td>8</td>
<td>1011</td>
<td>0100</td>
<td>1</td>
</tr>
<tr>
<td>9</td>
<td>1100</td>
<td>0011</td>
<td>0</td>
</tr>
</tbody>
</table>

# CHAPTER 6 — SETS AND SUBSETS

Since sets, subsets, and Boolean algebra satisfy the same laws (that is, have similar properties), we will discuss sets and subsets as a means of introducing Boolean algebra. It should be understood, though, that sets and subsets are related to all other branches of mathematics.

### SETS

The meaning of a set is any well-defined collection, group, list, or class of objects which possess (or do not possess) some common property whereby we can determine membership in that set. The object or element may take any form such as articles, people, conditions, or numbers. Membership is the fundamental relation of set theory.

### NOTATION

When appropriate we will use capital letters to designate sets and lower case letters to indicate elements of a set. Generally, sets are designated by the following:

- 1\. Description.
- 2\. Tabulation.
- 3\. Capital letters.
- Set builder notation.
- 5\. Combinations of the above.

Examples of each form of notation, in order, are as follows:

- 1\. "the set of odd prime numbers less than ten."
  - 2\. $\{7, 3, 5\}$ or $\{0, 2, 4, 6, \cdots\}$

  <!-- -->

  - 

  <!-- -->

  - 3\. A, B, C, ... 4. $\{x \mid x \text{ is a natural number}\}$ or $\{x \mid x = N\}$ 5. $A = \{x \mid x^2 = 4\}$

  <!-- -->

  - 

In item 4 we let \| mean "such that" and x represents any element of the set. Also, the x to the left of \| is a variable and the defining property which is required to belong to the set is to the right of \|.

Item 5 is read as "A is the set of numbers x such that x square equals four."

Examples of sets and their designations are as follows:

- 1\. The numbers 3, 5, 7, and 11. $\{3, 5, 7, 11\}$
- 2\. The letters of the alphabet between c and i.

$\{d, e, f, g, h\}$

- 3\. Members of the Navy. $\{x \mid x \text{ is a member of the Navy}\}$
- 4\. Solutions of the equation $x^2 + 3x  4 = 0$ .

$\{x \mid x^2 + 3x - 4 = 0\}$ If set A contains x as one of its elements, we indicate this membership by writing

### $x \in A$

and if set A does not contain x, we write x ∉A

That is, if

$$ A = \{2, 4, 6, 8, \cdots\} $$

$2 \in A$ , $3 \notin A$ , $13 \notin A$ , $12 \in A$ , etc.

### FINITE AND INFINITE SETS

We define a finite set as one in which its elements or members could be counted; that is, the counting process or enumeration of its elements would at some time come to an end. This count is called the cardinal number of the set. An infinite set is one which is not finite.

The following list of examples illustrates the distinction between finite and infinite sets:

- 1\. If A is the set of days in the month of December, then set A is finite.
- 2\. If set $B = \{1, 3, 5, 7, \cdots\}$ , then set B is infinite.

3\. If set $C = \{x \mid x \text{ is a grain of sand on the earth}\}$ , then set C is finite. (The counting process would be difficult but would come to an end.)

4\. If set $D = \{x | x \text{ is an animal on the earth} \}$ , then set D is finite.

### EQUALITY OF SETS

Sets A and B are said to be equal if and only if every element of A is an element of B and every element of B is an element of A. In this case we write

$$ A = B $$

If

$$ A = \{2, 3, 4, 5\} $$

$$ B = \{5, 3, 4, 2\} $$

$$ A = B $$

Notice that each of the elements 2, 3, 4, and 5 in A is in B and each of the elements in B is in A although the order of elements is different. The arrangement of elements does not change the set. Also, the set does not change if some elements are repeated.

$A = \{3, 9, 9, 7\}$

$$ B = \{3, 3, 9, 7\} $$

$$ A = B $$

In some cases the equality of sets is not obvious, as shown in the following:

$$ A = \{x \mid x^2 - 5x = -6\} $$

$$ B = \{2, 3\} $$

$$ C = \{x \mid 1 < x < 4, x \text{ an integer}\} $$

$$ A = B = C $$

### NULL SET

We define the null set as a set which has no members or elements. This is a set which is void or empty. We denote this set by the symbol $\emptyset$ or $\{\}$ . Notice that $\emptyset$ is not the same as 0; that is, 0 is not a set but $\emptyset$ is. Also, $\emptyset$ is not the same as $\{0\}$ because $\emptyset$ is the null set and $\{0\}$ is a set with the one element 0. The empty or null set may also be defined by a statement which prohibits any element from being a member of the set; that is, the set exists but has no members.

This is similar to regarding zero as a number; that is, the natural numbers are 1, 2, 3, ... and are used for counting, and zero is not a counting number but it is used to indicate that there is nothing to count.

There is only one empty or null set because two sets are equal if they consist of the same elements, and since the empty sets have no members they are equal.

Tf

$$ A = \{x \mid x \text{ is a 300-year-old man on earth}\} $$

then, as far as we know, A is the null set.

$$ B = \{x \mid x^2 = 9, x \text{ is even}\} $$

B = the null set or

$$ B = \emptyset \text{ or } \{\} $$

- 1\. Use set notation to rewrite the following statements:
  - a\. x does not belong to C.

  <!-- -->

  - b\. k is a member of B.

<!-- -->

- 2\. Write the following, using set-builder notation.
  - a\. $B = \{2, 4, 6, 8, \cdots\}$ .

  <!-- -->

  - b\. C is the set of men in the Navy

  <!-- -->

  - 3\. Indicate which sets are finite.
    - a\. The days of the week.

    <!-- -->

    - b\. $\{x \mid x \text{ is an odd integer}\}.$

    <!-- -->

    - c\. $\{3, 6, 9, \cdots\}$ .

  <!-- -->

  - 4\. Which pairs of sets are equal?
    - a\. $\{1, 2, 3\}$ and $\{2, 1, 3, 2\}$ b. $\{k, 1, x\}$ and $\{x, k, n, 1\}$

  <!-- -->

  - 
- 5\. Which of the following describe the null set?
  - a\. $C = \{x \mid x + 6 = 6\}.$
- b\. $B = \{x | x \text{ is a positive integer less} \}$ than one}.

<!-- -->

- 1\. a. x ∉ C b. k ∈ B
- 2\. a. $B = \{x | x \text{ is even}\}$
  - b\. $C = \{x \mid x \text{ is a man in the Navy}\}$
- 3\. a. finite
  - b, infinite

  <!-- -->

  - c\. infinite
- 4\. a. equal
  - b\. unequal
- 5\. a. not the null set
  - b\. the null set

### SUBSETS

We say that set B is a subset of set A if and only if every element of set B is an element of set A.

If we have the situation where

$$ A = \{1, 2, 3\} $$

$$ B = \{1, 2\} $$

then B is a subset of A and we write

$$ B \subset A $$

Notice that every element of B is an element of A; that is,

$$ x \in B \rightarrow x \in A $$

where the symbol - means "implies" or if the first $(x \in B)$ is true then the second $(x \in A)$ is true. Also, it should be noted that the null set is a subset of every set.

If

$D = \{x | x \text{ is an odd integer} \}$

$$ E = \{1, 3, 5, 7\} $$

$\mathbf{E} \subset \mathbf{D}$

### PROPER SUBSET

If we have two sets such that

$$ F = G $$

we may write

$$ \mathbf{F}\subseteq\mathbf{G} $$

$$ G \subset F $$

and we say F is a subset of G and G is a subset of F.

If we write

$$ K = K $$

we say K is a subset of itself.

Since there is a distinction between these subsets and the subsets previously mentioned, we may call the previous subsets "proper subsets"; that is, B is a proper subset of A if B is a subset of A and at the same time B is not equal to A.

When we have

$$ C = \{3, 4, 5\} $$

$$ D = \{3, 4, 5\} $$

then C is a subset of D and we properly write

$$ C \subseteq D $$

which indicates that C is also equal to D,

Although this distinction is made in some studies of sets and subsets, we will not make any distinction in the following discussions.

### COMPARABILITY

If we have two sets where A is a subset of B or B is a subset of A, then we say sets A and B are comparable; that is, if

$$ A \subset B $$

or

$$ B \subset A $$

then A and B are comparable.

For two sets to be noncomparable we must have the relations

where the symbol ⊄ means "is not a subset of."

If

$$ C = \{3, 5, 6\} $$

$$ D = \{5, 6\} $$

then C and D are comparable. This is because

$$ D \subset C $$

If

$$ E = \{7, 8, 9\} $$

$$ \mathbf{F} = \{8, 9, 10\} $$

then E and F are noncomparable. This is because there is an element in E not in F and there is an element in F not in E. This is written

$$ 7 \in E $$ and $7 \notin F$

10 $$ \not\in $$ E and 10 $\in$ F

### UNIVERSAL SET

When we investigate sets whose elements are natural numbers, we say the natural numbers comprise the universal set. Generally, we say the universe is the set of natural numbers. We denote the universal set by the letter U.

If we are discussing sets of the letters of our alphabet, we call the alphabet the universe.

If we are talking about humans, then the universal set consists of all people on earth.

### POWER SET

If we have a set A such that

$$ A = \{1, 2, 4\} $$

and we list each subset of A; that is,

$$ \{1\} $$ , $\{2\}$ , $\{4\}$ , $\{1, 2\}$ , $\{1, 4\}$ , $\{2, 4\}$ , $\{1, 2, 4\}$ , $\{\}$

we call this family of sets the power set of A. The power set of any set S is the family of all subsets of S. This is denoted by

$$ 2^{S} $$

This designation is used because the number of subsets of any finite set of n elements is $2^n$ . If we have the set B such that

$$ B = \{8, 9, 10\} $$

then, the power set of B; that is,

$2^{\mathrm{B}}$

has

$$ 2^n = 2^3 $$

subsets.

or

The power set is shown as follows:

If

$$ B = \{8, 9, 10\} $$

$$ 2^{B} = \left\{ B, \{8, 9\}, \{8, 10\}, \{9, 10\}, \{8\}, \{9\}, \{10\}, \emptyset \right\} $$

[Figure, page 122]

### DISJOINT SETS

When we find two sets that have no elements in common, we say these sets are disjoint.

If

$$ A = \{1, 2, 3\} $$

$$ B = \{4, 5, 6\} $$

then A and B are disjoint.

If

$$ C = \{a, b, c\} $$

$$ D = \{c, d, e\} $$

then C and D are not disjoint because

$$ c \in C $$ and $c \in D$

[Figure, page 122]

### If we have two disjoint sets, we draw

### VENN-EULER DIAGRAMS

The use of Venn-Euler diagrams, or simply Venn diagrams, is not an acceptable "proof" of the relationships among sets. Nevertheless we will use these diagrams for our intuitive approach to these relationships. We will use a circle to denote a set and a rectangle to indicate the universe. If we have two sets such that

$$ A = \{1, 2, 3\} $$

$$ B = \{2, 3\} $$

then we may show that

$$ B \subset A $$

D (

If the sets are not disjoint, we draw

[Figure, page 122]

$\mathbf{E} = \{1, 2\}$

$$ F = \{2, 3\} $$

by drawing then we show their relationship by indicating that

[Figure, page 123]

$1 \in E$ , $1 \notin F$ $2 \in E$ , $2 \in F$ $3 \notin E$ , $3 \in F$

- 1\. If set $A = \{2, 3, 7, 9\}$ , then how many subsets does A contain?
- 2\. If set $B = \{x | x \text{ is an integer between 5 and 8} \}$ , then how many subsets does B contain? Write the power set.
- 3\. Indicate whether the following pairs of sets are comparable or not.

a\. $A = \{5, 6, 9\}$ and $B = \{9, 10, 11\}$ b. $C = \{x \mid x \text{ is even}\}$ and $D = \{x \mid x^2 + 5x = -6\}$ c. $E = \{x \mid x \text{ is odd}\}$ and $\emptyset$

4\. If

$$ \begin{array}{ll} A &=& \left\{1\right\} \\ B &=& \left\{1,\;2\right\} \\ C &=& \left\{2,\;3,\;4\right\} \\ D &=& \left\{3,\;4\right\} \end{array} $$

$$ E = \{1, 3, 4\} $$

then indicate whether the following are true or false.

a\. $D \subset C$ b. $A \neq E$

c\. $A \not\subset D$ d. $A \subseteq C$ e. $D \not\subset E$ f. $B \subseteq E$

5\. Make a Venn diagram of the following relationships.

a\. $C \subseteq B$ , $B \subseteq A$

b\. $C \subseteq B$ , $D \subseteq B$ , $B \subseteq A$ , and C and D are disjoint.

c\. $A = \{1, 2, 3\}, B = \{2, 4\}$ d. $A = \{1, 2, 3, 4\}, B = \{4\},$ $C = \{3, 4, 5\}$

1\. 2\<sup\>4\</sup\> or 16

2\. $2^2$ or 4; {B, {6}, {7}, $\emptyset$ }

3\. a. not comparable b. not comparable c. comparable

4\. a. true b. true c. true d. false e. false f. false

5\. a.

[Figure, page 123]

b\.

[Figure, page 123]

c\.

[Figure, page 123]

d\.

[Figure, page 124]

### OPERATIONS

When operating with arithmetic, the process of adding a pair of numbers A and B produces a number A + B called the sum. Subtraction of B from A produces a number A - B called the difference and multiplication of A and B produces AB called the product. In this chapter we will discuss operations of sets which are somewhat similar to the arithmetic operations of addition, subtraction, and multiplication. The set operations are union, intersection, and difference. Complements will also be discussed.

The operations of sets will be discussed in relation to Venn diagrams which is a "show" rather than a "prove" type approach. The laws of sets will be discussed later in the chapter.

### UNION

We say that the union of two sets A and B is the set of all elements which belong to A or B or to both A and B. We indicate the union of A and B by writing $A \cup B$ . To show this union by a Venn diagram we draw diagram (1)

[Figure, page 124]

where the circles show the sets A and B and the rectangle indicates the universe U. We shaded set A with positive slope lines and shaded set B with negative slope lines. Any part of the universe which is shaded is "A union B" or A $\cup$ B; that is,

$$ A \cup B = \{x \mid x \in A \quad \text{or} \quad x \in B\} $$

An example using numerals to show the union of two sets A and B is as follows:

Τf

$$ A = \{1, 2, 3, 4\} $$

$$ B = \{3, 4, 5, 6\} $$

$$ A \cup B = \{1, 2, 3, 4, 5, 6\} $$

To show this union by Venn diagram, we draw diagram (2)

[Figure, page 124]

From the previous discussion it should be apparent that

$$ A \cup B = B \cup A $$

In a later discussion we will relate the union of A and B to A + B.

Let A = $$ \{1, 2, 3, 4, 5\} $$ , B = $\{2, 4, 6, 8\}$ , and C = $\{3, 5, 6\}$

Find

- 1\. A∪ B
- 2\. A∪ C
- 3\. B∪ C
- 4\. A∪ A
- 5\. (A ∪ B) ∪ C

<!-- -->

- 1\. {1, 2, 3, 4, 5, 6, 8}
- 2\. {1, 2, 3, 4, 5, 6}
- 3\. $\{2, 3, 4, 5, 6, 8\}$
- 4\. {1, 2, 3, 4, 5}
- 5\. $\{1, 2, 3, 4, 5, 6, 8\}$

### INTERSECTION

We say that the intersection of two sets A and B is the set of all elements which belong to A and B by writing $A \cap B$ ; that is, $A \cap B = \{x \mid x \in A, x \in B\}$ . To show this intersection by a Venn diagram we draw (3)

[Figure, page 125]

A and B have been shaded as before and the intersection of A and B, that is, $A \cap B$ or the area shaded by cross-hatch.

An example using numerals to show the intersection of two sets A and B is as follows:

$$ A = \{1, 2, 3, 4\} $$

$$ B = \{3, 4, 5, 6\} $$

$$ A \cap B = \{3, 4\} $$

To show this intersection by Venn diagram we draw (4)

[Figure, page 125]

Again, it should be apparent that

$$ A \cap B = B \cap A $$

In a later discussion we will relate the intersection of A and B to $A \cdot B$ .

Let A = $$ \{1, 3, 5\} $$ , B = $\{1, 2, 3, 4\}$ , and C = $\{3, 4, 5, 6, 7\}$

- 1\. $A \cap B$
- 2\. $A \cap C$
- 3\. B ∩ C
- 4\. A ∩ A
- 5\. (A ∩ B) ∩ C

<!-- -->

- 1\. {1, 3}
- $2. \{3, 5\}$
- 3\. {3, 4}
- 4\. {1, 3, 5}
- **5.** { **3** }

### DIFFERENCE

We say that the difference of two sets A and B is the set of elements which belong to A but do not belong to B. We indicate this by writing A - B; that is, A - B = $\{x \mid x \in A, x \notin B\}$ . To show this difference by a Venn diagram we draw (5)

[Figure, page 125]

A minus B is the area which contains the positive slope shading only.

An example using numerals is as follows:

$$ A = \{1, 2, 3, 4\} $$

$$ B = \{3, 4, 5, 6\} $$

$$ A - B = \{1, 2\} $$

This is shown in Venn diagram form by drawing (6)

[Figure, page 126]

Let $A = \{1, 3, 5\}, B = \{2, 4, 5\}, and C = \{3, 5\}$ Find

- 1\. A B
- 2\. A C
- 3\. B C
- 4\. B A
- 5\. A A

<!-- -->

- 1\. $\{1, 3\}$
- 2\. {1}
- $3. \{2, 4\}$
- $4. \{2, 4\}$
- 5\. {} or Ø

### COMPLEMENT

We say that the complement of a set A is the set of all elements within the universe which do not belong to A. This is comparable to the universe U minus the set A. We indicate the complement of A by writing $\overline{A}$ ; that is, $\overline{A} = \{x \mid x \in U, x \notin A\}$ . Shown in Venn diagram form this is (7)

[Figure, page 126]

The area which is not shaded is the complement of A; that is, $\overline{A}$ .

An example using numerals to show the complement of A is as follows:

If

$$ A = \{1, 2, 3, 4\} $$ and $B = \{3, 4, 5, 6\}$

$$ \overline{A} = \{5, 6, 7, 8, \cdots\} $$

where we assume the universe U to be the set of natural numbers $1, 2, 3, \cdots$ .

Shown in Venn diagram this is (8)

[Figure, page 126]

where the shaded area is the complement of A. If we now use the previous information given, we find that the union of A and its complement A is

$$ A \cup \widetilde{A} = U $$

Also, the intersection of \${\bf A}\$ and its complement \${\bf A}\$ is

$$ A \cap \overline{A} = \emptyset $$

and the complement of the universal set U is the empty set $\emptyset$ ; that is,

$\overline{U} = \emptyset$

$$ \vec{q} = \mathbf{U} $$

### PROBLEMS:

Let A = $\{2,3,4\}$ , B = $\{2,4,6\}$ , C = $\{4,5,6\}$ , and the universe U = $\{1, 2, 3, \dots, 10\}$ . Find

- 1\. $\overline{A}$
- 2\. B
- 3\. $(\overline{A \cup C})$
- 4\. $(\overline{A \cap B})$
- 5\. (B C)

<!-- -->

- 1\. {1, 5, 6, 7, 8, 9, 10}
- 2\. {1, 3, 5, 7, 8, 9, 10}
- **3.** {1, 7, 8, 9, 10}
- 4\. {1, 3, 5, 6, 7, 8, 9, 10}
- 5\. {1, 3, 4, 5, 6, 7, 8, 9, 10}

### LAWS OF ALGEBRA OF SETS

We will discuss the relations that exist between sets and the operations of union, intersection, and complements. These operations satisfy various laws or identities which are called the algebra of sets.

We will use an intuitive approach to understanding these laws and in most cases will show the laws by use of Venn diagrams.

### IDEMPOTENT LAWS

The relations $A \cup A = A$ and $A \cap A = A$ are the idempotent identities. Since the union of two sets A and B is $\{x \mid x \in A \text{ or } x \in B\}$ , it follows that

$$ A \cup A = A $$

Also, since the intersection of two sets A and B is $\{x \mid x \in A, x \in B\}$ , it follows that

$$ A \cap A = A $$

Venn diagrams to show this are as follows: (We show each A and how it is shaded.)

[Figure, page 127]

[Figure, page 127]

In both cases the cross-hatch is the solution area.

### ASSOCIATIVE LAWS

The relations $(A \cup B) \cup C = A \cup (B \cup C)$ and $(A \cap B) \cap C = A \cap (B \cap C)$ are the associative identities. We show these as follows:

[Figure, page 127]

where the area with any shading is the same in each case.

### Also,

[Figure, page 128]

[Figure, page 128]

(ANB) U (ANC)

where the cross-hatched areas are the same.

### COMMUTATIVE LAWS

The relations $A \cup B = B \cup A$ and $A \cap B = B \cap A$ are the commutative identities. They are shown as follows:

[Figure, page 128]

IDENTITY LAWS

An (BUC)

These laws state that $A \cup \emptyset = A$ , $A \cup U = U$ , $A \cap U = A$ , and $A \cap \emptyset = \emptyset$ . The Venn diagrams for these are shown as follows:

### and

[Figure, page 128]

[Figure, page 128]

[Figure, page 128]

### DISTRIBUTIVE LAWS

$A \cup (B \cap C) = (A \cup B) \cap (A \cup C)$ and $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$ are the distributive identities. They indicate that $\cup$ distributes over $\cap$ and that $\cap$ distributes over $\cup$ . They are shown as follows:

**a** nd

[Figure, page 129]

### COMPLEMENT LAWS

These laws state that $A \cup \overline{A} = U$ , $\overline{A} = A$ , $A \cap \overline{A} = \emptyset$ , and $\overline{U} = \emptyset$ , $\overline{\emptyset} = U$ . These are shown as follows:

[Figure, page 129]

### DE MORGAN'S LAWS

DeMorgan's laws are indicated by $(\overline{A \cup B}) = \overline{A} \cap \overline{B}$ and $(\overline{A \cap B}) = \overline{A} \cup \overline{B}$ . They are shown in Venn diagram form by the following:

[Figure, page 129]

where $(\overline{A} \cup \overline{B})$ is the unshaded area and $\overline{A} \cap \overline{B}$ is the crosshatched area. Also, where $(\overline{A} \cap B)$ is the unshaded area and $\overline{A} \cup \overline{B}$ is the shaded area.

[Figure, page 129]

### PRINCIPLE OF DUALITY

This principle of the theory of sets states that if we interchange the operations of union and intersection and also interchange the universe and null set in any theorem then the new equation is a valid theorem. We may show this by the following:

[Figure, page 129]

Now, the dual of

$$ (B \cup C) \cap A = (B \cap A) \cup (C \cap A) \qquad (1) $$

is

$$ (B \cap C) \cup A = (B \cup A) \cap (C \cup A) \qquad (2) $$

Since we have shown equation (1) to be true, then by the principle of duality equation (2) is true. We may show equation (2) to be true by writing

[Figure, page 130]

The following examples illustrate the use of some of the laws of the algebra of sets to change an expression from one form to another. The particular law used in each step is indicated.

EXAMPLE: Prove that

$$ C \cap (B \cup A) = (C \cap B) \cup (C \cap A) $$ .

Law used

$C \cap (B \cup A) = (C \cap B) \cup (C \cap A)$ distributive

EXAMPLE: Prove that

$$ (A \cup B) \cap (B \cup C) = (A \cap C) \cup B. $$

$(A \cup B) \cap (B \cup C)$

Law used

02011011\. 114110

= $(B \cup A) \cap (B \cup C)$ commutative

$= B \cup (A \cap C)$

distributive

$= (A \cap C) \cup B$

commutative

Associative Laws (A UB) UC

$A \cup A = A$

(A ∩ B) ∩ C

$= A \cup (B \cup C)$

$= A \cap (B \cap C)$

$A \cap A = A$

Commutative Laws

The following is a summary of the laws of the algebra of sets and the principle of duality:

Idempotent Laws

$A \cup B = B \cup A$

$A \cap B = B \cap A$

Distributive Laws

$A \cup (B \cap C)$

$A \cap (B \cup C)$

$= (A \cup B) \cap (A \cup C)$

$= (A \cap B) \cup (A \cap C)$

**Identity Laws**

$A \cup \emptyset = A$

$A \cap U = A$

$A \cup U = U$

$A \cap \emptyset = \emptyset$

Complement Laws

$\mathbf{A} \cup \overline{\mathbf{A}} = \mathbf{U}$

$A \cap \overline{A} = \emptyset$

$\overline{A} = A$

$\overline{U} = \emptyset$ , $\overline{\emptyset} = U$

DeMorgan's Laws

$(\overline{A \cup B}) = \overline{A} \cap \overline{B}$

$\overline{(A \cap B)} = \overline{A} \cup \overline{B}$

Principle of Duality

$(\mathbf{B} \cup \mathbf{C}) \cap \mathbf{A} = (\mathbf{B} \cap \mathbf{A}) \cup (\mathbf{C} \cap \mathbf{A})$

$(\mathbf{B} \cap \mathbf{C}) \cup \mathbf{A} = (\mathbf{B} \cup \mathbf{A}) \cap (\mathbf{C} \cup \mathbf{A})$

EXAMPLE: Prove that

$(A \cap B) \cup (A \cap \overline{B}) = A$ .

Law used

$(A \cap B) \cup (A \cap \overline{B})$

$= A \cap (B \cup \overline{B})$

distributive

$= A \cap U$

complement substitution

= A identity

**EXAMPLE:** Prove that $A \cup (\overline{A} \cap B) = A \cup B$ .

Law used

$A \cup (\overline{A} \cap B)$

= $(A \cup \overline{A}) \cap (A \cup B)$ distributive

$= U \cap (A \cup B)$

complement substitution

$= A \cup B$

identity

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<tbody>
<tr>
<th><strong>EXAMPLE:</strong> Prove that <em>A</em>∪</th>
<th>(<em>A</em> ∩ <em>B</em>) = <em>A</em>.</th>
<th><strong>EXAMPLE:</strong> Prove that (<em>A</em> ∪ <em>U</em>)</th>
<th>) ∩ (<em>A</em> ∩ ∅) = ∅.</th>
</tr>
<tr>
<th>SOLUTION: Write</th>
<th>Law used</th>
<th>SOLUTION: Write</th>
<th>Law used</th>
</tr>
<tr>
<th><strong>A</strong> ∪ (<strong>A</strong> ∩ <strong>B</strong>) = (<strong>A</strong> ∩ <strong>U</strong>) ∪ (<strong>A</strong> ∩ <strong>B</strong>)</th>
<th>identity</th>
<th>(<strong>A</strong> ∪ <strong>U</strong>) ∩ (<strong>A</strong> ∩ ∅) = <strong>U</strong> ∩ (<strong>A</strong> ∩ ∅)</th>
<th>identity<br />
substitution</th>
</tr>
&#10;<tr>
<td>= A ∩ (U ∪ B)</td>
<td>substitution<br />
distributive</td>
<td> = <strong>U</strong> ∩ ∅</td>
<td>identity<br />
substitution</td>
</tr>
<tr>
<td>= A ∩ U</td>
<td>identity</td>
<td>= Ø</td>
<td>identity</td>
</tr>
<tr>
<td></td>
<td>substitution</td>
<td>EXAMPLE: Prove that</td>
<td></td>
</tr>
<tr>
<td>= A</td>
<td>identity</td>
<td>$\overline{A} \cup (\overline{B \cup C}) = (\overline{A \cap B}) \cap (\overline{A})$</td>
<td>. ∩ <strong>C)</strong> .</td>
</tr>
<tr>
<td>EXAMPLE: Prove that A \cap</td>
<td>(<em>A</em> ∪ <em>B</em>) = <em>A</em>.</td>
<td>SOLUTION: Write</td>
<td>Law used</td>
</tr>
<tr>
<td>SOLUTION: Write</td>
<td>Law used</td>
<td>$\overline{A} \cup (\overline{B \cup C}) = \overline{A} \cup (\overline{B} \cap \overline{C})$</td>
<td>DeMorgan</td>
</tr>
<tr>
<td><em>A</em> ∩ (<em>A</em> ∪ <em>B</em>) = (<em>A</em> ∪ ∅) ∩ (<em>A</em> ∪ <em>B</em>)</td>
<td>identity<br />
substitution</td>
<td>$$ = (\overline{A} \cup \overline{B}) \cap (\overline{A} \cup \overline{C}) $$ $$ = (\overline{A} \cap \overline{B}) \cap (\overline{A} \cap \overline{C}) $$</td>
<td>distributive<br />
DeMorgan</td>
</tr>
<tr>
<td> = <em>A</em> ∪ (∅ ∩ <em>B</em>)</td>
<td>distributive</td>
<td>EXAMPLE: Prove that $(\overline{\overline{A}\ \cup}$</td>
<td>$\overline{B}$ ) = A $\cap \overline{B}$ .</td>
</tr>
<tr>
<td>= A ∪ Ø</td>
<td>identity<br />
substitution</td>
<td>SOLUTION: Write $(\overline{\overline{A} \cup B}) = \overline{\overline{A}} \cap \overline{\overline{B}}$</td>
<td>Law used DeMorgan</td>
</tr>
<tr>
<td>= A</td>
<td>identity</td>
<td>$$ = \mathbf{A}  \cap  \mathbf{\overline{B}} $$</td>
<td>complement</td>
</tr>
</tbody>
</table>

# CHAPTER 7 — BOOLEAN ALGEBRA

The father of Boolean algebra was George Boole, who was an English logician and mathematician. In the spring of 1847, he wrote a pamphlet on symbolic logic. Later he wrote a much larger text on which are founded the mathematical theories of logic. He did not regard logic as a branch of mathematics, but he did point out that a close analogy between symbols of algebra and those symbols which he devised to represent logical forms does exist.

Boolean algebra lay almost dormant until 1937 when Boole's algebra was used to write symbolic analyses of relay and switching circuits. Boolean algebra has now become an important subject to be learned in order to understand electronic computer circuits.

### CLASSES AND ELEMENTS

We have previously determined that in our universe we can logically visualize two divisions; all things of interest in any discussion are in one division, and all other things not of interest are in the other division. These two divisions comprise a set or class called the UNIVERSAL CLASS. All objects contained in the universal class are called ELEMENTS. We also identify a set or class containing no elements; this class is called the NULL CLASS.

If we group some elements of the universal class together to form the combinations which are possible in a particular discussion, we call each of these combinations a class. In Boolean logic, these combinations called classes should not be confused with the null class or universal class. Actually, these classes are subclasses of the universal class. It should also be noted that the elements and classes in Boolean algebra are the sets and subsets previously discussed.

Each class is dependent upon its elements and the possible states (stable, nonstable, or both) that the elements can take.

Boolean algebra is that algebra which is based on Boolean logic and concerned with all elements having only two possible stable states and no unstable states.

To determine the number of classes or combinations of elements in Boolean algebra, we solve for the numerical value of $2^n$ where n equals the number of elements. If we have two elements (each element has two possible states) then we have $2^n$ or $2^2$ possible classes. If we let the elements be A and B, then A may be true or false and B may be true or false. The classes which could be formed are as follows:

A true and B false A true and B true A false and B true A false and B false where we use the connective word "and." We could also form classes by use of the connective word "or" which would result in a different form of classes.

### VENN DIAGRAMS

Since the Venn diagram is a topographical picture of logic, composed of the universal class divided into classes depending on the n number of elements, we show this logic as follows.

We may consider the universal class as containing submarines and atomic powered sound sources. Let A equal submarines and B equal atomic powered sound sources. Therefore, we have four classes which are:

- \(1\) Submarines and not atomic
- \(2\) Submarines and atomic
- \(3\) Atomic and not submarines
- \(4\) Not submarines and not atomic

A diagram of these classes is

[Figure, page 133]

We may show these classes separately by

[Figure, page 133]

[Figure, page 133]

A and not B

A and B

[Figure, page 133]

[Figure, page 133]

B and not A not A and not B

These four classes are called minterms because they represent the four minimum classes. The opposite of the minterms are called maxterms and are shown by

[Figure, page 133]

[Figure, page 133]

[Figure, page 133]

[Figure, page 133]

We will discuss minterms and maxterms in more detail later in the chapter.

### BASIC EXPRESSIONS

It has been seen that the Venn diagram may be used to represent a picture of logic. The logic previously used was written in longhand, and used the words "and," "or," and "not." We used these words as a basis for combining elements to form classes in Boolean algebra logic descriptions. The symbols from sets and subsets are $\cap$ for "and," $\cup$ for "or," and $\overline{\quad}$ for "not." The relationships of symbols are given by the following:

|          |               |         |
|----------|---------------|---------|
| Sets and |               | Boolean |
| subsets  | Words         | algebra |
| $\cap$   | and           | •       |
| U        | $\mathbf{or}$ | \+      |
| \_       | not           | \_      |

The following are examples of these relationships:

- \(1\) A · B reads A and B
- \(2\) $\underline{A} + B$ reads A or B
- \(3\) $\overline{A}$ reads not A

Relationships to the previously indicated classes, about submarines and atomic powered sound, are

- \(1\) A and not B = $A \cdot \overline{B}$
- \(2\) A and B = $A \cdot B$
- \(3\) B and not $A = B \cdot \overline{A}$
- \(4\) not A and not B = $\overline{A} \cdot \overline{B}$

also

- \(1\) B or not $A = B + \overline{A}$
- \(2\) not A or not B = $\overline{A} + \overline{B}$
- \(3\) A or not B = $A + \overline{B}$
- \(4\) A or B = A + B

Notice that

- $\mathbf{A} \cdot \overline{\mathbf{B}}$
- $\mathbf{A} \cdot \mathbf{B}$
- $\underline{\mathbf{B}} \cdot \underline{\mathbf{A}}$
- $\overline{\Delta} \cdot \overline{\mathbf{p}}$

are called minterms. As related to algebra, there is a minimum number of terms in each; that is, one. Notice also that

- $B + \overline{A}$
- $\overline{A} + \overline{B}$
- $A + \overline{B}$
- A+B

are called maxterms. As related to algebra, there is a maximum number of terms in each. That is, two.

A further relationship may be made to sets and subsets as follows:

$A \cdot \overline{B} = A \cap \overline{B}$ $A \cdot B = A \cap B$

$\mathbf{B} \cdot \overline{\mathbf{A}} = \mathbf{B} \cap \overline{\mathbf{A}}$

$\overline{A} \cdot \overline{B} = \overline{A} \cap \overline{B}$

If we take any of these minterms, such as $A \cdot B$ , and find its complement we have, according to DeMorgan's theorem

$$ (\overline{A \cdot B}) = (\overline{A \cap B}) $$  
= $\overline{A} \cup \overline{B}$  
= $\overline{A} + \overline{B}$

which is a maxterm; therefore the complement of a minterm is a maxterm.

### APPLICATIONS TO SWITCHING CIRCUITS

Since Boolean algebra is based upon elements having two possible stable states, it becomes very useful in representing switching circuits. The reason for this is that a switching circuit can be in only one of two possible states. That is, it is either open or it is closed. We may represent these two states as 0 and 1, respectively. Since the binary number system consists of only the symbols 0 and 1, we employ these symbols in Boolean algebra and call this "binary Boolean algebra."

### THE "AND" OPERATION

Let us consider the Venn diagram in figure 7-1 (A). Its classes are labeled using the basic expressions of Boolean algebra. Note that there are two elements, or variables, A and B. The shaded area represents the class of elements that are A B in Boolean notation and is expressed as:

$$ f(A,B) = A \cdot B $$

The other three classes are also indicated in figure 7-1 (A). This expression is called an AND operation because it represents one of the four minterms previously discussed. Recall that AND indicates class intersection and both A and B must be considered simultaneously.

We can conclude then that a minterm of n variables is a logical product of these n variables with each variable present in either its noncomplemented or its complemented form, and is considered an AND operation.

For any Boolean function there is a corresponding truth table which shows, in tabular form, the true conditions of the function for each way in which conditions can be assigned its variables. In Boolean algebra, 0 and 1 are the symbols assigned to the variables of any function. Figure 7-1 (B) shows the AND operation function of two variables and its corresponding truth table.

This function can be seen to be true if one thinks of the logic involved: AB is equal to A and B which is the function f(A,B). Thus, if either A or B takes the condition of 0, or both take this condition, then the function f(A,B) equal AB is equal to 0. But if both A and B take the condition of 1 then the AND operation function has the condition of 1.

Figure 7-1 (C) shows a switching circuit for the function f(A,B) equal AB in that there will be an output only if both A and B are closed. An output in this case equals 1. If either switch is open, 0 condition, then there will be no output or 0.

In any digital computer equipment, there will be many circuits like the one shown in figure 7-1 (C). In order to analyze circuit operation, it is necessary to refer frequently to these circuits without looking at their switch arrangements. This is done by logic diagram mechanization as shown in figure 7-1 (D). This indicates that there are two inputs, A and B, into an AND operation circuit producing the function in Boolean algebra form of AB. These diagrams simplify equipment circuit diagrams by indicating operations without drawing all the circuit details.

It should be understood that while the previous discussion concerning the AND operation dealt with only two variables that any number of variables will fit the discussion. For example, in figure 7-2 three variables are shown along with their Venn diagram, truth table, switching circuit, and logic diagram mechanization.

### THE "OR" OPERATION

We will now consider the Venn diagram in figure 7-3 (A). Note that there are two elements, or variables, A and B. The shaded area represents the class of elements that are A+B

[Figure, page 135]

Figure 7-1.—The AND operation.

[Figure, page 135]

Figure 7-2.—The AND operation (three variables).

[Figure, page 136]

[Figure, page 136]

[Figure, page 136]

Figure 7-3.—The OR operation.

in Boolean notation and is expressed in Boolean algebra as:

LOAD (C) OR SWITCHING CIRCUIT

$$ f(A,B) = A + B $$

This expression is called an OR operation for it represents one of the four maxterms previously discussed. Recall that OR indicates class union and either A or B or both must be considered.

We can conclude then that a maxterm of n variables is a logical sum of these n variables where each variable is present in either its noncomplemented or its complemented form.

In figure 7-3 (B) the truth table of an OR operation is shown. This truth table can be seen to be true if one thinks of A+B being equal to A or B which is the function f(A,B). Thus if A or B takes the value 1, then f(A,B) must equal 1. If not, then the function equals zero.

Figure 7-3 (C) shows a switching circuit for the OR operation which is two or more switches in parallel. It is apparent that the circuit will transmit if either A or B is in a closed position; that is, equal to 1. If, and only if, both A and B are open, equal to 0, the circuit will not transmit.

The logic diagram for the OR operation is given in figure 7-3 (D). This means that there are two inputs, A and B, into an OR operation circuit producing the function in Boolean form of A+B. Note the difference in the diagram from that of figure 7-2 (D).

As in the discussion of the AND operation the OR operation may also be used with more than two inputs. Figure 7-4 shows the OR operation with three inputs.

### THE "NOT" OPERATION

The shaded area in figure 7-5 (A) represents the complement of A which in Boolean algebra is $\overline{A}$ and read as "NOT A." The expression f(A) equals $\overline{A}$ is called a NOT operation. The

[Figure, page 137]

Figure 7-4.--The OR operation (three variables).

truth table for the NOT operation is explained by the NOT switching circuit. The requirement of a NOT circuit is that a signal injected at the input produce the complement of this signal at the output. Thus, in figure 7-5 (C) it can be seen that when switch A is closed, that is, equal to 1, the relay opens the circuit to the load. When switch A is open, that is, equal to 0, the relay completes a closed circuit to the load. The logic diagram for the NOT operation is given in figure 7-5 (D). This means that A is the input to a NOT operation circuit and gives an output of $\overline{A}$ . The NOT operation may be applied to any operation circuit such as AND or OR. This is discussed in the following section.

### THE "NOR" OPERATION

The shaded area in figure 7-6 (A) represents the quantity, A OR B, negated. If reference is made to the preceding chapter it will be found that this figure is identical to the minterm expression $\overline{A}\overline{B}$ ; that is, A OR B negated is $\overline{A}$ OR $\overline{B}$ and by application of DeMorgan's theorem is equal to $\overline{A}\overline{B}$ .

The truth table for the NOR operation is shown in figure 7-6 (B). The table shows that if either A or B is equal to 1, then f(A,B) is equal to 0. Furthermore, if A and B equal 0, then f(A,B) equals 1.

The NOR operation is a combination of the OR operation and the NOT operation. The NOR switching circuit in figure 7-6 (C) is the OR circuit placed in series with the NOT circuit. If either switch A, switch B, or both are in the closed position, equal to 1, then there is no transmission to the load. If both switches A and B are open, equal to 0, then current is transmitted to the load.

The logic diagram mechanization of f(A,B) equal $\overline{A+B}$ (NOR operation) is shown in figure 7-6 (D). It uses both the OR logic diagrams and the NOT logic diagrams. The NOR logic diagram mechanization shows there are two

[Figure, page 138]

1 0 1 (A) Venn Diagram (B) Truth Table

[Figure, page 138]

Figure 7-5.—The NOT operation.

inputs, A and B, into an OR circuit producing the function in Boolean form of A+B. This function is the input to the NOT (inverter) which gives the output, in Boolean form, of $\overline{A+B}$ . Note that the whole quantity of A+B is complemented and not the separate variables.

### THE ''NAND'' OPERATION

The shaded area in figure 7-7 (A) represents the quantity A AND B negated (NOT), and is a maxterm expression. Notice that $\overline{AB}$ is equal to the maxterm expression $\overline{A} + \overline{B}$ .

The truth table is shown for the NAND operation in figure 7-7 (B). When A and B equal 1, then f(A,B) is equal to 0. In all other cases, the function is equal to 1.

The NAND operation is a combination of the AND operation and the NOT operation. The NAND switching circuit in figure 7-7 (C) is the AND circuit put in series with the NOT circuit.

If either switch A or B is open, equal to 0, then current is transmitted to the load. If both switch A and B are closed, equal to 1, then there is no transmission to the load.

The logic diagram mechanization of f(A,B) equal $\overline{AB}$ (NAND operation) is shown in figure 7-7 (D). The AND operation logic diagram and the NOT logic diagram mechanization shows that there are two inputs, A and B, into the AND circuit producing the function in Boolean form of AB. This function is the input to the NOT circuit which gives the output, in Boolean form, of $\overline{AB}$ . Note that the entire quantity AB is complemented and not the separate variables.

It should be noted that in the previously discussed logic diagrams that each input signal represents the operation of a switch, circuit, or other component part.

Generally, a Boolean expression that has been inverted is said to be NOTTED. While we have previously used the inverter symbol

[Figure, page 139]

|     |     |       |                |     |
|-----|-----|-------|----------------|-----|
| Δ   | В   | A + B | 1(A,B) = A + B |     |
| 0   | 0   | 0     | 1              | I   |
| 0   | 1   | 1     | 0              | I   |
| 1   | ٥   | t     | 0              | l   |
| 1   | ı   | 1     | 0              | l   |

\(A\) Venn Diagram (B) Truth Table

[Figure, page 139]

Figure 7-6.—The NOR operation.

separate from the AND or OR logic diagram it is common practice to show the NAND or NOR logic diagrams as indicated in figure 7-8, in accordance with American Standard for Graphic Symbols for Logic Diagrams (ASA Y32.14-1962).

The output of a NAND or a NOR gate is a NOTTED expression. The vinculum is used to indicate that such an expression has been NOTTED. Therefore, the output of a NAND gate having inputs A,B will appear as $\overline{AB}$ and the output of a NOR gate having inputs A,B will appear as $\overline{A+B}$ . If any of the inputs to a logic gate are themselves NOTTED a vinculum will appear over the letter representing an input. Examples are shown in figure 7-8.

### OUTPUT USED AS INPUT

The output from one gate may be an input to another gate. If so, that input will contain two or more letters. Figure 7-9 (A) shows an OR gate feeding into an OR gate. There are four possible combinations of inputs and logic symbols. These are shown in figure 7-9 (B,C,D,E). Notice that signs of grouping occur in all outputs except the AND input to the OR gate. The AB, in this case, is naturally grouped because the letters are written together and are separated from C by the OR sign. Figure 7-10 shows several different cases along with the proper output expressions.

[Figure, page 140]

\(A\) Venn Digaram

|     |     |     |            |
|-----|-----|-----|------------|
| Δ   | В   | AB  | f(A,B)= AB |
| 0   | 0   | 0   | 1          |
| 0   | 1   | 0   | 1          |
| 1   | 0   | 0   | 1          |
| 1   | 1   | 1   | 0          |

\(B\) Truth Table

[Figure, page 140]

Figure 7-7.—The NAND operation.

[Figure, page 140]

Figure 7-8.—American Standard Logic Symbols.

Although the vinculum is not used in place of parentheses or brackets, it is also a grouping sign. Consider the NOR symbol of figure 7-11 (A). The AB and C are the inputs to the OR circuit and form AB+C. The AB+C is then inverted to form AB+C. The vinculum groups whatever portion or portions of the output expression that has been inverted. Figure 7-11 (B,C,D) gives examples of this type output.

To determine the output of a logic diagram, find the output of each logic symbol in the diagram. You should begin with the inputs at the left and move right, using the output of each logic symbol as an input to the following symbol, as illustrated in figure 7-12.

When determining the output of a logic diagram, one should be careful of the two most

[Figure, page 141]

[Figure, page 141]

[Figure, page 141]

[Figure, page 141]

[Figure, page 141]

Figure 7-9.—Output as an input.

common mistakes which are leaving out vincula and leaving out grouping signs.

PROBLEMS: Find the outputs of the following logic diagrams.

[Figure, page 141]

[Figure, page 141]

[Figure, page 141]

[Figure, page 141]

- 1\. (A + B)(CDE)
- 2\. (A + B)(C + D)
- 3\. $(\overline{A+B}) + (\overline{CDE} + \overline{F})$
- 4\. $(\overline{AB} + C + D)[\overline{G(\overline{E} + F)}]$

[Figure, page 142]

Figure 7-10.—Examples of grouping.

### DEDUCING INPUTS FROM OUTPUTS

In order to draw a logic diagram from an output expression you should start with the output and work toward the input. Separate, in steps, the output expression until you have all single-letter inputs. If letters are grouped, first separate the group from other groups or letters, then separate the letters within groups.

To diagram the input that produces A+BC, you would first separate A from BC by using an OR logic symbol; that is,

[Figure, page 142]

You now draw an AND logic symbol to separate B from C, and extend all lines to a common column on the left. This is shown by the following diagram.

[Figure, page 142]

One common mistake in drawing the simplest possible diagram from an output expression is

[Figure, page 143]

[Figure, page 143]

[Figure, page 143]

[Figure, page 143]

Figure 7-11.-Vinculum as grouping sign.

when the expression is similar to AB(C+D). The mistake is made by drawing

[Figure, page 143]

If the foregoing were your results, you would have failed to notice that A, B, and (C+D) were all ANDed together. You should have drawn which would have saved the use of one gate. A gate is considered one circuit such as OR, AND, NOR, etc.

[Figure, page 143]

To diagram the expression $A(B+\overline{C})(D+\overline{E}F)$ write

[Figure, page 143]

PROBLEMS: Draw the logic diagrams for the following expressions.

1\. $$ A + B(C + D) $$

2\. $$ (A + B + C)D + E $$

3\. $$ (A + B + C)DE $$

4\. $$ ABC(D + E) $$

ANSWERS:

[Figure, page 143]

[Figure, page 144]

Figure 7-12.—Steps for determining output.

[Figure, page 144]

The laws of Boolean algebra may also be used for trouble-shooting defective components or for locating errors in computer programs. It should be understood that not all of the laws are similar to the laws of ordinary algebra.

### LAW OF IDENTITY

This law is shown as

$$ A = A $$ $$ \overline{A} = \overline{A} $$

and indicates that any letter, number, or expression is equal to itself. The law of identity is shown in figure 7-13.

[Figure, page 144]

[Figure, page 144]

[Figure, page 144]

Figure 7-13.—Law of Identity.

### POSTULATES AND THEOREMS

In this section we will discuss the basic laws of Boolean algebra which enables one to simplify many Boolean expressions. By applying the basic laws, the digital systems designer can be sure a circuit is in the simplest possible algebraic form. The actual application of the basic laws will be discussed in the following chapter.

### COMMUTATIVE LAW

The commutative law is:

AB = BA

$$ A + B = B + A $$

which is shown in figure 7-14. This indicates that when inputs to a logic symbol are ANDed

[Figure, page 145]

Figure 7-14.—Commutative Law.

or ORed, the order in which they are written does not affect the binary value of the output; that is,

$$ R(S+T) = (S+T)R $$

$$ A(BC + D + E) = (E + BC + D)A $$

### ASSOCIATIVE LAW

The associative law is:

$$ A(BC) = (AB)C $$

$$ A + (B + C) = (A + B) + C $$

which is shown in figure 7-15. This indicates that when inputs to a logic symbol are ANDed or ORed, the order in which they are grouped does not affect the binary value of the output; that is,

$$ ABC + D(EF) = (AB)C + DEF $$

$$ C + (D+E) + (F+G) = C + D + E + F + G $$

### IDEMPOTENT LAW

As seen in figure 7-16, if A is ANDed with A or if A is ORed with A, the output will equal A; that is,

$$ AA = A $$

$$ A + A = A $$

$$ (RS)(RS) = RS $$

### LAW OF DOUBLE NEGATION

This law is:

which indicates that when two bars of equal length cover the same letter or expression, both may be removed. This is shown in figure 7-17. Examples are

$$ \overrightarrow{AB} = AB $$

$$ \overrightarrow{\overline{AB}} + \overrightarrow{\overline{X}} = \overrightarrow{AB} + X $$

[Figure, page 146]

Figure 7-15.—Associative Law.

[Figure, page 146]

Figure 7-16.—Idempotent Law.

[Figure, page 147]

Figure 7-17.-Law of Double Negation.

### COMPLEMENTARY LAW

This law is stated as:

$$ A\overline{A} = 0 $$

$$ A + \overline{A} = 1 $$

which indicates that when any letter or expression is ANDed with its complement, the output is 0. Also, when any letter or expression is ORed with its complement, the output is 1. This is shown in figure 7-18. Examples are:

$$ CD\overline{CD} = 0 $$

$$ \overline{ABC} + ABC = 1 $$

### LAW OF INTERSECTION

As shown in figure 7-19, if one input to an AND circuit has a value of 1 the output will take the value of the other input. That is, if the two inputs to an AND circuit are 1 and A, then when A is 1 the output will be 1 and when A is 0 the output will be 0. If the inputs are 0 and A, then the output will always be 0.

The law of intersection is given by the following:

$$ A \cdot 1 = A $$

$$ \mathbf{A} \cdot \mathbf{0} = \mathbf{0} $$

Examples are:

$$ AB \cdot 1 = AB $$

$$ CD \cdot 0 = 0 $$

### LAW OF UNION

As shown in figure 7-20, if one input to an OR circuit has a binary value of 1, the output will be 1. If the inputs are 0 and A, the output will be the same as the value of A.

The law of union is given by the following:

$$ A + 1 = 1 $$

$$ A + 0 = A $$

Examples of this law are as follows:

$$ 1 + ABC = 1 $$

$$ E + O(AB) = E $$

LAW OF DUALIZATION (DeMorgan's Theorem)

To split a vinculum that extends over more than one letter, and to join separate vincula into one vinculum requires the use of the law of dualization. This law is commonly referred to as DeMorgan's theorem. This law is shown in figure 7-21.

DeMorgan's theorem may be written as follows:

$$ \overline{AB} = \overline{A} + \overline{B} $$

$$ \overline{A + B} = \overline{A} \overline{B} $$

[Figure, page 148]

Figure 7-18.-Complementary Law.

[Figure, page 148]

Figure 7-19.—Law of Intersection.

Notice that the grouping of letters must be maintained.

Whenever you split or join a vinculum, change the sign of operation. That is, AND to OR, or OR to AND.

In applying this theorem it should be remembered that when a vinculum covers part of an expression, the signs under the vinculum change and the signs outside the vinculum do not change; that is,

$$ \overrightarrow{ABC} + \overrightarrow{D} + \overrightarrow{E} = \overrightarrow{A}(\overrightarrow{B} + \overrightarrow{C}) + \overrightarrow{D} \overrightarrow{E} $$

### DISTRIBUTIVE LAW

There are two parts to the distributive law as shown in figure 7-22. The first identity is

Figure 7-20.-Law of Union.

$$ A(B+C) = AB + AC $$

[Figure, page 149]

Figure 7-21.-Law of Dualization.

and in order to obtain an output of 1 the A must be 1 and either B or C must be 1. This law is similar to the law of algebra which states that multiplication distributes over addition.

The second identity is

$$ A + BC = (A + B)(A + C) $$

and in order to obtain an output of 1, at least one term in each of the parentheses must be 1. THIS LAW DOES NOT APPLY TO ORDINARY

ALGEBRA. If this law did apply to ordinary algebra it would indicate that addition distributes over multiplication. In Boolean algebra this is true. Examples of the distributive law are as follows:

$$ A(B+C+D) = AB + AC + AD $$

$$ A + (B+C)(D+E) = (A+B+C)(A+D+E) $$

[Figure, page 150]

Figure 7-22.—Distributive Law.

### LAW OF ABSORPTION

The law of absorption is shown in figure 7-23. This law is written as

A(A + B) = A

A + AB = A and indicates that the output is 1 whenever A is 1. Examples are

$$ D(1+E)=D\cdot 1=D $$

$$ A + AB + AC = A(1 + B + C) $$ $$ = A \cdot 1 $$ $$ = A $$

[Figure, page 151]

[Figure, page 151]

|     |     |       |        |     |     |       |        |
|-----|-----|-------|--------|-----|-----|-------|--------|
|     | В   | A + B | A(A+B) | A   | 8   | AB    | A+(AB) |
| \_  | 0   | 0     | 0      | 0   | 0   | 0     | 0      |
|     | ı   | i     | 0      | 0   | J   | 0     | 0      |
|     | 0   | ı     | 1 , {  |     | 0   | 0     | 1      |
|     | Ĭ   | ,     | , ,    | ı   | 1   | 1     | 1      |
|     | L   | EQUAL |        | \-  |     | EQUAL |        |

Figure 7-23.—Absorption Law.

# CHAPTER 8 BOOLEAN SIMPLIFICATION

This chapter will be devoted toward understanding how output expressions may be simplified by various methods. By proper application of simplification techniques the systems designer can be sure a circuit is in its simplest algebraic form. It is obvious that the more simple a circuit is the fewer components are needed and the cheaper the cost will be to construct the circuit.

It should be understood that there are cases where the simplest electronic circuit is not the result of the simplest algebraic expression; however, by application of Boolean algebra to manipulate a simplified expression, a designer can obtain a circuit that is simplest from an electronic viewpoint.

After a designer determines his Boolean function by means of the minterm or maxterm expression, he must know whether this expression may be simplified. By simplified, we mean that another expression may be determined that will represent the same function with less equipment. For example, the designer may arrive at the function $f(A,B,C) = A\overline{B} + B\overline{C} + \overline{B}C + \overline{A}B$ . This function can be simplified to give $f(A,B,C) = A\overline{B} + B\overline{C} + \overline{A}C$ which may be easier to construct.

### ORDER OF EXPRESSION

When describing Boolean functions, it is often necessary to identify them as to their order. The order is defined, for example, so that the cost of the logic circuit may be determined without constructing the circuit. Higher order expressions generally result in more cost to construct the circuits.

To determine the order of a Boolean expression, we must first inspect the quantity within the parentheses. If this quantity contains only an AND operation(s), or only an OR operation(s), this quantity is first order. If the quantity contains both an AND and an OR operation(s), it is considered a second-order quantity.

The next step is to consider the relationship of the quantity within the parentheses and the other variables within the brackets of the expression. Again, if the parenthesized quantity is combined with the other bracketed variables with either an AND operation(s) or an OR operation(s), the order is increased accordingly. This process is continued until the final order of the expression is obtained.

To find the order of the expression

$$ [(AB + C) D + E] F + G $$

first consider the parenthesized quantity

$$ (AB + C) $$

This quantity contains an AND operation and an OR operation; therefore, it is second-order. Now consider the quantity in brackets; that is,

$$ [(AB + C) D + E] $$

The parenthesized quantity (second-order) is combined with an AND and an OR operation; therefore, the quantity in brackets is fourth-order. Finally, the quantity in brackets (fourth-order) is combined with an AND and an OR operation in

$$ [(AB + C) D + E] F + G $$

and the entire expression is then sixth-order. To find the order of the expression

$$ [(AB)(CD + EF) + G] $$

begin with the parenthesized quantity which has the highest order; that is

$$ (CD + EF) $$

It contains both AND and OR operations and is therefore second-order. The quantity in brackets contains a second-order quantity combined with both AND and OR operations and is a fourth-order expression.

### SIMPLIFICATION

Since one input signal may accomplish the function of another, we may, in many cases, eliminate the superfluous signal. We use the basic laws of Boolean algebra in order to eliminate parts of expressions without changing the logic state of the output.

It is important to recognize whether one part of an expression is equal to another; that is, by recalling the commutative law we find that

$$ ABC = BAC $$

$$ A(B + C) = (C + B) A $$

Previously, when writing output expressions in order to reproduce circuit diagrams, we use parentheses in all cases except for ANDed inputs to OR symbols. In simplification, we use parentheses only when we have an ORed input to an AND symbol. That is,

[Figure, page 153]

The other three cases are shown without parentheses as follows:

[Figure, page 153]

[Figure, page 153]

To simplify

$$ (AB + C) + D + EF $$

$$ AB + C + D + EF $$

The idempotent law states that

$$ AA = A $$

$$ A + A = A $$

This law is used to simplify expressions as follows:

$$ (AB)(AB) = AB $$

$$ A+B+A+C+B+D = A+A+B+B+C+D $$ $$ = A+B+C+D $$

$$ A\bar{B}\bar{C} + A\bar{B}\bar{C} = A\bar{B}\bar{C} $$

PROBLEMS: Simplify the following:

- 1\. (AA)(BB)
- 2\. AB + (AB + CD)
- 3\. (AB + C)(DE)(ED)(C + BA)
- 4\. (ABC + DE) + CBA

<!-- -->

- 1\. AB
- 2\. AB + CD
- 3\. (AB + C)(DE)
- 4\. ABC + DE

When simplifying expressions which contain negations, the use of the law of double negation is used. This law indicates that whenever two negation bars of equal length cover the same letter or expression, both bars may be removed without affecting the value of the expression. To simplify the expression

AB

$$ \overline{AB} = AB $$

and the expression

$$ \overline{AB} + \overline{\overline{C}} = \overline{AB} + C $$

Notice that we removed only two bars from above AB.

$$ (\overline{\overline{A+B}} + C) + \overline{\overline{C}} + (A+B) $$

we use the laws which we have discussed to this point and write

$$ \overline{\overline{A + B}} = A + B $$

$$ \overline{\mathbf{C}} = \mathbf{C} $$

$$ (\overline{\overline{A} + B + C}) + \overline{\overline{C}} + (\overline{\overline{A} + B}) $$

equals

$$ (A + B + C) + C + (A + B) $$

then by removing the parentheses and applying the commutative law write

$$ A + A + B + B + C + C $$

then by the idempotent law this equals

$$ A + B + C $$

PROBLEMS: Simplify the following expressions.

1\. $$ (A\overline{\overline{BC}} + D) E + \overline{\overline{F}} $$

2\. $$ (\overline{\overline{AB}C} + D) (D + \overline{\overline{B}AC}) $$

ANSWERS:

1\. (ABC + D) E + $$ \overline{F} $$

2\. ABC + D

In the discussion of the complementary law, the logic state of the output is considered. This law indicates that when any letter or expression is ANDed with its complement, the output is 0. When any letter or expression is ORed with its complement, the output is 1; that is,

$$ A\overline{A} = 0 $$

$$ A + \overline{A} = 1 $$

The logic state of

$$ (A + B) (\overline{A + B}) = 0 $$

and the logic state of

$$ AB + \overline{AB} = 1 $$

$$ \overline{ABC} + A(\overline{CB}) $$

$$ \overline{ABC} + A(\overline{CB}) $$

$$ \overline{ABC} + \overline{ABC} $$

and notice that

$$ \overline{AB}C $$

is the complement of

$$ AB\overline{C} $$

$$ \overline{AB\overline{C}} + A(\overline{C}B) = 1 $$

PROBLEMS: Simplify the following expression.

- 1\. AAA
- 2\. (A + A) AA
- 3\. A(BC) D + (AB)(CD)

ANSWERS:

- 1\. 0
- 2\. 0
- 3\. 1

Since intersection indicates the AND operation, we concern ourselves with the law of intersection for simplification of ANDed operations. The law of intersection is

$$ A \cdot 1 = A $$

$$ A \cdot 0 = 0 $$

Therefore, whenever we have an input of 1 ANDed with an input A, the output will have the same binary value as A. Also, if the input 0 is ANDed with A, the output will have the pinary value of 0.

This is best illustrated by the diagrams. If two inputs to an AND circuit are the output will be 0. If the two inputs are then the output will take the value of A; that is, if A is 1, the output is 1; and if A is 0, the output is 0.

[Figure, page 155]

[Figure, page 155]

$$ (AB + C) 0 $$

we need only consider this as straightforward multiplication and write the answers as 0.

$$ (AB + C)(D + E) \cdot 1 $$

we apply the same logic and write (AB+C)(D+E). When we desire to simplify an expression such as

$$ (A + B)(\overline{A + B})(C + D) $$

we use the complementary law to find

$$ (A + B)(\overline{A + B}) = 0 $$

and the law of intersection to find

$$ 0(C + D) = 0 $$

PROBLEMS: Simplify the following expressions.

- 1\. $\overline{A}(B + \overline{B})$
- 2\. $\overline{\overline{A}}$ + (B + $\overline{B}$ )A
- 3\. $(A + \overline{A})(BC + DE)$

ANSWERS:

- $1. \overline{A}$
- 2\. A
- 3\. (BC + DE)

The law of union is used in simplifying expressions in somewhat the same manner as the law of intersection is used. The difference between the two laws is that the law of union is considered as straightforward addition; that is,

[Figure, page 155]

[Figure, page 155]

$$ A + B + 1 $$

we write the answer as 1 because we may have only 0 or 1 as the output; and since we are using the process of addition, the values that A and B take have no effect on the output.

DeMorgan's theorem is a useful tool in simplifying Boolean algebra expressions. It is presented basically in the following two equations:

$$ \overline{A + B} = \overline{A}\overline{B} $$

$$ \overline{AB} = \overline{A} + \overline{B} $$

These equations indicate that in the process of simplification whenever you split or join vincula you change the sign; that is, AND to OR, or OR to AND.

When applying DeMorgan's theorem to the expression

$$ \overline{A + B + C} $$

write

$$ \overline{A} \overline{B} \overline{C} $$

Further examples are:

$$ \overline{A} + \overline{B} + \overline{C} = \overline{ABC} $$

$$ \overline{ABC} = \overline{A+B+C} $$

It should be noted that when you change signs in an expression you must group the same letters that were originally grouped; that is,

$$ \overrightarrow{AB} + \overrightarrow{C} = (\overrightarrow{A} + \overrightarrow{B})\overrightarrow{C} $$

Other examples are:

$$ (\overline{A} + \overline{B})\overline{C} = \overline{AB + C} $$

$$ (\overline{A} + \overline{B}) \overline{C} + \overline{D} = \overline{(AB + C) D} $$

In cases where the vinculum covers part of an expression, the signs under the vinculum change while the signs outside the vinculum do not change; that is,

$$ A + \overline{B(C + D) + E} = A + (\overline{B} + \overline{CD})\overline{E} $$

$$ (\overline{AB} + \overline{C})\overline{D} + \overline{EF} = (\overline{A} + \overline{B})\overline{C} + \overline{D} + \overline{E} + \overline{F} $$

Using DeMorgan's theorem to simplify

$$ AB + CD + \overline{A} + \overline{B} $$

$$ \overline{A} + \overline{B} = \overline{AB} $$

then substituting we have

$$ AB + CD + \overline{AB} $$

$$ AB + \overline{AB} = 1 $$

$$ AB + CD + \overline{AB} $$

$$ = 1 + CD $$

= 1

We may also split a vinculum to simplify an expression as follows:

$$ A + B + CD + \overline{AB} $$ $$ = A + B + CD + \overline{A} + \overline{B} $$ $$ = A + \overline{A} + B + \overline{B} + CD $$ $$ = 1 + 1 + CD $$ $$ = 1 $$

In some cases it may be necessary to manipulate one part of an expression so that it is the complement of another part of the expression. This may be accomplished in the following manner.

If, when simplifying the expression

$$ [A + \overline{B(C + D)}][\overline{AB(C + D)}] + E $$

we choose to split the vinculum in the first parentheses, we have

$$ A + \overline{B} + \overline{C}\overline{D} $$

which is not in a more simple form. Therefore, we elect to add two vincula over A and have

$$ \overline{\overline{A}} + \overline{B(C + D)} $$

then we join the vincula to find

$$ \overline{\overline{A}} $$ B(C + D)

which is the complement of the expression in the second parentheses. Then,

$$ \overline{[\overline{A} B(C+D)][\overline{A} B(C+D)]} = 0 $$

$$ 0 + E = E $$

When simplifying expressions involving vincula, it must be understood that if any letter in an expression has more than one vinculum over it, the expression is not in the simplest form; that is, the expression

$$ \overline{\overline{A} + BC} $$

is not in the simplest form. In this case we would split the long vinculum and have

$$ \overline{\overline{A}} $$ ( $\overline{B}$ + $\overline{C}$ )

which simplifies to

$$ A(\overline{B} + \overline{C}) $$

In order to simplify the expression

$$ \overline{(\overline{A} + \overline{B}) \cdot C} + \overline{(D + \overline{E}) \cdot F} $$

by the methods discussed would require many steps. An easier method is to remember that if one vinculum is removed the operation changes, and if two vincula are removed the operation remains the same; that is,

÷ =

\<del\>-\</del\> = .

\<del\>=\</del\> + = +

= =

Using this technique to simplify the expression

$$ \overline{A} $$ $\overline{(B + C)}$

we think

$$ \vec{A} \cdot (\vec{B} + \vec{C}) $$

and write

$$ \overline{A} + B + C $$

$$ \overline{A} \overline{B}(C + \overline{DE}) + F $$

we think

$$ --=---===-- $$ $$ A \cdot B \cdot [C + D \cdot E] + F $$

and write

$$ [\overline{A} + B + [\overline{C} \cdot (D \cdot E)]] \cdot \overline{F} $$

and then

$$ (\overline{A} + B + \overline{C} D E) \overline{F} $$

We used the double brackets and parentheses in order to maintain the proper groupings.

PROBLEMS: Simplify the following expression.

1\. $$ (A + \overline{A})(\overline{BC} + \overline{C} + \overline{B}) $$

2\. $$ (\overline{AB} + \overline{C})(\overline{A} + \overline{B}) \overline{C} $$

ANSWERS:

1\. BC

$$ 2. AB + C $$

To this point in our discussion we have determined there are two ways in which DeMorgan's theorem may be applied in simplifying expressions. First, we may join vincula to form the complement of a term or expression. Second, we may split vincula and then apply other laws to further simplify the expression.

In many cases an expression may not be simplified in one form while simplification of the expression may be accomplished if the expression is in another form. The distributive law is one which enables us to change the form of an expression. The distributive law contains two identities. These are:

$$ A (B + C) = AB + AC $$

$$ A + BC = (A + B)(A + C) $$

Notice that the second identity is true for Boolean algebra but is not true for ordinary algebra. The following conversions of expressions from one form to another form is given for understanding the distributive law.

$$ A (B + C + D) = AB + AC + AD $$ $$ AB (C + D) = ABC + ABD $$

$$ A + BC = (A + B)(A + C) $$  
$A + BCD = (A + B)(A + C)(A + D)$

Notice in the conversion that either side of the equations may be changed to the other form. That is,

$$ ABC + ABD = AB (C + D) $$

$$ (A + B + C)(A + E + F) = A + (B + C)(E + F) $$

In ordinary algebra the first of these equations was called carryout the distributive law and the last two equations were called factoring. The expression

$$ AB + A\overline{B} $$

cannot be simplified in its present form but by application of the distributive law we have

$$ AB + A\overline{B} = A (B + \overline{B}) $$ $$ = A \cdot 1 $$ $$ = A $$

Also in this category is

$$ (A + \overline{B})(A + B) = A + (\overline{B} B) $$ $$ = A + 0 $$ $$ = A $$

PROBLEMS: Convert the form of each of the following expressions to another form.

1\. $$ AB + CDE $$

2\. $$ ABC + ABD + ACD $$

3\. $$ (A + B)(A + D) $$

4\. $$ (A + BC)(BC + D + E) $$

1\. $$ (AB + C)(AB + D)(AB + E) $$

2\. $$ A (BC + BD + CD) $$

3\. $$ A + BD $$

4\. $$ BC + A(D + E) $$

In the previous discussion of the distributive law, the change of the form of the expressions is used to aid simplification. The final determination of which form to use is made by finding which form requires fewer gates. There are no hard-and-fast rules which may be used to determine which form is more simple.

For our discussion we will consider the more simple form of an expression as having no vinculum extending over more than one letter and having no parentheses.

PROBLEMS: Simplify the following expressions.

1\. $$ AB + \overline{ABC} $$

2\. ABC + AB $$ \overline{C} $$

3\. AB (AE + $$ \overline{B} $$ + $\overline{CA}$ )

1\. $$ AB + C $$

- 2\. AB
- 3\. ABE

The law of absorption is very closely related to the distributive law in that we use the distributive law to show the law of absorption. The law of absorption is shown by

$$ A + AB = A $$

$$ A (A + B) = A $$

If we take

A + AB and factor out an A we have

A(1+B)

= A · 1

= A and also

$$ A(A + B) $$

= AA + AB

= A + AB where we used the distributive law.

Actually, the law of absorption eliminates terms of an expression which are not needed. This may be seen in the following.

In the expression

if A and B each have the value of 1, then the output value is 1 regardless of the value of the term ABC. Therefore, the term ABC is not necessary because the only values which will make ABC equal 1 is for A, B, and C to each have the value of one and we have already agreed the output is 1 if A and B are equal to 1.

When we use the law of absorption to simplify this expression, we have

= AB (C + 1)

= AB

PROBLEMS: Simplify the following expressions.

1\. $$ AB + ABC + ABCD $$

2\. $$ AB + ABC + A $$

3\. $$ AB + CD + ABE $$

- 1\. AB
- 2\. A
- 3\. AB + CD

The law of absorption is also used to simplify expressions of the type

To simplify this expression we write

$$ \overline{\overline{A}} \overline{\overline{A}} \overline{B} = \overline{\overline{A}} (\overline{\overline{A}} + \overline{B}) $$ $$ = A (A + \overline{B}) $$ $$ = A + A \overline{B} $$ $$ = A (1 + \overline{B}) $$ $$ = A $$

Also, to simplify

$$ A (B + C + \overline{A} + \overline{D}) D $$

$$ A (B + C + \overline{A} + \overline{D}) D $$ $$ = A (B + C + AD) D $$ $$ = A D(B + C + AD) $$ $$ = ABD + ACD + AD $$ $$ = AD (B + C + 1) $$ $$ = AD \cdot 1 $$ $$ = AD $$

PROBLEMS: Using any or all of the basic laws discussed, simplify the following expressions.

1\. $$ AB + CD\overline{D} + \overline{BA} $$

4\. ABC $$ (\overline{B} + B) $$

ANSWERS:

- 1\. AB
- 2\. A + B
- 3\. AC
- 4\. ABC

### VEITCH DIAGRAMS

There are many cases in which simplification of an expression is so involved that it becomes impractical to attempt the simplification by algebraic means. This situation may be averted by the use of the Veitch diagram. Veitch diagrams provide a very quick and easy way for finding the simplest logical equation needed to express a given function or expression. A Veitch diagram is a block of squares on which you plot an expression.

As previously mentioned, we will consider an expression as being in simplified form when no vinculum extends over more than one letter and the expression contains no parentheses. This process results in an expression in minterm form. Recall that a minterm is the symbolic product of a given number of variables; that is.

### ABC

is a minterm of three variables and

### ABCD

is a minterm of four variables.

An expression is in minterm form if it is composed only of minterms connected by the operation OR sign. An example of a minterm form expression is

while

$$ AB + C + D(A + C) $$

is not in minterm form.

In order to place any expression in minterm form we need only split or remove vincula, remove parentheses, and simplify within the term. When the expression is in minterm form, further simplification is unnecessary if Veitch diagrams are to be used; that is, to convert the expression

$$ \overline{A + B} + RS $$

to minterm forms, we write

$$ \overline{A + B} + RS $$

$$ = \overline{A}\overline{B} + RS $$

which is in minterm form.

PROBLEMS: Convert the following expressions to minterm form.

- 1\. $A + B + \overline{CD}$
- 2\. $\overrightarrow{ABC} + D(E + F)$
- 3\. $\overrightarrow{AB} + \overrightarrow{CD} + \overrightarrow{EB} + \overrightarrow{BCD} + \overrightarrow{E}$
- 4\. $(AB + C)B + D(E + \overline{D})$

<!-- -->

- 1\. $A + B + \overline{C} + \overline{D}$
- 2\. $\overrightarrow{ABC} + \overrightarrow{DE} + \overrightarrow{DF}$
- 3\. $AB + CD + EB + BC + \overline{D} + \overline{E}$
- 4\. AB + BC + DE

In order to form a Veitch diagram it is necessary to know the number of possible minterms which may be formed from the variables in the expression to be simplified. To determine the number of minterms, raise 2 to the power of the number of variables; that is, if we have three variables, then we have $2^3$ minterms possible.

When we construct a Veitch diagram, there is one square for each minterm. A three-variable Veitch diagram is drawn as and a four-variable Veitch diagram is drawn as

[Figure, page 160]

[Figure, page 161]

[Figure, page 161]

We label a Veitch diagram of eight squares as and to plot $\overline{C}$ we write

[Figure, page 161]

[Figure, page 161]

Notice that half of the squares are assigned to each variable and the other half of the squares are assigned to the complements of the variables. Also, each variable overlaps every other variable and every complement except its own.

When we plot an expression such as A + B, we place an X in every square that is A and in every square that is B; that is,

[Figure, page 161]

When we plot a term such as AB, we plot only the squares common to both A and B; that is, and when we plot a term such as ABC, we write an X in the squares common to all those variables; that is,

[Figure, page 161]

[Figure, page 162]

To plot an entire expression we plot each term on the same diagram. To plot the expression

[Figure, page 162]

PROBLEMS: Plot the following expressions on Veitch diagrams.

1\. $$ BC + A $$

2\. $$ \overline{AC} + \overline{BC} $$

3\. $$ \overline{C}B + A\overline{C} + \overline{B}C + \overline{B}\overline{A} $$

1\.

[Figure, page 162]

2\.

[Figure, page 162]

3\.

[Figure, page 162]

It should be noted that when plotting squares common to variables of a minterm a single variable term occupies four squares, a two-variable term occupies two squares, and a three-variable term occupies one square.

To extract the simplest expression from a Veitch diagram we look for, in order, four plotted squares which may be described by a one-variable term, two plotted squares which may be described by a two-variable term, and then one plotted square described by a three-variable term.

EXAMPLE: Simplify the following expression by use of a Veitch diagram.

$$ \overline{A}BC + \overline{A}B\overline{C} + \overline{A}\overline{B} $$

SOLUTION: First we plot the terms of the expression or a Veitch diagram by writing then we follow the previous instructions and find the single variable term which expresses the plotted squares in as few terms as possible to be $\overline{A}$ . Therefore, the expression

[Figure, page 162]

$$ \bar{A}BC + \bar{A}B\bar{C} + \bar{A}\bar{B} $$

when simplified is

$\bar{\mathbf{A}}$

EXAMPLE: Simplify by Veitch diagram the expression

$$ AB\overline{C} + A\overline{B}\overline{C} $$

SOLUTION: Plot the diagram by writing then express the two plotted squares by the fewest terms possible which is $A\overline{C}$ .

[Figure, page 163]

EXAMPLE: Use the Veitch diagram to simplify the expression

$$ \overrightarrow{ABC} + \overrightarrow{ABC} + \overrightarrow{ABC} + \overrightarrow{ABC} $$

[Figure, page 163]

and the description of the plots in the fewest terms possible is

$$ A\overline{C} + \overline{A}B $$

PROBLEMS: Describe the following Veitch diagrams in as few terms as possible.

1\. \$\begin{array}{c\|ccccccccccccccccccccccccccccccccccc\$

\$\begin{array}{c\|ccccccccccccccccccccccccccccccccccc\$

\$\begin{array}{c\|ccccccccccccccccccccccccccccccccccc\$

ANSWERS:

1\. $$ \overline{B}C + \overline{A}B\overline{C} $$

$$ 2. \bar{C} $$

3\.

3\. $$ AB + \overline{A}\overline{C} $$

When describing the plotted Veitch diagram, you should determine whether any plotted squares could be described twice. If so, this will, in many cases, result in the simplest description.

EXAMPLE: Describe the following Veitch diagram in as few variables in each term as possible.

[Figure, page 164]

SOLUTION: We could consider the plots as shown and write

[Figure, page 164]

then the description would be

$$ \overline{C} $$ + BC

If we could consider the plots as

[Figure, page 164]

then the description would be

$$ B + \overline{C} $$

which is more simple than $\overline{C}$ + BC because of fewer variables in one term.

PROBLEMS: Describe the following diagrams by the simplest expression possible.

1\.

[Figure, page 164]

2\.

[Figure, page 164]

3\.

[Figure, page 165]

- 1\. $\overline{B} + \overline{C}$
- 2\. A + B + C
- 3\. $\overline{AC} + \overline{BC} + \overline{ABC}$

At this point it should be obvious that in order to simplify a Boolean expression by use of the Veitch diagram process it is necessary to proceed as follows:

- 1\. Write the expression in minterm form.
- 2\. Plot a Veitch diagram for the variables involved.
- 3\. Extract the simplest expression from the diagram.

EXAMPLE: Simplify the following expression by use of a Veitch diagram.

$$ AB + C + \overline{C}(\overline{A}B + \overline{A}\overline{B}) $$

SOLUTION: Employ step (1) and write

$$ AB+C+\overline{C}(\overline{A}B+\overline{A}\overline{B}) = AB+C+\overline{A}B\overline{C}+\overline{A}B\overline{C} $$

Follow step (2) and write then extract the simplest expression from the plotted Veitch diagram to find

[Figure, page 165]

$$ \ddot{A} + B + C $$

EXAMPLE: Simplify the expression

$$ AB + \overline{B} \overline{C} + A\overline{C} $$

by use of the Veitch diagram then extract the expression

[Figure, page 165]

$$ \overline{B} $$ $\overline{C}$ + AB

To understand the power of the Veitch diagram method of simplification, the reader should attempt the simplification of $AB + \overline{B} \overline{C} + A\overline{C}$ by the use of the laws of Boolean algebra.

In the event that an expression contains four variables, we must determine the number of squares of the Veitch diagram by using $2^n$ where n is the number of variables. This results in 16 squares. We label the Veitch diagram as

[Figure, page 165]

The same process is followed with 16 squares as was followed with 8 squares. The difference is that with 16 squares a single variable has 8 squares assigned, a two-variable term has 4 squares assigned, a three-variable term has 2 squares assigned, and a four-variable term is described by a single square.

To plot the expression

$$ A + \overline{B} + C + \overline{D} $$

[Figure, page 166]

and to plot the expression

$$ \overline{A}BC + BCD + A\overline{C}D $$

[Figure, page 166]

PROBLEMS: Plot the following expressions on a Veitch diagram.

- 1\. B + D
- 2\. $\bar{A} B + \bar{C} \bar{D}$
- 3\. $A B \overline{D} + B \overline{C} \overline{D} + A C D$
- 4\. $\overline{A} \overline{B} C D + A B \overline{C} \overline{D} + A B C D$

ANSWERS:

1\. \$\begin{array}{c\|ccccccccccccccccccccccccccccccccccc\$

C

$\overline{\mathbf{c}}$

$\bar{c}$

[Figure, page 166]

3\. \$\begin{array}{c\|ccccccccccccccccccccccccccccccccccc\$

[Figure, page 167]

When extracting the simplest expression from a 16 square Veitch diagram, we use the same principles that we used on an 8 square diagram. The difference is that we now look for the following:

- 1\. Eight plotted squares described by a one-variable term.
- 2\. Four plotted squares described by a two-variable term.
- 3\. Two plotted squares described by a three-variable term.
- 4\. One plotted square described by a four-variable term.

The following are examples of Veitch diagrams to illustrate patterns which should be recognized. Generally these patterns are formed by either adjacent squares or squares on the opposite ends of rows or columns.

Examples of squares at opposite ends of rows or columns are shown in figure 8-1.

Examples of adjacent squares are shown in figure 8-2.

[Figure, page 167]

Figure 8-1.—Squares at opposite ends of rows or columns.

[Figure, page 168]

Figure 8-2.—Adjacent squares.

PROBLEMS: Describe the following plots as simply as possible.

1\.

[Figure, page 168]

2,

[Figure, page 168]

ANSWERS:

1\. $$ \overline{B} D + \overline{A} D $$

2\. $$ \overline{D} $$ $\overline{C}$ + B $\overline{D}$ + $\overline{A}\overline{C}$

When we are faced with a five-variable expression, we use $2^5$ squares. We label the Veitch diagram as

[Figure, page 168]

In the 32 square diagram we find a one-variable term described by 16 squares, a two-variable term described by 8 squares, a three-variable term by 4 squares, a four-variable term by 2 squares, and a five-variable term by 1 square.

To plot the expression

[Figure, page 169]

In order to simplify an expression using a Veitch diagram, we follow the same procedure as before; that is, to simplify the expression

$$ E(AC + B\overline{C}) + \overline{B + C + D + E} $$ $$ + C(BE + A\overline{B} + \overline{A + B + D + E}) + \overline{\overline{A} + \overline{B} + \overline{C}} $$

we use the laws of Boolean algebra to write the minterm expression

$$ EAC + EB\overline{C} + \overline{B}\overline{C}\overline{D}\overline{E} + CBE $$ $$ + CA\overline{B} + C\overline{A}\overline{B}\overline{D}\overline{E} + ABC $$

then plot the Veitch diagram as

[Figure, page 169]

We then extract the simplest expression, as

$$ BE + AC + \vec{B} \vec{D} \vec{E} $$

### BOOLEAN EXPRESSIONS AND LOGIC DIAGRAMS

The previous sections have dealt with simplification of expressions, plotting Veitch diagrams, and extracting the simplest expressions from Veitch diagrams. In order to see the total value of these functions, we will determine their results by the step-by-step application of simplification.

If we have the expression

$$ B + (A + \overline{C})(\overline{A} + C) + \overline{A + C} + AB\overline{C} $$

we may draw the logic diagram

[Figure, page 169]

We may question whether this diagram is constructed using the fewest gates possible. To determine this, we employ the laws of Boolean algebra to change the given expression to minterm form. We write

$$ \overline{B + (A + \overline{C})(\overline{A} + C)} + \overline{A + C} + AB\overline{C} $$ $$ = \overline{BAC} + \overline{BAC} + \overline{AC} + AB\overline{C} $$

then plot these terms on a Veitch diagram as and upon extracting the simplest expression from the plotted squares, we find it to be

[Figure, page 170]

$$ \overline{A} \overline{B} + \overline{C} $$

Our next step is to draw the logic diagram for

$$ \overline{A} \overline{B} + \overline{C} $$

which is

[Figure, page 170]

Another example of this technique of simplification is given using the logic diagram which is identified by the expression

[Figure, page 170]

$$ \frac{(\overline{A} + \overline{B} + \overline{C})(\overline{A}B + \overline{D})(B + D + \overline{C})}{(A + \overline{B} + C + \overline{D})(\overline{AC} + \overline{BD})} $$

When written in minterm form, this is $ABC + AD + \overline{B}D + \overline{B}\overline{D}C + \overline{A}B\overline{C}D + AC + BD$ and when plotted, it appears as

[Figure, page 170]

Simplification of these squares results in $D + C \overline{D} \overline{B} + ABC \overline{D}$

This may be further simplified as which has the logic diagram of

[Figure, page 171]

[Figure, page 171]

While matrix theory, developed in 1858, has many diverse applications, we will direct our discussion toward the objective of solving systems of linear equations.

### TERMINOLOGY

We define a matrix as any rectangular array of numbers. We can consider the entries in a table of trigonometric functions as forming a matrix. Also, the entries in a magic square form a matrix. Examples of matrices may be formed from the coefficients and constants of a system of linear equations; that is,

$$ 2x - 4y = 7 $$ $$ 3x + y = 16 $$

can be written

$$ \begin{bmatrix} 2 - 4 & 7 \\ 3 & 1 & 16 \end{bmatrix} $$

Notice that we use brackets to enclose the matrix. We could also use double lines; that is,

$$ \begin{vmatrix} 2 - 4 & 7 \\ 3 & 1 & 16 \end{vmatrix} $$

The numbers used in the matrix are called elements. In the example given we have three columns and two rows. The number of rows and columns are used to determine the dimensions of the matrix. In our example the dimensions of the matrix is $2 \times 3$ . In general, the dimensions of a matrix which has m rows and n columns is called an $m \times n$ matrix.

There may occur a matrix with only a row or column in which case it is called either a row or a column matrix. A matrix which has the same number of rows as columns is called a square matrix. Examples of matrices and their dimensions are as follows:

$$ \begin{bmatrix} 1 & 7 & 6 \\ 2 & 4 & 8 \end{bmatrix} 2 \times 3 $$

$$ \begin{bmatrix} 1 & 7 \\ 6 & 2 \\ 3 & 5 \end{bmatrix} \quad 3 \times 2 $$ $$ \begin{bmatrix} 2 & 1 \\ 7 & 6 \end{bmatrix} \quad 2 \times 2 \text{ or square} $$ $$ \begin{bmatrix} 3 \\ 2 \\ 1 \end{bmatrix} \quad 3 \times 1 \text{ or column} $$ $$ \begin{bmatrix} 3 & 2 & 1 \end{bmatrix} \quad 1 \times 3 \text{ or row} $$

We will use capital letters, as we did with sets, to describe matrices. We will also include subscripts to give the dimensions; that is,

$$ A = \begin{bmatrix} 1 & 3 & 2 \\ 7 & 6 & 5 \end{bmatrix} $$

is the matrix designated by $\mathbf{A}_{2\mathbf{x}3}$ .

If the situation arises where all of the entries of a matrix are zeros, we call this a zero matrix. The letter we use for a zero matrix is 0. We also include the dimensions; that is, the matrix

has the designation $0_{3x2}$ .

We state that two matrices are equal if and only if they have the same dimensions and their corresponding elements are equal. The elements may have a different appearance such as

$$ \begin{bmatrix} 0 & 1 \\ 2 & 4 \end{bmatrix} \text{ or } \begin{bmatrix} 0 & \frac{1}{1} \\ \frac{6}{3} & 4 \end{bmatrix} $$

but the matrices are equal.

Following are examples of matrices which are equal and matrices which are not equal:

$$ \begin{bmatrix} 0 & 2 \\ 4 & 5 \end{bmatrix} = \begin{bmatrix} 0 & 2 \\ 4 & 5 \end{bmatrix} $$

$$ \begin{bmatrix} 1 & -3 \\ 4 & 7 \end{bmatrix} = \begin{bmatrix} \frac{2}{2} & -\frac{6}{2} \\ 4 & 7 \end{bmatrix} $$

$$ \begin{bmatrix} 1 & 2 & 3 \\ 4 & 7 & 9 \end{bmatrix} \neq \begin{bmatrix} 1 & 2 & 3 \\ 5 & 7 & 9 \end{bmatrix} $$ $$ \begin{bmatrix} 0 & 1 \\ 1 & 2 \end{bmatrix} \neq \begin{bmatrix} 0 & 2 \\ 1 & 1 \end{bmatrix} $$

If we interchange rows and columns of a matrix, we form what is called the transpose of the original matrix. We designate the transpose of matrix B as $B^T$ ; that is, if

$$ B_{2x3} = \begin{bmatrix} 3 & 4 & 7 \\ 5 & 6 & 9 \end{bmatrix} $$

$$ \mathbf{B}^{\mathbf{T}} = \begin{bmatrix} 3 & 5 \\ 4 & 6 \\ 7 & 9 \end{bmatrix} $$

PROBLEMS: Give the dimensions of the following matrices.

1\. $$ \begin{bmatrix} 1 & 2 & 3 \\ 7 & 8 & 9 \end{bmatrix} $$

$$ 2. \begin{bmatrix} 1 & 1 \\ 3 & 2 \\ 2 & 3 \end{bmatrix} $$

$$ 3. \quad \begin{bmatrix} 1 & 2 \\ 2 & 3 \end{bmatrix} $$

ANSWERS:

- 1\. 2 x 3
- 2\. 3 x 2
- 3\. 2 x 2 (square)

PROBLEMS: Give the dimensions of the transpose of the previous problem matrices.

- 1\. 3 x 2
- 2\. 2 x 3
- 3\. $2 \times 2$ (square)

Since two matrices are equal if they have the same corresponding elements, we may find an unknown element of one matrix if we know the elements of an equal matrix; that is, if

$$ \begin{bmatrix} 0 & 3 & 2 \\ 1 & 7 & 9 \end{bmatrix} = \begin{bmatrix} 0 & 3 & 2 \\ x & 7 & 9 \end{bmatrix} $$

then x = 1

PROBLEMS: Find the unknown elements in the following equal matrices.

1\. $$ \begin{bmatrix} x & 2 & 3 \\ 7 & 9 & y \end{bmatrix} = \begin{bmatrix} 1 & 2 & 3 \\ 7 & 9 & 10 \end{bmatrix} $$

$$ 2. \begin{bmatrix} 1 & x \\ y & 2 \\ 7 & 11 \end{bmatrix} = \begin{bmatrix} z & 6 \\ 5 & 2 \\ 7 & 11 \end{bmatrix} $$

3\. $$ \begin{bmatrix} 0 & x \\ y & z \\ 2 & 3 \end{bmatrix} = \begin{bmatrix} 0 & 1 \\ 4 & 7 \\ 2 & 3 \end{bmatrix} $$

- 1\. x = 1
  - y = 10
- 2\. x = 6
  - y = 5

  <!-- -->

  - z = 1
- 3\. x = 1
  - y = 4

  <!-- -->

  - z = 7

PROBLEMS: Write the transpose of the following matrices.

$$ 1. \begin{bmatrix} 0 \\ 1 \\ 2 \end{bmatrix} $$

$$ 2. \begin{bmatrix} 3 & 7 & x \\ 2 & 9 & 11 \end{bmatrix} $$

3\. $$ \begin{bmatrix} x & y \\ z & w \end{bmatrix} $$

2\. $$ \begin{bmatrix} 3 & 2 \\ 7 & 9 \\ x & 11 \end{bmatrix} $$

3\. $$ \begin{bmatrix} x & z \\ y & w \end{bmatrix} $$

### ADDITION AND SCALAR MULTIPLICATION

We may add only matrices which have the same dimensions. To add matrices we add the corresponding elements and form the sum as a matrix of the same dimension as those added.

EXAMPLE: Add the matrices A and B if

$$ \mathbf{A} = \begin{bmatrix} 6 & 2 & 7 \\ -1 & 3 & 0 \end{bmatrix} $$

$$ B = \begin{bmatrix} 2 & 1 & 3 \\ 0 & -3 & 6 \end{bmatrix} $$

$$ \begin{bmatrix} 6 & 2 & 7 \\ -1 & 3 & 0 \end{bmatrix} + \begin{bmatrix} 2 & 1 & 3 \\ 0 & -3 & 6 \end{bmatrix} $$ $$ = \begin{bmatrix} 6 + 2 & 2 + 1 & 7 + 3 \\ -1 + 0 & 3 - 3 & 0 + 6 \end{bmatrix} $$ $$ = \begin{bmatrix} 8 & 3 & 10 \\ -1 & 0 & 6 \end{bmatrix} $$

When we add the zero matrix to any matrix, we find the zero matrix is the identity element for addition; that is,

$$ \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix} + \begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix} $$ $$ = \begin{bmatrix} 1 + 0 & 2 + 0 \\ 3 + 0 & 4 + 0 \end{bmatrix} $$ $$ = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix} $$

Also, in addition of numbers we know that a number plus its negative (additive inverse) equals zero; that is,

$$ (3) + (-3) = 0 $$

This also holds for matrix addition. To form the negative (additive inverse) of a matrix, we write the matrix with the sign of each element changed; that is, if

$$ A_{2x3} = \begin{bmatrix} 1 & 3 & 5 \\ -2 & 6 & 7 \end{bmatrix} $$

then its additive inverse is

$$ -A_{2x3} = \begin{bmatrix} -1 & -3 & -5 \\ 2 & -6 & -7 \end{bmatrix} $$

$$ \begin{bmatrix} 1 & 3 & 5 \\ -2 & 6 & 7 \end{bmatrix} + \begin{bmatrix} -1 & -3 & -5 \\ +2 & -6 & -7 \end{bmatrix} $$ $$ = \begin{bmatrix} 1 & -1 & 3 & -3 & 5 & -5 \\ -2 & +2 & 6 & -6 & 7 & -7 \end{bmatrix} $$ $$ = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix} $$

By subtraction of matrices we mean the addition of the additive inverse of the subtrahend; that is,

$$ A_{2x2} - B_{2x2} $$

is the same as

$$ A_{2x2} + (-B_{2x2}) $$

EXAMPLE: Subtract $\mathbf{B}_{3\mathbf{x}2}$ from $\mathbf{A}_{3\mathbf{x}2}$ if

$$ \mathbf{A} = \begin{bmatrix} 1 & 2 \\ 5 & 6 \\ 7 & 3 \end{bmatrix} $$

$$ B = \begin{bmatrix} 0 & 1 \\ 2 & 7 \\ 6 & 3 \end{bmatrix} $$

$$ B = \begin{bmatrix} 0 & 1 \\ 2 & 7 \\ 6 & 3 \end{bmatrix} $$

$$ -B = \begin{bmatrix} -0 & -1 \\ -2 & -7 \\ -6 & -3 \end{bmatrix} $$

$$ A - B = A + (-B) $$

$$ \begin{bmatrix} 1 & 2 \\ 5 & 6 \\ 7 & 3 \end{bmatrix} + \begin{bmatrix} -0 & -1 \\ -2 & -7 \\ -6 & -3 \end{bmatrix} $$ $$ = \begin{bmatrix} 1 & -0 & 2 & -1 \\ 5 & -2 & 6 & -7 \\ 7 & -6 & 3 & -3 \end{bmatrix} $$ $$ = \begin{bmatrix} 1 & 1 \\ 3 & -1 \\ 1 & 0 \end{bmatrix} $$

PROBLEMS: Carry out the indicated operations.

1\. $$ \begin{bmatrix} 3 & 1 \\ 2 & 0 \end{bmatrix} + \begin{bmatrix} 1 & 2 \\ 1 & -3 \end{bmatrix} $$

$$ 2. \begin{bmatrix} 3 \\ 2 \\ 1 \end{bmatrix} + \begin{bmatrix} 7 \\ 6 \\ 1 \end{bmatrix} $$

3\. \[1 3 7\] - \[2 3 2\]

$$ 4. \begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix} - \begin{bmatrix} 0 & 2 \\ 1 & -1 \end{bmatrix} $$

ANSWERS:

1\. $$ \begin{bmatrix} 4 & 3 \\ 3 & -3 \end{bmatrix} $$

$$ 2. \begin{bmatrix} 10 \\ 8 \\ 2 \end{bmatrix} $$

3\. \[-1 0 5\]

$$ 4. \begin{bmatrix} 0 & -1 \\ 0 & 2 \end{bmatrix} $$

When solving an equation, in algebra, we isolate the unknown and combine the remainder of the equation; that is, to find the value of x in

$$ x + 3 = 7 $$

we add the additive inverse of three to each side of the equation to find

$$ x + 3 + (-3) = 7 + (-3) $$

$$ x = 7 + (-3) $$ $$ x = 4 $$

In dealing with matrices we use the same approach; that is, to solve for the variable matrix in

$$ \begin{bmatrix} a & b \\ c & d \end{bmatrix} + \begin{bmatrix} 3 & 2 \\ -1 & 0 \end{bmatrix} = \begin{bmatrix} 7 & 6 \\ 2 & 1 \end{bmatrix} $$

we first add the additive inverse of

$$ \begin{bmatrix} 3 & 2 \\ -1 & 0 \end{bmatrix} $$

to each side to find

$$ \begin{bmatrix} a & b \\ c & d \end{bmatrix} + \begin{bmatrix} 3 & 2 \\ -1 & 0 \end{bmatrix} + \begin{bmatrix} -3 & -2 \\ +1 & 0 \end{bmatrix} = \begin{bmatrix} 7 & 6 \\ 2 & 1 \end{bmatrix} + \begin{bmatrix} -3 & -2 \\ +1 & 0 \end{bmatrix} $$

$$ \begin{bmatrix} \mathbf{a} & \mathbf{b} \\ \mathbf{c} & \mathbf{d} \end{bmatrix} + \begin{bmatrix} \mathbf{0} & \mathbf{0} \\ \mathbf{0} & \mathbf{0} \end{bmatrix} = \begin{bmatrix} \mathbf{7} & \mathbf{6} \\ \mathbf{2} & \mathbf{1} \end{bmatrix} + \begin{bmatrix} -3 & -2 \\ \mathbf{1} & \mathbf{0} \end{bmatrix} $$

$$ \begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{bmatrix} 4 & 4 \\ 3 & 1 \end{bmatrix} $$

There are two types of multiplication when dealing with matrices. The first is multiplication of a matrix by a constant (scalar). The other is the multiplication of one matrix by another matrix.

When multiplying a matrix by a scalar, we write scalar K times matrix A

$$ K = 3 $$

$$ A = \begin{bmatrix} 2 & 3 \\ 1 & 7 \end{bmatrix} $$

is

$$ K\begin{bmatrix} 2 & 3 \\ 1 & 7 \end{bmatrix} $$

Every element of A is multiplied by K such that

$$ K \begin{bmatrix} 2 & 3 \\ 1 & 7 \end{bmatrix} $$ $$ = \begin{bmatrix} K2 & K3 \\ K1 & K7 \end{bmatrix} $$

and K = 3; therefore

$$ \begin{bmatrix} K2 & K3 \\ K1 & K7 \end{bmatrix} = \begin{bmatrix} 6 & 9 \\ 3 & 21 \end{bmatrix} $$

PROBLEMS: Multiply each matrix by the given scalar.

1\. $$ \begin{bmatrix} 3 \\ 1 \\ 0 \end{bmatrix}, K = 7 $$

2\. $$ [1, 7, x], K = 2 $$

3\. $$ \begin{bmatrix} 0 & 2 & 3 \\ 1 & 3 & 7 \end{bmatrix} $$ , K = 6

$$ 4. \ 6 \begin{bmatrix} 2 & 1 \\ 3 & 1 \end{bmatrix} $$

ANSWERS:

$$ 1. \begin{bmatrix} 21 \\ 7 \\ 0 \end{bmatrix} $$

3\. $$ \begin{bmatrix} 0 & 12 & 18 \\ 6 & 18 & 42 \end{bmatrix} $$

$$ 4. \begin{bmatrix} 12 & 6 \\ 18 & 6 \end{bmatrix} $$

In order to explain the multiplication of one matrix by another matrix we use the example

$$ \begin{bmatrix} a & b \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} $$

and state that the product is

$$ ax + by $$

Another example is

$$ \begin{bmatrix} a & b \\ c & d \end{bmatrix} \cdot \begin{bmatrix} w & x \\ y & z \end{bmatrix} = \begin{bmatrix} aw + by & ax + bz \\ cw + dy & cx + dz \end{bmatrix} $$

The element aw + by in the product matrix is found by multiplying each element in the first row of the first matrix by the corresponding element in the first column of the second matrix.

The element in the second row and first column of the product matrix is found by multiplying each element in the second row of the first matrix by the corresponding element in the first column of the second matrix.

The following examples should clarify matrix multiplication.

**EXAMPLE:** Multiply

$$ \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix} \cdot \begin{bmatrix} a & b \\ c & d \end{bmatrix} $$

$$ \begin{bmatrix} 1a + 2c & 1b + 2d \\ 3a + 4c & 3b + 4d \end{bmatrix} $$

EXAMPLE: Multiply

$$ \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix} \cdot \begin{bmatrix} 3 & 5 \\ 0 & 6 \end{bmatrix} $$

$$ \begin{bmatrix} (1 \times 3) + (2 \times 0) & (1 \times 5) + (2 \times 6) \\ (3 \times 3) + (4 \times 0) & (3 \times 5) + (4 \times 6) \end{bmatrix} $$ $$ = \begin{bmatrix} 3 + 0 & 5 + 12 \\ 9 + 0 & 15 + 24 \end{bmatrix} $$ $$ = \begin{bmatrix} 3 & 17 \\ 9 & 39 \end{bmatrix} $$

**EXAMPLE:** Multiply

$$ \begin{bmatrix} 1 & 2 & 3 \end{bmatrix} \cdot \begin{bmatrix} 3 \\ 4 \\ 0 \end{bmatrix} $$

$$ [(1 \times 3) + (2 \times 4) + (3 \times 0)] $$ = \[3 + 8 + 0\] = \[11\]

If two matrices are to be multiplied together, each row in the first matrix must have the same number of elements as each column of the second matrix.

If the left matrix is an $n \times 3$ matrix, the right matrix must be a $3 \times m$ . The product matrix will then be an $n \times m$ matrix.

It should be noted that generally matrix multiplication is not commutative. This is shown by the following:

**EXAMPLE:** Multiply

$$ \begin{bmatrix} 3 & 2 \\ 1 & 0 \end{bmatrix} \cdot \begin{bmatrix} 2 & 1 \\ 1 & 4 \end{bmatrix} $$

$$ \begin{bmatrix} 2 & 1 \\ 1 & 4 \end{bmatrix} \cdot \begin{bmatrix} 3 & 2 \\ 1 & 0 \end{bmatrix} $$

$$ \begin{bmatrix} 3 & 2 \\ 1 & 0 \end{bmatrix} \cdot \begin{bmatrix} 2 & 1 \\ 1 & 4 \end{bmatrix} $$ $$ = \begin{bmatrix} (3 \times 2) + (2 \times 1) & (3 \times 1) + (2 \times 4) \\ (1 \times 2) + (0 \times 1) & (1 \times 1) + (0 \times 4) \end{bmatrix} $$ $$ = \begin{bmatrix} 8 & 11 \\ 2 & 1 \end{bmatrix} $$

and then write

$$ \begin{bmatrix} 2 & 1 \\ 1 & 4 \end{bmatrix} \cdot \begin{bmatrix} 3 & 2 \\ 1 & 0 \end{bmatrix} $$ $$ = \begin{bmatrix} (2 \times 3) + (1 \times 1) & (2 \times 2) + (1 \times 0) \\ (1 \times 3) + (4 \times 1) & (1 \times 2) + (4 \times 0) \end{bmatrix} $$ $$ = \begin{bmatrix} 7 & 4 \\ 7 & 2 \end{bmatrix} $$

which is different from the first product. Since multiplication of matrices is not commutative, we must define multiplication as being either right or left multiplication; that is, xy means left multiplication of y by x, and it also means right multiplication of x by y. Therefore, we find if we are to multiply x by y we have two products to choose from; that is, if

$$ \mathbf{x} = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix} $$

$$ y = \begin{bmatrix} 3 & 2 \\ 1 & 6 \end{bmatrix} $$

then.

$$ \mathbf{x}\mathbf{y} = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix} \cdot \begin{bmatrix} 3 & 2 \\ 1 & 6 \end{bmatrix} = \begin{bmatrix} 5 & 14 \\ 13 & 30 \end{bmatrix} $$

$$ \mathbf{y}_{\mathbf{X}} = \begin{bmatrix} 3 & 2 \\ 1 & 6 \end{bmatrix} \cdot \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix} = \begin{bmatrix} 9 & 14 \\ 19 & 26 \end{bmatrix} $$

The identity matrices for multiplication are those square matrices which have the elements which form the diagonal from upper left to lower right equal 1 while all other entries are equal to 0; that is, the matrix

$$ \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} $$

is the 2x2 identity matrix for multiplication. If we multiply

$$ \begin{bmatrix} 3 & 4 \\ 5 & 6 \end{bmatrix} \cdot \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} $$

we find the product to be

$$ \begin{bmatrix} 3 & 4 \\ 5 & 6 \end{bmatrix} $$

PROBLEMS: Multiply

1\. $$ [1 \ 3 \ 7] \cdot \begin{bmatrix} 2 \\ 3 \\ 1 \end{bmatrix} $$

$$ 2. \begin{bmatrix} 3 & -2 \\ 1 & -6 \end{bmatrix} \cdot \begin{bmatrix} 2 & 1 \\ 3 & 2 \end{bmatrix} $$

$$ 3. \ \begin{bmatrix} 3 & 2 \\ 1 & 1 \end{bmatrix} \cdot \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} $$

$$ 4. \quad \begin{bmatrix} -2 & 1 \\ -4 & 2 \end{bmatrix} \cdot \begin{bmatrix} 2 & 3 \\ 4 & 6 \end{bmatrix} $$

ANSWERS:

1\. \[18\]

$$ 2. \begin{bmatrix} 0 & -1 \\ -16 & -11 \end{bmatrix} $$

3\. $$ \begin{bmatrix} 3 & 2 \\ 1 & 1 \end{bmatrix} $$

4\. $$ \begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix} $$

Notice that problem number four infers that when xy equals zero, it is not necessary for either x or y to be zero.

We also make the statement that the distributive laws

$$ Ax + Ay = A(x + y) $$

$$ xA + yA = (x + y)A $$

hold as does the associative law

$$ A(BC) = (AB)C $$

### DETERMINANT FUNCTION

We may evaluate a square 2x2 matrix and associate the matrix with a real number by adding the product of the elements on one diagonal to the negative of the product of the elements on the other diagonal; that is,

may be associated with aD - Bc. We call this number the determinant of the matrix. NOTE: This procedure applies to second-order determinants only. The determinant function of matrix A is given by $\delta(A)$ .

EXAMPLE: If

$$ A = \begin{bmatrix} -5 & 1 \\ 3 & 2 \end{bmatrix} $$

find $\delta(A)$

$$ \delta(A) = (-5 \times 2) - (3 \times 1) $$ $$ = -10 - 3 $$ $$ = -13 $$

We may find the determinant of any square matrix of any dimension. If we have

$$ \mathbf{A} = \begin{bmatrix} 2' & 3 & 1 \\ 4 & 5 & 2 \\ 1 & 1 & 6 \end{bmatrix} $$

then to find $\delta(A)$ we follow the pattern of to find the first set of diagonals and write

[Figure, page 179]

$$ 2 \cdot 5 \cdot 6 + 4 \cdot 1 \cdot 1 + 1 \cdot 2 \cdot 3 $$

We next follow the pattern of to find the set of diagonals which are to be subtracted from the first set. We write

[Figure, page 179]

$$ 1 \cdot 5 \cdot 1 + 3 \cdot 4 \cdot 6 + 2 \cdot 1 \cdot 2 $$

and then

$$ (2 \cdot 5 \cdot 6 + 4 \cdot 1 \cdot 1 + 1 \cdot 2 \cdot 3) $$ $$ - (1 \cdot 5 \cdot 1 + 3 \cdot 4 \cdot 6 + 2 \cdot 1 \cdot 2) $$ $$ = (60 + 4 + 6) - (5 + 72 + 4) $$ $$ = 70 - 81 $$ $$ = -11 $$

which is the determinant of A. Therefore, if

$$ \mathbf{A} = \begin{bmatrix} 2 & 3 & 1 \\ 4 & 5 & 2 \\ 1 & 1 & 6 \end{bmatrix} $$

$$ \delta(A) = -11 $$

NOTE: This pattern applies to third-order determinants only.

In some cases we do not evaluate a matrix to find the determinant but merely write the matrix elements and enclose them by vertical bars; that is, if

$$ \mathbf{A} = \begin{bmatrix} \mathbf{a} & \mathbf{b} & \mathbf{c} \\ \mathbf{d} & \mathbf{e} & \mathbf{f} \\ \mathbf{g} & \mathbf{h} & \mathbf{i} \end{bmatrix} $$

$$ \delta(A) = \begin{vmatrix} a & b & c \\ d & e & f \\ g & h & i \end{vmatrix} $$

The order of the determinant is determined by the number of elements in any row or column. In this case the order of the determinant is three.

In the preceding example we may write $\delta(A)$ in the form of

$$ (aei + bfg + cdh) - (ceg + bdi + afh) $$

PROBLEMS: Find the determinants of the following matrices.

1\. $$ \begin{bmatrix} 3 & 2 \\ -1 & 2 \end{bmatrix} $$

$$ 2. \begin{bmatrix} 3 & 4 \\ 5 & 6 \end{bmatrix} $$

$$ 3. \begin{bmatrix} 1 & 3 & 2 \\ 1 & 1 & 4 \\ 1 & 1 & 2 \end{bmatrix} $$

- 1\. 8
- 2\. -2
- 3\. 4

### INVERSE OF A MATRIX

When we multiply two matrices together and find that the product is the multiplicative identity, we say that one of the matrices is the inverse of the other. This is similar to arithmetic in which

$$ \frac{1}{a} \cdot \frac{a}{1} = 1 $$

and we find $\frac{1}{a}$ is the inverse of a. Notice that this holds as long as "a" does not equal zero. This same requirement is made with matrices; that is, a matrix has an inverse as long as the determinant of the matrix is not equal to zero.

If we multiply the matrices A and B where

$$ A = \begin{bmatrix} 2 & 3 \\ 1 & 2 \end{bmatrix} $$

$$ B = \begin{bmatrix} 2 & -3 \\ -1 & 2 \end{bmatrix} $$

we find

$$ \begin{bmatrix} 2 & 3 \\ 1 & 2 \end{bmatrix} \cdot \begin{bmatrix} 2 & -3 \\ -1 & 2 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} $$

therefore the matrix A is the inverse of matrix B and matrix B is the inverse of matrix A.

Generally, to designate an inverse of a matrix we write, if

$$ A = \begin{bmatrix} a & b \\ c & d \end{bmatrix} $$

then the inverse of A is

$$ A^{-1} = \frac{1}{\delta(A)} \begin{bmatrix} d & -b \\ -c & a \end{bmatrix} $$

The reason for multiplying by $\frac{1}{\delta(A)}$ is shown by the following example.

EXAMPLE: Find the inverse of matrix A if

$$ A = \begin{bmatrix} 2 & 3 \\ 4 & 1 \end{bmatrix} $$

SOLUTION: Interchange the 1 and 2 and then change the signs of 3 and 4. Write

$$ \begin{bmatrix} 1 & -3 \\ -4 & 2 \end{bmatrix} $$

If we now multiply

$$ \begin{bmatrix} 2 & 3 \\ 4 & 1 \end{bmatrix} \cdot \begin{bmatrix} 1 & -3 \\ -4 & 2 \end{bmatrix} $$

we find the product to be

$$ \begin{bmatrix} 2 - 12 & -6 + 6 \\ 4 - 4 & -12 + 2 \end{bmatrix} $$ $$ = \begin{bmatrix} -10 & 0 \\ 0 & -10 \end{bmatrix} $$

In order to make this product equal the multiplicative inverse, we multiply by $\frac{1}{-10}$ which gives

$$ \frac{1}{-10} \begin{bmatrix} -10 & 0 \\ 0 & -10 \end{bmatrix} $$ $$ = \begin{bmatrix} \frac{-10}{-10} & 0 \\ 0 & \frac{-10}{-10} \end{bmatrix} $$ $$ = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} $$

Also notice that the determinant $\delta(A)$ of

$$ \begin{bmatrix} 2 & 3 \\ 4 & 1 \end{bmatrix} $$

is

$$ (2) - (12) = -10 $$

We may now write the general formula for the inverse of a matrix A as follows. If

$$ \mathbf{A} = \begin{bmatrix} \mathbf{a} & \mathbf{b} \\ \mathbf{c} & \mathbf{d} \end{bmatrix} $$

$$ A^{-1} = \frac{1}{\delta(A)} \begin{bmatrix} d & -b \\ -c & a \end{bmatrix} $$

EXAMPLE: Find the inverse of matrix A if

$$ \mathbf{A} = \begin{bmatrix} 5 & 6 \\ 4 & 3 \end{bmatrix} $$

$$ A^{-1} = \frac{1}{\delta(A)} \begin{bmatrix} 3 & -6 \\ -4 & 5 \end{bmatrix} $$

$$ \delta(A) = 15 - 24 $$ = -9

$$ A^{-1} = \frac{1}{-9} \begin{bmatrix} 3 & -6 \\ -4 & 5 \end{bmatrix} $$ $$ = \begin{bmatrix} -\frac{3}{9} & \frac{2}{3} \\ \frac{4}{9} & -\frac{5}{9} \end{bmatrix} $$ $$ = \begin{bmatrix} -\frac{1}{3} & \frac{2}{3} \\ \frac{4}{9} & -\frac{5}{9} \end{bmatrix} $$

To verify this we write

$$ \begin{bmatrix} 5 & 6 \\ 4 & 3 \end{bmatrix} \cdot \begin{bmatrix} -\frac{1}{3} & \frac{2}{3} \\ \frac{4}{9} & -\frac{5}{9} \end{bmatrix} $$ $$ = \begin{bmatrix} -\frac{5}{3} + \frac{24}{9} & \frac{10}{3} - \frac{30}{9} \\ -\frac{4}{3} + \frac{12}{9} & \frac{8}{3} - \frac{15}{9} \end{bmatrix} $$ $$ = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} $$

PROBLEMS: Find the inverse of the following matrices.

1\. $$ \begin{bmatrix} 2 & 3 \\ 1 & 2 \end{bmatrix} $$

$$ 2. \quad \begin{bmatrix} 1 & 2 \\ -1 & 3 \end{bmatrix} $$

3\. $$ \begin{bmatrix} 4 & 5 \\ 0 & 1 \end{bmatrix} $$

ANSWERS:

1\. $$ \begin{bmatrix} 2 & -3 \\ -1 & 2 \end{bmatrix} $$

2\. $$ \begin{bmatrix} \frac{3}{5} & -\frac{2}{5} \\ \frac{1}{5} & \frac{1}{5} \end{bmatrix} $$

3\. $$ \begin{bmatrix} \frac{1}{4} & -\frac{5}{4} \\ 0 & 1 \end{bmatrix} $$

### DETERMINANTS

We have previously determined that the difference between a matrix and a determinant is that a matrix is an array of numbers and a determinant represents a particular number. When we found the particular number a determinant represented, we called this operation "expanding the determinant"; that is, to expand the determinant

$$ (1 \cdot 1 \cdot 3 + 4 \cdot 6 \cdot 1 + 3 \cdot 2 \cdot 5) $$ $$ - (5 \cdot 1 \cdot 1 + 3 \cdot 4 \cdot 3 + 1 \cdot 6 \cdot 2) $$ $$ = (3 + 24 + 30) - (5 + 36 + 12) $$ $$ = 57 - 53 $$ $$ = 4 $$

### EXPANSION BY MINORS

Another way in which a determinant may be expanded is by expansion by minors. If we have the determinant

then the minor of the element 3 in the top row is the determinant resulting from the deletion of both row and column that contains the element 3; that is, the minor of 3 is

or

Also, the minor of the element 4 is

$$ \begin{array}{c|cccc}
\hline
(1) & 3 & 1 \\
\hline
(4) & 1 & 2
\end{array} $$ \$\$ \begin{array}{c\|ccccccccccccccccccccccccccccccccccc \$\$

or

In order to expand the determinant by minors of the first column we write the minors of 1, 4, and 5 which are:

the minor of $$ 1 = \begin{bmatrix} 1 & 2 \\ 6 & 3 \end{bmatrix} $$

the minor of $$ 4 = \begin{bmatrix} 3 & 1 \\ 6 & 3 \end{bmatrix} $$  
and the minor of $5 = \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}$

We now multiply the element by its minor and by the sign of the element location from the pattern

which gives

$$ 1\begin{vmatrix} 1 & 2 \\ 6 & 3 \end{vmatrix} $$

$$ -4\begin{vmatrix} 3 & 1 \\ 6 & 3 \end{vmatrix} $$

$$ 5\begin{vmatrix} 3 & 1 \\ 1 & 2 \end{vmatrix} $$

which results in

$$ 1\begin{vmatrix} 1 & 2 \\ 6 & 3 \end{vmatrix} = 1 (3 - 12) $$ $$ = -9 $$

$$ -4\begin{vmatrix} 3 & 1 \\ 6 & 3 \end{vmatrix} = -4 (9 - 6) $$  
= -12

$$ 5\begin{vmatrix} 3 & 1 \\ 1 & 2 \end{vmatrix} = 5 (6 - 1) $$ $$ = 25 $$

which, when added, gives the expansion of the determinant to be

which is the same result as we previously determined.

The expansion of a determinant may be accomplished according to any row or column with the same results. If we expand the determinant

$$ \begin{vmatrix}
3 & 2 & 1 \\
2 & 4 & 3 \\
1 & 1 & 1
\end{vmatrix} $$

about the first row, we have

$$ 3\begin{vmatrix} 4 & 3 \\ 1 & 1 \end{vmatrix} - 2\begin{vmatrix} 2 & 3 \\ 1 & 1 \end{vmatrix} + 1\begin{vmatrix} 2 & 4 \\ 1 & 1 \end{vmatrix} $$ $$ = 3 + 2 - 2 $$ $$ = 3 $$

If we expand the determinant about the second column, we have

\$\$ \begin{array}{c\|ccccccccccccccccccccccccccccccccccc \$\$

It should be noted that a fourth-order determinant has minors which are third-order. The third-order determinants may be defined by second-order determinants. Therefore, through the process of expansion by minors, a high order determinant may finally, through many steps, be expressed by second-order determinants.

PROBLEMS: Expand the following determinants by minors about the row or column indicated. Check your solution by expanding about any other row or column.

1\. $$ \begin{vmatrix} 3 & 1 & 2 \\ 4 & 5 & 6 \\ 0 & 1 & 4 \end{vmatrix} $$ about row 1.

2\. $$ \begin{vmatrix} -2 & 1 & -3 \\ 2 & 3 & 1 \\ 1 & -1 & 1 \end{vmatrix} $$ about row 3.

3\. $$ \begin{vmatrix} 3 & 5 & 2 \\ 4 & 0 & 1 \\ -1 & 2 & -2 \end{vmatrix} $$ about column 2.

- 1\. 34
- 2\. 6
- 3\. 45

### PROPERTIES

The following properties of determinants may be used to simplify the determinants. These properties apply to any order determinants but will be given with examples using third-order determinants.

- \(1\) The determinant is zero if two rows or two columns are identical.
- \(2\) The sign of the value of a determinant is changed if two rows or two columns of the determinant are interchanged.
- \(3\) The value of a determinant is not changed if all rows and columns are interchanged in order.
- \(4\) The value of a determinant is zero if every element in a row or column is zero.
- \(5\) The value of a determinant is increased by the factor K if any row or column is multiplied by K.
- \(6\) The elements of any row or column may be multiplied by a real number K and these products then added to the elements of another row or column respectively without changing the value of the determinant.

Examples for the listed properties are as follows:

\(1\) $$ \begin{vmatrix} 3 & 3 & 1 \\ 2 & 2 & 6 \\ -1 & -1 & 5 \end{vmatrix} = (30 - 18 - 2) - (-2 + 30 - 18) $$  
= 0 (2) $$ \begin{vmatrix} 1 & 2 & 3 \\ 4 & 1 & 5 \\ -1 & 2 & 3 \end{vmatrix} = (3 - 10 + 24) - (-3 + 24 + 10) $$  
= 3 - 10 + 24 + 3 - 24 - 10  
= -14

$$ \begin{vmatrix} 4 & 1 & 5 \\ 1 & 2 & 3 \\ -1 & 2 & 3 \end{vmatrix} = (24 + 10 - 3) - (-10 + 24 + 3) $$ $$ = 24 + 10 - 3 + 10 - 24 - 3 $$ $$ = 14 $$

\(3\) $$ \begin{vmatrix} 1 & 2 & 3 \\ 4 & 1 & 3 \\ 2 & 2 & 4 \end{vmatrix} = (4 + 24 + 12) - (6 + 32 + 6) $$ $$ = 4 + 24 + 12 - 6 - 32 - 6 $$ $$ = -4 $$

$$ \begin{vmatrix} 1 & 4 & 2 \\ 2 & 1 & 2 \\ 3 & 3 & 4 \end{vmatrix} = (4 + 24 + 12) - (6 + 6 + 32) $$ $$ = 4 + 24 + 12 - 6 - 6 - 32 $$ $$ = -4 $$

\(4\) $$ \begin{vmatrix} 4 & 0 & 6 \\ 2 & 0 & 3 \\ 1 & 0 & 5 \end{vmatrix} = (0 + 0 + 0) - (0 + 0 + 0) $$

\(5\) $$ \begin{vmatrix} 2 & 1 & 1 \\ 4 & 5 & 6 \\ 2 & 1 & 3 \end{vmatrix} = (30 + 4 + 12) - (10 + 12 + 12) $$  
= 30 + 4 + 12 - 10 - 12 - 12  
= 12 and if K = 2 then

$$ \begin{vmatrix} 4 & 1 & 1 \\ 8 & 5 & 6 \\ 4 & 1 & 3 \end{vmatrix} = (60 + 24 + 8) - (20 + 24 + 24) $$ $$ = 60 + 24 + 8 - 20 - 24 - 24 $$ $$ = 24 $$

\(6\) $$ \begin{vmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 3 & 1 & 3 \end{vmatrix} = (12 + 3 + 1) - (6 + 3 + 2) $$  
= 12 + 3 + 1 - 6 - 3 - 2  
= 5

\$\$ \begin{array}{ccc \$\$

$$ \begin{vmatrix}
2 & 1 & 1+4 \\
1 & 2 & 1+2 \\
3 & 1 & 3+6
\end{vmatrix} $$ $$ \begin{vmatrix}
2 & 1 & 5 \\
\end{vmatrix} $$

$$ \begin{vmatrix} 2 & 1 & 5 \\ 1 & 2 & 3 \\ 3 & 1 & 9 \end{vmatrix} = (36 + 9 + 5) - (30 + 6 + 9) $$ $$ = 36 + 9 + 5 - 30 - 6 - 9 $$ $$ = 5 $$

EXAMPLE: Evaluate

SOLUTION: It is obvious that if we expand by minors we will encounter large numbers; therefore, we will use some of the properties of determinants.

\(1\) Multiply the first row by -2 and add product to the second row to find

$$ \begin{vmatrix} 1 & 3 & 7 \\ 2-2 & 9-6 & 21-14 \\ -3 & 20 & 16 \end{vmatrix} $$ $$ = \begin{vmatrix} 1 & 3 & 7 \\ 0 & 3 & 7 \\ -3 & 20 & 16 \end{vmatrix} $$

then multiply the first row by 3 and add product to the third row to find

$$ \begin{vmatrix}
1 & 3 & 7 \\
0 & 3 & 7 \\
-3+3 & 20+9 & 16+21
\end{vmatrix} $$ $$ \begin{vmatrix}
1 & 3 & 7 \\
0 & 3 & 7 \\
0 & 29 & 37
\end{vmatrix} $$

Now we expand by minors about the first column; that is,

$$ \begin{vmatrix} 1 & 3 & 7 \\ 0 & 3 & 7 \\ 0 & 29 & 37 \end{vmatrix} $$ $$ = 1 \begin{vmatrix} 3 & 7 \\ 29 & 37 \end{vmatrix} - 0 \begin{vmatrix} 3 & 7 \\ 29 & 37 \end{vmatrix} + 0 \begin{vmatrix} 3 & 7 \\ 3 & 7 \end{vmatrix} $$ $$ = 1 \begin{vmatrix} 3 & 7 \\ 29 & 37 \end{vmatrix} = 111 - 203 $$ $$ = -92 $$

EXAMPLE: Evaluate

SOLUTION: The first and third rows are identical; therefore, the determinant value is zero.

### SOLUTION OF SYSTEMS OF LINEAR EQUATIONS

Second-order determinants may be used to solve systems of two linear equations in two unknowns. If we have two equations such as

$$ ax + by = c $$ $$ a_1x + b_1y = c_1 $$

we may write

$$ \mathbf{x} = \frac{\begin{vmatrix} \mathbf{c} & \mathbf{b} \\ \mathbf{c}_1 & \mathbf{b}_1 \end{vmatrix}}{\begin{vmatrix} \mathbf{a} & \mathbf{b} \\ \mathbf{a}_1 & \mathbf{b}_1 \end{vmatrix}} $$

$$ y = \begin{vmatrix} a & c \\ a_1 & c_1 \end{vmatrix} $$ $$ \begin{vmatrix} a & b \\ a_1 & b_1 \end{vmatrix} $$

Note that the denominators are the coefficients of x and y in the same arrangement as given in the problem. Also note that the numerator is formed by replacing the column of coefficients of the desired unknown by the column of constants or the right side of the equations.

EXAMPLE: Solve the system

$$ 4x + 2y = 5 $$ $$ 3x - 4y = 1 $$

$$ \mathbf{x} = \frac{\begin{vmatrix} 5 & 2 \\ 1 & -4 \end{vmatrix}}{\begin{vmatrix} 4 & 2 \\ 3 & -4 \end{vmatrix}} = \frac{-20 - 2}{-16 - 6} = \frac{-22}{-22} = 1 $$

$$ y = \frac{\begin{vmatrix} 4 & 5 \\ 3 & 1 \end{vmatrix}}{\begin{vmatrix} 4 & 2 \\ 3 & -4 \end{vmatrix}} = \frac{4 - 15}{-16 - 6} = \frac{-11}{-22} = \frac{1}{2} $$

The method of solving the system in this example is called Cramer's rule; that is, when we solve a system of linear equations by the use of determinants, we are using Cramer's rule.

PROBLEMS: Solve for the unknown in the following systems by use of Cramer's rule.

1\. $$ x + 2y = 4 $$  
$-x + 3y = 1$  
2. $3x + 2y = 12$  
$4x + 5y = 2$  
3. $x - 2y = -1$  
$2x + 3y = 12$

ANSWERS:

$$ 1. x = 2 $$ $$ y = 1 $$

$$ 2. x = 8 $$

$$ y = -6 $$

$$ 3. x = 3 $$

$$ y = 2 $$

Cramer's rule may be applied to systems of three linear equations in three unknowns. We use the same technique as given in previous examples; that is, if we have

$$ ax + by + cz = d $$

$$ a_1x + b_1y + c_1z = d_1 $$

$$ a_2x + b_2y + c_2z = d_2 $$

we may write

$$ \mathbf{x} = \frac{\begin{vmatrix} d & b & c \\ d_1 & b_1 & c_1 \\ d_2 & b_2 & c_2 \end{vmatrix}}{\begin{vmatrix} a & b & c \\ a_1 & b_1 & c_1 \\ a_2 & b_2 & c_2 \end{vmatrix}} $$

$$ y = \frac{\begin{vmatrix} a & d & c \\ a_1 & d_1 & c_1 \\ a_2 & d_2 & c_2 \end{vmatrix}}{\begin{vmatrix} a & b & c \\ a_1 & b_1 & c_1 \\ a_2 & b_2 & c_2 \end{vmatrix}} $$

$$ z = \begin{vmatrix} a & b & d \\ a_1 & b_1 & d_1 \\ a_2 & b_2 & d_2 \end{vmatrix} $$ $$ \begin{vmatrix} a & b & c \\ a_1 & b_1 & c_1 \\ a_2 & b_2 & c_2 \end{vmatrix} $$

EXAMPLE: Use Cramer's rule to solve the system

$$ 2x + 3y - z = 2 $$  
$x - 2y + 2z = -10$  
$3x + y - 2z = 1$

### SOLUTION: Write

$$ \mathbf{x} = \frac{\begin{vmatrix} 2 & 3 & -1 \\ -10 & -2 & 2 \\ 1 & 1 & -2 \end{vmatrix}}{\begin{vmatrix} 2 & 3 & -1 \\ 1 & -2 & 2 \\ 3 & 1 & -2 \end{vmatrix}} $$

$$ y = \frac{\begin{vmatrix} 2 & 2 & -1 \\ 1 & -10 & 2 \\ 3 & 1 & -2 \end{vmatrix}}{\begin{vmatrix} 2 & 3 & -1 \\ 1 & -2 & 2 \\ 3 & 1 & -2 \end{vmatrix}} $$

$$ z = \frac{\begin{vmatrix} 2 & 3 & 2 \\ 1 & -2 & -10 \\ 3 & 1 & 1 \end{vmatrix}}{\begin{vmatrix} 2 & 3 & -1 \\ 1 & -2 & 2 \\ 3 & 1 & -2 \end{vmatrix}} $$

Then, solving for the unknowns find that

$$ x = -2 $$

$$ y = 1 $$

$$ z = -3 $$

It should be noted that when determining either the numerator or the denominator in solving systems similar to the previous example, the properties of determinants should be used when possible.

PROBLEMS: Find the solution to the following systems of linear equations.

1\. $$ x + 2y - 3z = -7 $$

$$ 3x - y + 2z = 8 $$

$$ 2x - y + z = 5 $$

# Chapter 9-MATRICES AND DETERMINANTS

2\. $$ 2x - 3y - 5z = 5 $$

$$ x + y - z = 2 $$

$$ x - 2y - 3z = 3 $$

3\. $$ x - 3y - 3z = -2 $$

$$ 3x - 2y + 2z = -3 $$

$$ 2x + y - z = 5 $$

### ANSWERS:

1\. $$ x = 1 $$

$$ y = -1 $$

$$ z = 2 $$

$$ 2. x = -1 $$

$$ y = 1 $$

$$ z = -2 $$

$$ 3. x = 1 $$

$$ y = 2 $$

$$ z = -1 $$

|  |  |
|----|----|
| Absorution Declary law 141 140 | Condinal munham 100 |
| Absorption, Boolean law, 141, 148 | Cardinal number, 108 |
| Addition: | Central tendency measurement (statistics), 30 |
| binary, 77 | Choice, principle of, 48 |
| decimal, 74 | Circuits: |
| duodecimal, 79 | logic, analysis by Veitch diagrams, 159 |
| hexadecimal, 80 | switching, 124 |
| matrix, 164 | Classes, set theory, 122 |
| octal, 78 | Coding, statistical, 32 |
| quinary, 75 | Combinations, 48 |
| Algebra: | Commutative law, 118, 120, 134 |
| binary, 124 | Comparability of sets, 111 |
| Boolean, 108, 122, 134 | Comparison test for series convergence, 17 |
| of sets, 117, 120 | Complement: |
| American Standard Logic Symbols, 130 | Boolean, 147 |
| Analysis of logic circuits by Veitch diagrams, | laws, 119 |
| 159 | set, 116 |
| AND operation, 124, 142, 145 | subtraction, 85 |
| Approximation of binomial distribution, 64 | Complementary law, 137 |
| Arithmetic: | Computation of statistical mean by coding, 32 |
| mean, 3, 30 | Convergence, series, 15-18 |
|  | Conversions, 96 |
| sequences, 1 |  |
| series, 4 | Cramer's rule, 175 |
| Associative law, 117, 120, 135 | Curve, probability: |
| Dogo number 71 | exponential, 57 |
| Base, number, 71 | normal, 59 |
| BCD, 105 | Destural |
| Binary: | Decimal: |
| addition, 77 | addition, 74 |
| base, 71 | conversion to BCD, 105 |
| Boolean algebra, 124 | conversion to nondecimal, 98 |
| Coded Decimals, 105 | division, 93 |
| division, 94 | multiplication, 88 |
| multiplication, 89 | subtraction, 81 |
| subtraction, 83 | system, 71 |
| system, 72 | Deducing inputs from outputs, 132 |
| Binomial: | DeMorgan's: |
| distribution, probability, 52 | laws, 119 |
| expansion, 22, 27 | theorem, 137, 146 |
| theorem, 22 | Dependent events, 51 |
| Boolean: | Determinant: |
| algebra, 108, 122-134 | expansion, 171 |
| complements, 147 | function, 168 |
| expressions, 159 | properties, 173 |
| form of distributive law, 148 | Deviation: |
| logic, 122 | mean, 42 |
| simplification, 142 | standard, 42-47, 66 |
| Boole, George, 122 | statistical, 32 |
| 20010, 000180, 188 | buildical, ve |

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<th>Diagrams:</th>
<th>General term of a binomial expansion, 24</th>
</tr>
&#10;<tr>
<td>logic, 159</td>
<td>Geometric:</td>
</tr>
<tr>
<td>Veitch, 150</td>
<td>mean, 9, 39</td>
</tr>
<tr>
<td>Venn, 112, 122</td>
<td>sequence, 7</td>
</tr>
<tr>
<td>Difference of sets, 115</td>
<td>series:</td>
</tr>
<tr>
<td>Disjoint sets, 112</td>
<td>particular term, 7</td>
</tr>
<tr>
<td>Distribution:</td>
<td>summation, 11</td>
</tr>
<tr>
<td>frequency, statistics, 29</td>
<td>,</td>
</tr>
<tr>
<td>normal, probability, 57</td>
<td>Hammonia maan 40</td>
</tr>
<tr>
<td>Poisson, 61-64</td>
<td>Harmonic mean, 40</td>
</tr>
<tr>
<td>statistical, 52</td>
<td>Hexadecimal:</td>
</tr>
<tr>
<td>Distributive:</td>
<td>addition, 80</td>
</tr>
<tr>
<td>identity, 118</td>
<td>division, 95</td>
</tr>
<tr>
<td>law, 118, 138</td>
<td>multiplication, 92</td>
</tr>
<tr>
<td>law, Boolean functions, 148</td>
<td>subtraction, 85</td>
</tr>
<tr>
<td>Divergent series, 15</td>
<td>system, 74</td>
</tr>
<tr>
<td>Division:</td>
<td>Hindu-Arabic number system, 71</td>
</tr>
<tr>
<td>binary, 94</td>
<td>Histogram, statistical, 30</td>
</tr>
<tr>
<td>decimal, 93</td>
<td></td>
</tr>
<tr>
<td>duodecimal, 95</td>
<td>Idempotent laws, 117, 120, 135</td>
</tr>
<tr>
<td>hexadecimal, 95</td>
<td>Identity:</td>
</tr>
<tr>
<td>octal, 94</td>
<td>associative, 117</td>
</tr>
<tr>
<td>process, 92</td>
<td>commutative and distributive, 118</td>
</tr>
<tr>
<td>quinary, 94</td>
<td>idempotent, 117</td>
</tr>
<tr>
<td>Double negation law, 135</td>
<td>laws, 118, 120, 134</td>
</tr>
<tr>
<td>Duality, principle of, 119, 120</td>
<td>Induction, mathematical, 20</td>
</tr>
<tr>
<td>Dualization, law of, (DeMorgan's theorem), 137</td>
<td>Infinite:</td>
</tr>
<tr>
<td>Duodecimal:</td>
<td>series, 12-15</td>
</tr>
<tr>
<td>addition, 79</td>
<td>sets, 108</td>
</tr>
<tr>
<td>division, 95</td>
<td>Inputs from outputs, deducing, 132</td>
</tr>
<tr>
<td>multiplication, 91</td>
<td>Interpretation of standard deviation, 66</td>
</tr>
<tr>
<td>subtraction, 84</td>
<td>Intersection:</td>
</tr>
<tr>
<td>system, 74</td>
<td>law of, 137</td>
</tr>
<tr>
<td>System, 14</td>
<td>relation to AND operation, 145</td>
</tr>
<tr>
<td>Elements, 122</td>
<td>sets, 115,</td>
</tr>
<tr>
<td>Equality of sets, 109</td>
<td>Inverse of matrix, 170</td>
</tr>
<tr>
<td></td>
<td>and the second s</td>
</tr>
<tr>
<td>Equations, linear, solution of systems of, 175<br />
Excess three code, 106</td>
<td>T own</td>
</tr>
<tr>
<td></td>
<td>Law:</td>
</tr>
<tr>
<td>Exclusive events (probability), 51 Expansion of:</td>
<td>absorption, Boolean, 141, 148</td>
</tr>
<tr>
<td>binomials, 22, 27</td>
<td>associative, 117, 120, 135</td>
</tr>
<tr>
<td>determinants, 172</td>
<td>commutative, 118, 120, 134</td>
</tr>
<tr>
<td>Exponential curve, 57</td>
<td>complement, 120, 137</td>
</tr>
<tr>
<td>Expression, order of, 142</td>
<td>DeMorgan's, 119-120</td>
</tr>
<tr>
<td>Expression, order of, 142</td>
<td>distributive, 118, 120, 138</td>
</tr>
<tr>
<td>Finite sets 100</td>
<td>double negation, 135</td>
</tr>
<tr>
<td>Finite sets, 108 Formula:</td>
<td>dualization, 137</td>
</tr>
<tr>
<td></td>
<td>idempotent, 117, 120, 135</td>
</tr>
<tr>
<td>arithmetic mean, 3</td>
<td>identity, 118, 120, 134</td>
</tr>
<tr>
<td>arithmetic series, 5</td>
<td>intersection, 137</td>
</tr>
<tr>
<td>geometric series, 10</td>
<td>union, 137</td>
</tr>
<tr>
<td>infinite geometric series, 13</td>
<td>Laws:</td>
</tr>
<tr>
<td>summation, arithmetic series, 5</td>
<td>algebra of sets, 117, 120</td>
</tr>
<tr>
<td>Fractional exponent in a binomial expansion, 25</td>
<td>Boolean algebra, 134</td>
</tr>
<tr>
<td>Frequency distribution, statistics, 29</td>
<td>Limit of sum, infinite series, 15</td>
</tr>
<tr>
<td>Function, determinant, 168</td>
<td>Linear equations, solution of systems of, 175</td>
</tr>
</tbody>
</table>

### MATHEMATICS, VOLUME 3

|  |  |
|----|----|
| Logic: | Octal: |
| Boolean, 122 | addition, 78 |
| circuits reduced by Veitch diagrams, 160 | division, 94 |
| diagrams, 159 | multiplication, 91 |
| symbols, 130 | numbers, 71 |
| • | subtraction, 83 |
| Mathematical induction, 20 | system, 73 |
| Matrix: | Operation: |
| addition, 164 | AND and OR, 124, 142 |
| determinant of, 168 | NAND, 128 |
| inverse, 170 | NOR, 127 |
| multiplication, 166 | NOT, 126 |
| theory, 162 | OR, 124 |
| terminology, 162 | sets, 114 |
| Maxterms, 123 | Order of expression, 142 |
| Mean: | OR operations, 124, 142 |
| arithmetic, 3 | Output used as input, 129 |
| deviation, 33, 41 | output ason as input, |
| geometric, 9, 39 | Parentheses in Boolean expressions, 144 |
| harmonic, 40 | Pascal's triangle, 27 |
| Measure of: | Patterns recurring in Veitch diagrams, 157 |
| central tendency, 30 | Permutations, 49 |
| variability, 41 | Plotting Veitch diagrams, 151 |
| Median, statistical, 37 | Poisson distribution, 61 |
| Minors, expansion by, 172 | Polygon method of graphing statistical fre- |
| Minterm: | quency distribution, 30 |
| Boolean, 123 | Postulates, 134 |
| Veitch diagram, 155 | Power set, 111 |
| Mode, statistical, 38 | Principle of: |
| Multiplication: | choice, 48 |
| binary, 89 | duality, 119 |
| decimal, 88 | Probability: |
| duodecimal, 91 | curves, 57-61 |
| hexadecimal, 92 | distributions, 52 |
| matrix, 166 | fundamentals, 49 |
| octal, 91 | Proof of the binomial theorem, 26 |
| quinary, 89 | Proper subset, 110 |
| scalar, 166 | Properties of determinants, 173 |
| Mutually exclusive events, 51 |  |
| maduly encludive events, or | Quaternary numbers, 71 |
| NAND operation, 128 | Quinary: |
| Negative exponent in a binomial expansion, 25 | addition, 75 |
| Normal: | division, 94 |
| curve, probability, 58, 65 | multiplication, 89 |
| distribution, 57 | subtraction, 82 |
| NOR operation, 127 | system, 72 |
| NOT operation, 126 | Radix, 71 |
| Novenary number system, 71 | Random sample, 68 |
| N <sup>th</sup> term of a series, 14 | Range, statistical, 38 |
| Null: | Ratio test for series convergence, 18 |
| class, 122 | Reducing Boolean expressions by Veitch |
| set, 109 | diagrams, 153 |
| Number: | Rule: |
| cardinal, 108 | Cramer's, 175 |
| systems, 71 | for expanding binomials, 22 |

# INDEX

|  |  |
|----|----|
| Sample frequency distribution (statistics), 32 | Subtraction: |
| Sampling, statistical, 68 | binary, 83 |
| Scalar multiplication, 166 | by complements, 85 |
| Scores, standard, 66 | decimal, 81 |
| Senary numbers, 71 | duodecimal, 84 |
| Septenary numbers, 71 | hexadecimal, 85 |
| Sequences: | octal, 83 |
| arithmetic, 1 | quinary, 82 |
| geometric, 7 | Summation: |
| Series: | arithmetic series, 5 |
| arithmetic, 4 | geometric series, 11 |
| convergent, 15 | symbol, sigma, 32 |
| geometric, 10 | Switching circuits, 124 |
| infinite, 12 | Symbols, logic, 130 |
| n <sup>th</sup> term, 14 | System, number: |
| Set: | binary, 72 |
| comparability, 111 | decimal, 71 |
| complement, 116 | duodecimal, 74 |
| difference, 115 | hexadecimal, 74 |
| disjoint, 112 | Hindu-Arabic, 71 |
| equality, 109 | octal, 73 |
| finite, 108 | quinary, 72 |
| infinite, 108 | Systems of linear equations, solution of, 175 |
| intersection, 115 | 2,2101112 01 11110112 01 111112011 02, 2, 2, 1 |
| laws, 117, 120 | m |
| null, 109 | Term: |
| operations, 414 | geometric series, 7 |
| power, 111 | particular, series, 14 |
| union, 114 | Terminology, matrix, 162 |
| universal, 111 | Ternary, 71 |
| Sigma, summation symbol, 32 | Tests for convergence of series, 17, 18 |
| Simplification, Boolean, 142 | Theorem: |
| Simplifying AND operations, 145 | binomial, 22 |
| Solution of systems of linear equations, 175 | DeMorgan's, 137 |
| Standard: | Theory, matrix, 162 |
| deviation, statistics, 42-47, 66 |  |
| logic symbols, 130 | Union: |
| scores, statistics, 66 | law of, 137 |
| Statistical: | relation to OR operations, 145 |
| coding, 32 | sets, 114 |
| distribution, 52 | Universal: |
| frequency, 29 | class, 122 |
| median, 37 | set, 111 |
| mode, 38 | Use of Veitch diagrams, 152 |
| range, 38 | , |
| sampling, 68 | Variability, statistical, 41 |
| variability, 41 | Veitch diagrams, 150, 157 |
| Subset: | Venn diagrams, 112, 122 |
| comparability, 111 | Vicenary numbers, 71 |
| proper, 110 | Vigesimal numbers, 71 |
| W |  |

### Assignment Questions

**Information:** The text pages that you are to study are provided at the beginning of the assignment questions.

### Assignment 1

Sequence and Series; Mathematical Induction and the Binomial Theorem

Textbook Assignment: Chapters 1 and 2

In this course you will demonstrate that learning has taken place by correctly answering training items. The mere physical act of indicating a choice on an answer sheet is not in itself important; it is the mental achievement, in whatever form it may take, prior to the physical act that is important and toward which correspondence course \<u\>learning objectives\</u\> are directed. The selection of the correct choice for a correspondence course training item indicates that you have fulfilled, at least in part, the stated objective(s).

The accomplishment of certain objectives, for example, a physical act such as drafting a memo, cannot readily be determined by means of objective type correspondence course items; however, you can demonstrate by means of answers to training items that you have acquired the requisite knowledge to perform the physical act. The accomplishment of certain other learning objectives, for example, the mental acts of comparing, recognizing, evaluating, choosing, selecting, etc., may be readily demonstrated in a correspondence course by indicating the correct answers to training items.

The comprehensive objective for this course has already been given. It states the purpose of the course in terms of what you will be able to do as you complete the course.

The detailed objectives in each assignment state what you should accomplish as you progress through the course. They may appear singly or in clusters of closely related objectives, as appropriate; they are followed by items which will enable you to indicate your accomplishment.

All objectives in this course are \<u\>learning\</u\> objectives and items are \<u\>teaching\</u\> items. They point out important things, they assist in learning, and they should enable you to do a better job for the Navy.

This self-study course is only one part of the total Navy training program; by its very nature it can take you only part of the way to a training goal. Practical experience, schools, selected reading, and the desire to accomplish are also necessary to round out a fully meaningful training program.

Make the following changes in your textbook:

In lines 1 and 2 (left column), page 16, change: "is not defined" to read "the series is divergent"

In line 16 (left column), page 16, add: "Therefore the series is divergent" after $\lim S_n = \infty$ "

In problem \#1 (left column), page 16, change: " $3^{n}$ " to read " $3^{n}$ "

In lines 4 and 7 (right column), page 16, change: "3n" to read "3.2n-1"

Learning Objective:

Solve problems involving arithmetic and geometric sequences by applying appropriate formulas.

- 1-1. Write the 5th term of the arithmetic sequence $1, \frac{3}{2}, 2, \ldots$
  - 

  <!-- -->

  - 

  <!-- -->

  - 3\. 4

  <!-- -->

  - 4.5
- 1-2. What is the 22nd term of the arithmetic sequence $1, \frac{5}{3}, \frac{7}{3}, \dots$ ?
  - 

  <!-- -->

  - 2\. 11

  <!-- -->

  - 3\. 15 4. 22

  <!-- -->

  - 

<!-- -->

- 1-3. How many terms are in a sequence if the last term is 49, the difference is 3, and the first term is -5?
  - 1\. 13

  <!-- -->

  - 2\. 16

  <!-- -->

  - 3\. 19

  <!-- -->

  - 4\. 24
- 1-4. What is the first term of the arithmetic sequence whose 4th term is 16 and 8th term is 40?
  - 1\. 4

  <!-- -->

  - 2\. 2

  <!-- -->

  - 3\. 0

  <!-- -->

  - 4\. -2
- 1-5. What would be the mean of the sequence whose first term is 32 and last term is 64?
  - 1.64

  <!-- -->

  - 2\. 48

  <!-- -->

  - 3\. 32

  <!-- -->

  - 4\. 28
- 1-6. If there are three means between -8 and +28 then one of the means is
  - 1\. 1

  <!-- -->

  - 2\. 5

  <!-- -->

  - 3\. 18

  <!-- -->

  - 4\. 21
- 1-7. The sum of the first 50 terms of the series 3, 8, 13, . . . equals
  - 

  <!-- -->

  - 1\. 4,750

  <!-- -->

  - 2\. 5,325 3. 5,575

  <!-- -->

  - 4\. 6,275
- 1-8. Find the sum of the sequence having d = 4, $\ell = 37$ , and n = 7.
  - 1\. 275

  <!-- -->

  - 2\. 250

  <!-- -->

  - 3\. 200

  <!-- -->

  - 4\. 175
- 1-9. Find the fourth term of an arithmetic sequence using the following information: n = 9 $\ell = 30$ $S_n = 81$
  - 1\. 4 $\frac{1}{4}$

  <!-- -->

  - 2\. $3\frac{3}{4}$

  <!-- -->

  - 3\. $2\frac{1}{2}$

  <!-- -->

  - 4\. $1\frac{3}{4}$

<!-- -->

- 1-10. What is the common ratio (r) of the sequence
  - 1, $\frac{1}{5}$ , $\frac{1}{25}$ , $\frac{1}{125}$ , . . . ?

  <!-- -->

  - 

  <!-- -->

  - 

  <!-- -->

  - 

  <!-- -->

  - 
- 1-11. Find the last term of the sequence where a = 2, n = 7, and r = 4. 1. 64
  - 

  <!-- -->

  - 2\. 1,950

  <!-- -->

  - 3\. 6,254

  <!-- -->

  - 4\. 8,192
- 1-12. What is the first term of a geometric sequence whose sixth term is 24 and seventh term is 8?
  - 1\. 3,484

  <!-- -->

  - 2\. 5,832

  <!-- -->

  - 3\. 6,446

  <!-- -->

  - 4\. 8,292
- 1-13. Find the one geometric mean between $\frac{1}{3}$ and $\frac{4}{27}$ .
  - 1\. $\pm \frac{1}{6}$

  <!-- -->

  - 2\. $\pm \frac{2}{9}$

  <!-- -->

  - 3\. $\pm \frac{2}{11}$

  <!-- -->

  - 4\. $\pm \frac{2}{15}$
- 1-14. What is the sum of the first five terms in a geometric series whose first term is 1 and whose common ratio is 4?
  - 1\. 341 2. 322

  <!-- -->

  - 

  <!-- -->

  - 3\. 302

  <!-- -->

  - 
- 1-15. What is the sum of a geometric series if a = 2, $r = \frac{1}{3}$ , and $\ell = \frac{2}{243}$ ?
  - 1\. $\frac{852}{243}$

  <!-- -->

  - 

  <!-- -->

  - 3\. $\frac{649}{243}$

  <!-- -->

  - 4\. $\frac{528}{243}$

Derive formulas used to solve for various unknown elements in an infinite series, and determine some specified infinite-series terms.

- 1-16. The term given to a series that continues indefinitely is
  - 1\. a finite series

  <!-- -->

  - 2\. an infinite series

  <!-- -->

  - 3\. a geometric series

  <!-- -->

  - 4\. an arithmetic series
- 1-17. The sum of the infinite series

$$ 6 + \frac{9}{2} + \frac{27}{8} + \cdots $$ is

- 1\. 16
- 
- 2\. 18 3. 20
- 4\. 24
- 1-18. What is the third term of the series whose $n^{th}$ term is $\frac{6n-4}{2n+1}$ ?
  - 

  <!-- -->

  - 2\. 3

  <!-- -->

  - 3\. 2

  <!-- -->

  - 
- 1-19. What formula would represent the nth term for the series $\frac{1}{4} + \frac{1}{8} + \frac{1}{12} + \cdots$ ?
  - 

  <!-- -->

  - 2\. $\frac{1}{4n}$

  <!-- -->

  - 3\. $\frac{1}{3n}$

  <!-- -->

  - $4.\frac{1}{2n}$
- 1-20. What is the n\<sup\>th\</sup\> term for the series

$$ 2 + \frac{3}{4} + \frac{4}{9} + \frac{5}{16} + \cdots $$ ?

- 1\. $\frac{3n+1}{2n}$
- $2. \frac{2n+2}{n^2}$
- 3\. $\frac{n+1}{n^2}$ 4. $\frac{2n}{n}$
- 

Apply various tests to determine if given infinite series' are convergent or divergent, and why, and recognize the characteristics of a harmonic series.

- Items 1-21 through 1-38 relate to convergence and divergence. $U_n = n^{th}$ term.
- 1-21. The series $\frac{1}{10} + \frac{1}{20} + \frac{1}{40} + \cdots$ is
  - 1\. convergent because $\lim_{n \to \infty} S_n = \frac{1}{5}$

  <!-- -->

  - 2\. divergent because $\lim_{n \to \infty} U_n \neq 0$

  <!-- -->

  - 3\. divergent because $\lim_{n} U_n$ does not exist

  <!-- -->

  - 4\. convergent or divergent because $\lim_{n \to \infty} S_n = \infty$
- 1-22. The series $2 + 8 + 32 + \cdots$ is
  - 1\. divergent because $\lim_{n \to \infty} S_n \neq 0$

  <!-- -->

  - 2\. divergent because $\lim S_n = \infty$

  <!-- -->

  - 3\. convergent because $\lim S_n = \infty$

  <!-- -->

  - 4\. convergent because $\lim_{n\to\infty} U_n$ does not exist
- 1-23. The series $-1 + 3 + 7 + \cdots$ is convergent.
- 1-24. If $U_n$ is the $n^{th}$ term of a series, $\lim U_n = 0$ represents a
  - 1\. proof of convergence

  <!-- -->

  - 2\. proof of divergence

  <!-- -->

  - 3\. necessary condition for convergence

  <!-- -->

  - 4\. necessary condition for divergence
- 1-25. What can be said about the convergence or divergence of a series for which $U_n = 1 - \frac{1}{n+1}$ ?
  - 1\. Convergent because $\lim_{n \to \infty} U_n = 0$

  <!-- -->

  - 2\. Convergent because $\lim_{n \to \infty} U_n = 1$

  <!-- -->

  - 3\. Divergent because $\lim U_n \neq 0$

  <!-- -->

  - 4\. Convergent or divergent because $\lim U_n \neq 0$

1-26. The series $$ \frac{3}{4} + \frac{4}{5} + \frac{5}{6} + \cdots + \frac{n+2}{n+3} + \cdots $$ is

- 1\. divergent because $\lim_{n \to \infty} U_n \neq 0$
- 2\. divergent because $\lim_{n \to \infty} U_n = \infty$
- 3\. convergent because $\lim_{n \to \infty} U_n = 1$ $n \rightarrow \infty$
- 4\. divergent or convergent because $\lim U_{n} = 0$

Before taking the limit, divide the numerator and denominator by the highest power of n. A preliminary test for divergence which may save considerable time is to examine the n\<sup\>th\</sup\> term of a series as n approaches infinity by the method given in your text.

1-27. This preliminary test for divergence shows that the series whose $\mathbf{n}^{\mbox{th}}$ term is

$$ \frac{2n}{n^2+1} $$ is

- 1\. convergent because $\lim_{n \to \infty} \frac{2n}{n^2 + 1} = 0$
- 2\. divergent because $\lim_{n \to \infty} \frac{2n}{n^2 + 1} = 1$
- 3\. divergent because $\lim_{n \to \infty} \frac{2n}{n^2 + 1} = \infty$
- 4\. convergent or divergent because $\lim_{n \to \infty} \frac{2n}{n^2 + 1} = 0$

1-28. What two conditions must be met for a geometric series to be convergent?

- 1\. $\lim U_n = 0 \text{ and } |r| < 1$
- 2\. $\lim_{n \to \infty} U_n = 0$ and \|r\| \> 1
- 3\. $\lim_{n \to \infty} U_n \neq 0$ and \|r\| \< 1
- 4\. $\lim_{n \to \infty} U_n \neq 0$ and \|r\| \> 1

1-29. Which of the following is not a characteristic of a harmonic series?

- 1\. $\lim_{n \to \infty} U_n = 0$ $n \rightarrow \infty$
- 2\. $\lim S_n = \infty$
- 3\. It is always convergent.
- 4\. The reciprocals of the terms form an arithmetic series.

1-30. The series $a_1 + a_2 + \cdots + a_n$ is known to be convergent, and $x_n$ of the series, $x_1 + x_2 + \cdots + x_n$ is compared to $a_n$ for all corresponding terms. The x series is known to be

1\. convergent if $x_n \ge a_n$

2\. convergent if $x_n \leq a_n$

3\. divergent if $x_n \ge a_n$

4\. divergent if $x_n \leq a_n$

Equations (1) through (4) on page 17 of the text show the "reference" or "t" series. For each of the following unknown or "U" series in items 1-31 through 1-33, select an appropriate "t" series. By the comparison test, determine if the "U" series is convergent or divergent.

1-31. The series $\frac{1}{9} + \frac{1}{27} + \frac{1}{81} + \cdots$ is

- 1\. divergent because $U_{\mathfrak{A}} \geq \frac{1}{n}$ of t-series
- 2\. convergent because $U_n \le \frac{1}{2^n}$ of t-series
- 3\. convergent because $U_n \ge ar^n$ of t-series
- 4\. convergent because $U_n \le \frac{1}{n}$ of t-series

1-32. The series $\frac{1}{3^2} + \frac{1}{4^2} + \frac{1}{5^2} + \cdots$ is

- 1\. convergent because $U_n \leq \frac{1}{p}$ of t-series
- 2\. convergent because $U_n \le \frac{1}{2^n}$ of t-series
- 3\. convergent because $U_n < \left(\frac{1}{3}\right)^{n-1}$ of t-series
- 4\. divergent because $U_n \ge \frac{1}{n}$ of t-series

1-33. The series $2 + 1 + \frac{2}{3} + \frac{1}{2} + \cdots + \frac{2}{n}$ is

- 1\. divergent because $U_n < \frac{1}{n}$ of the t-series
- 2\. divergent because $U_n > \frac{1}{n}$ of the t-series
- 3\. convergent because $V_n < \frac{1}{2^n}$ of the
- 4\. convergent because $U_n > \frac{1}{2\pi}$ of the

1-34. Which statement is true concerning the convergence of the infinite series

$$ U_1 + U_2 + U_3 + \cdots $$ , if $\lim_{n \to \infty} \left| \frac{U_{n+1}}{U_n} \right| = 0$ , where $U_1$ , $U_2$ , $U_3$ ... are positive?

- 1\. It is convergent.
- 2\. It is convergent only for n=3.
- 
- It is not convergent. It may or may not be convergent.

Use the ratio test to investigate the convergence of the indicated series in items 1-35 through 1-38.

$$ 1-35 \cdot \frac{1}{2} + \frac{1}{2^2} + \frac{1}{2^3} + \cdots $$

1\. $$ \lim_{n \to \infty} \frac{2^n}{2^n + 1} = 2 $$ ; diverges

2\. $$ \lim_{n \to \infty} \frac{2^n}{2^{n+1}} = \infty $$ ; diverges

3\. $$ \lim_{n \to \infty} \frac{2^n}{2^{n+1}} = \frac{1}{2} $$ ; converges

4\. $$ \lim_{n \to \infty} \frac{2^n}{2^{n+1}} = 1 $$ ; test fails

1-36. $$ \frac{3}{1 \cdot 2} + \frac{3^2}{2 \cdot 3} + \frac{3^3}{3 \cdot 4} + \cdots + \frac{3^n}{n(n+1)} $$

1\. $$ \lim_{n \to \infty} \frac{n+2}{3n} = \frac{1}{3} $$ ; converges

2\. $$ \lim_{n \to \infty} \frac{3n}{n(n+1)} = 0 $$ ; converges

3\. $$ \lim_{n \to \infty} \frac{3n}{n+2} = 3 $$ ; diverges

4\. $$ \lim_{n \to \infty} \frac{n+2}{3n} = 1 $$ ; test fails

1-37. $$ \frac{3}{1} + \frac{3^2}{3} + \frac{3^3}{5} + \cdots + \frac{3^n}{2n-1} + \cdots $$

1\. $$ \lim_{n \to \infty} \frac{3^n}{2n+1} = \frac{3}{2} $$ ; diverges

2\. $$ \lim_{n \to \infty} \frac{6n - 3}{2n + 1} = 3 $$ ; diverges

3\. $$ \lim_{n \to \infty} \frac{6n - 3}{2n + 1} = \infty $$ ; diverges

4\. $$ \lim_{n \to \infty} \frac{3n}{2n-1} = 0 $$ ; converges

1-38. $$ \frac{1}{2} + \frac{21}{2^2} + \frac{3!}{2^3} + \cdots + \frac{n!}{2^n} + \cdots $$

1\. $$ \lim_{n \to \infty} \frac{n+1}{2} = \infty $$ ; diverges

2\. $$ \lim_{n \to \infty} \frac{2(n+1)}{n!} = 2 $$ ; diverges

3\. $$ \lim_{n \to \infty} \frac{2}{n+1} = 0 $$ ; converges

4\. $$ \lim_{n \to \infty} \frac{n!}{2^n} = \frac{1}{2} $$ ; converges

Learning Objective:

Recognize the theory of proof by mathematical induction and use this method of proof to verify a mathematical formula.

In answering items 1-39 through 1-42, refer to the formula $\frac{1}{2} + 1 + \frac{3}{2} + \cdots + \frac{n}{2} = \frac{n(n+1)}{4}$ .

1-39. To prove the formula true by mathematical induction as explained in the text, it must first be proven correct for n =

1\. (

2\. 1/2

3\. 1

4\. K-1

1-40. Since the formula works for the case in item 1-39; assume the formula is correct for n = K, where K is any whole number. Therefore, equation (1)

Therefore, equation (1) $$ \frac{1}{2} + 1 + \frac{3}{2} + \cdots + \frac{K}{2} = \frac{K(K+1)}{4} $$

is assumed to be true and we proceed to prove the formula correct for n =

1\. 0

2\. 2

3\. K-1

4\. K+1

1-41. For the value of n found in the preceding item, the formula can be written

1\. $$ \frac{1}{2} $$ + 1 + $\frac{3}{2}$ + . . . + $\frac{7}{2}$ = $\frac{K(K+1)}{4}$

$$ 2 \cdot \frac{1}{2} + 1 + \frac{3}{2} + \cdot \cdot \cdot + \frac{K+1}{2} = \frac{K(K+1)}{4} $$

3\. $$ \frac{1}{2} $$ + 1 + $\frac{3}{2}$ + $\cdot$ · · + $\frac{7}{2}$ = $\frac{K^2 + 3K + 2}{4}$

4\. $$ \frac{1}{2} $$ + 1 + $\frac{3}{2}$ + $\cdot$ $\cdot$ + $\frac{K+1}{2}$ = $\frac{K^2 + 3K + 2}{4}$

1-42. Let the equation, obtained as the answer in the previous item, be equation (2). To prove the original formula for n = K+1, the assumed relation (1),

$$ \frac{1}{2} + 1 + \frac{3}{2} + \cdots + \frac{K}{2} = \frac{K(K+1)}{4} $$

must be manipulated so that it becomes identical to equation (2). Since the left sides of (1) and (2) differ by

$$ \frac{K+1}{2} $$ we add $\frac{K+1}{2}$ to each side of (1), that is, $$ \frac{1}{2} + 1 + \frac{3}{2} + \cdots + \frac{K}{2} + \frac{K+1}{2} $$

$$ = \frac{K(K+1)}{4} + \frac{K+1}{2} \quad \left( \text{ equation (3)} \right) . $$

Which of the following conclusions may be drawn concerning equations (2) and (3)

- 1\. (2) and (3) say the same thing and the original formula is untrue.
- 2\. (2) and (3) say the same thing and the original formula is true.
- 3\. (2) and (3) say different things and the original formula is untrue.
- 4\. (2) and (3) say different things and the original formula is true.

Learning Objective:

Recognize the characteristics of an expanded binomial and solve or evaluate problems based upon the expansion of a binomial.

1-43. How many terms are in the expansion of

$$ (x + y)^{7} $$ ?

- 1\. 9
- 2\. 8
- 3\. 7
- 4\. 6

1-44. The sum of the exponents of each term in the expansion of $(x + y)^8$ is

- 1\. 9
- 2.8
- 3\. 7
- 

1-45. The coefficient of the fourth term of the expansion of $(x + y)^7$ is

- 1\. 15
- 2\. 20
- 3\. 25 4. 35
- 

1-46. The third term of the expansion of $[(3x) + (-2y)]^3$ is

- 1\. $36xy^2$
- $2.18xy^2$
- 3\. $12xy^2$ 4. $3xy^2$
- 

1-47. Evaluate $(1 + 0.02)^6$ to the nearest hundredth.

- 1\. 1.13
- 2\. 1.14
- 3\. 1.15
- 4\. 1.16

1-48. Evaluate $(1 + 0.04)^4$ to the nearest hundredth.

- 1\. 1.15
- 2\. 1.16
- 3\. 1.17
- 4\. 1.18

1-49. Evaluate (0.96)4 to the nearest hundredth by calculating the value of the appropriate binomial expansion.

- 1\. 0.70
- 2\. 0.80
- 3\. 0.85
- 4\. 0.99

1-50. What is the third term of $(m^3 - 2)^5$ ?

- 1\. $10m^6$
- 2\. 20m\<sup\>6\</sup\>
- 3\. 30m\<sup\>3\</sup\>

4\. 40m\<sup\>9\</sup\>

1-51. What is the sixth term of $(x + y)^{10}$ ?

- 1\. $252x_{-}^{5}y^{5}$
- 2\. $252x^5y^6$
- 3\. $252x^6y^5$
- 4\. 252x6y6

1-52. The third term of $(3x + 3y)^5$ is

- 1\. $90x^3y^2$
- 2\. $180x^3y^2$
- 3\. $270x^{3y^2}$
- 4\. $2430x^{3y^2}$

1-53. What is the sixth term of $(2m^3 - x^2)^8$ ? 1. $56m^6x^{10}$

- 
- 2\. $112m^9x^{10}$
- 3\. $-224m^6x^{10}$
- 4\. -448m9x10

1-54. What is the fourth term of the expansion of $(x + y)^{-3}$ ? (y is less than x.)

- 1\. $-10x^{-6}y^3$
- $2. -15x^{-6}y^3$
- 3\. $20x^{-6}y^3$
- 4\. $30x^{-6}y^{3}$

1-55. The fifth term of $(x + y)^{1/2}$ after expansion and simplification is

1\. $$ -\frac{y^4}{64x^{7/2}} $$

$$ 2. - \frac{5y^4}{128x^{7/2}} $$

3\. $$ \frac{y^4}{32x^{7/2}} $$

4\. $$ \frac{5y^4}{32x^{7/2}} $$

- 1-56. Evaluate $\sqrt[4]{12}$ to the nearest hundredth.
  - 1\. 1.86 2. 1.87 3. 1.88 4. 1.89

  <!-- -->

  - 

  <!-- -->

  - 

  <!-- -->

  - 
- 1-57. What number would be between 28 and 56 in the next row of a Pascal's triangle?
  - 

  <!-- -->

  - 

  <!-- -->

  - 2\. 78 3. 81

  <!-- -->

  - 4\. 84
- 1-58. Using Pascal's triangle shown on page 28 of the text determine the coefficient of the fourth term of $(x + y)^n$ when
  - 

  <!-- -->

  - n = 8. 1. 62 2. 56

  <!-- -->

  - 

  <!-- -->

  - 3\. 48 4. 42

### Assignment 2

### Descriptive Statistics; Statistical Inference

Textbook Assignment: Chapters 3 and 4

Make the following changes in your textbook:

In the last line (left column), page 63, insert: "per squadron" between "failures" and "requiring".

In the right column, page 64, and the left column, page 65, replace the example given with the following:

EXAMPLE: If the probability of a defective item is 0.2 and we use a sample of 500 items from a large population, what is the probability of 120 or more defective items?

$$ \mu = np $$ = 500 (.2) = 100

$$ \sigma = \sqrt{npq} $$

$$ = \sqrt{500 (0.2)(0.8)} $$

$$ = \sqrt{80} $$

$$ z = \frac{x - \mu}{\sigma} $$ $$ = \frac{119.5 - 100}{8.9} = \frac{19.5}{8.9} = 2.19 $$

Using table 4-1 find that the probability

$$ P \{z > 2.19\} = 0.5000 - 0.4857 $$  
= 0.0143

In this same example, what is the probability of exactly 120 defective items? Since the probability of more than 120 defective items in the binomial distribution is the same as 120.5 defective items in the normal distribution we use $\kappa$ equal to 120.5 (again, this is due to the binomial being a discrete distribution). Then

$$ \mu = 100 $$

$$ x = 120.5 $$

$$ \sigma = 8.9 $$

and we write

$$ z = \frac{120.5 - 100}{8.9} = \frac{20.5}{8.9} = 2.30 $$

Using table 4-1 find that

$$ P \{z > 2.3\} = 0.5000 - 0.4893 $$

$$ = 0.0107 $$

The probability of exactly 120 defective items is

$$ P \{2.19 < z < 2.3\} = 0.0143 - 0.0107 $$

The preceding example is illustrated in figure 4-7.

Delete figure 4-7 on page 65 and refer to figure 4-7 below.

[Figure, page 202]

Figure 4-7.--Normal curve (x = 120.5)

Identify some basic terms and methods associated with statistical data and its graphical representation.

- 2-1. What term is given to the grades 90, 85, 80, 80, 75, and 70?
  - 1\. Frequency

  <!-- -->

  - 2\. Frequency distribution

  <!-- -->

  - 3\. Class interval

  <!-- -->

  - 4\. Ordered array
- 2-2. What is the frequency of 82, in the set of numbers 85, 82, 82, 78, 78, 82, and 80?
  - 1\. 1

  <!-- -->

  - 2\. 2

  <!-- -->

  - 3\. 3

  <!-- -->

  - 4\. 7
- 2-3. What is the class interval if 2 classes are desired of the grades 88, 90, 85, 80, and 92?
  - 1\. 2

  <!-- -->

  - 2\. 4

  <!-- -->

  - 3\. 5

  <!-- -->

  - 4\. 6

In answering items 2-4 through 2-6 refer to the frequency polygons in Figure 2A. NOTE: Assume IQ's to be integers.

- 2-4. How many first grade children are represented by the frequency polygon for school A.
  - 1\. 25

  <!-- -->

  - 2\. 26

  <!-- -->

  - 3\. 27

  <!-- -->

  - 4\. 28

<!-- -->

- 2-5. For the samples represented, the child with the highest IQ attends school
  - 1\. A

  <!-- -->

  - 2\. B
- 2-6. The sample from school A has how many more children with IQ's between 109.5 and 149.5 than does the sample from school B?
  - 1\. 1

  <!-- -->

  - 2\. 2

  <!-- -->

  - 3\. 3

  <!-- -->

  - 4\. 4

Given statistical data, determine measures of central tendency by calculating arithmetic mean, deviation, median, mode, range, and geometric and harmonic means.

- 2-7. Calculate the mean of the numbers 16, 32, 24, 25, 20, 35, and 30.
  - 1\. 26

  <!-- -->

  - 2\. 28

  <!-- -->

  - 3\. 30

  <!-- -->

  - 4\. 32
- 2-8. What does the symbol $\overline{X}$ represent in statistics?
  - Frequency

  <!-- -->

  - 2\. Mean

  <!-- -->

  - 3\. Mode

  <!-- -->

  - 4\. Number

[Figure, page 203]

Figure $2\Lambda$ .--Distribution of IQ's for first grade children in two suburban schools.

- 2-9. What is $f(x_i)$ of 51 in the set of numbers 60, 51, 60, 49, 51, 55, 55, 60, and 51? 1. 51
  - 56 2.

  <!-- -->

  - 3\. 102

  <!-- -->

  - 4\. 153
- 2-10: What is the mean of the deviations of the numbers 87, 84, 85, 82, 78, 72, and 80 if the assumed mean is 82?
  - 1\. -0.10 2. -0.25 3. -0.42 4. -0.86

  <!-- -->

  - 

  <!-- -->

  - 

  <!-- -->

  - 
- 2-11: Calculate the actual mean of the values 60, 62, 71, 64, 82, and 90 if the assumed mean is 71?
  - 1\. 68.8

  <!-- -->

  - 2\. 71.5

  <!-- -->

  - 3\. 73.8

  <!-- -->

  - 4\. 74.7
- Use the following partially completed coded frequency distribution table in answering items 2-12 through 2-16.

|                  |       |       |      |         |
|------------------|-------|-------|------|---------|
| Class Boundaries | Freq. | Class | Code | (Code)  |
|                  | f     | marks | u    | (Freq.) |
|                  | 1     | x     |      | uf      |
| 211.7 - 221.7    | 3     |       |      |         |
| 221.7 - 231.7    | 8     |       | \|   |         |
| 231.7 - 241.7    | 11    | 236.7 |      |         |
| 241.7 - 251.7    | 21    |       | -1   |         |
| 251.7 - 261.7    | 21    | ļ     | 0    | İ       |
| 261.7 - 271.7    | 13    |       | ļ    |         |
| 271.7 - 281.7    | 9     |       |      |         |
| 281.7 - 291.7    | 2     |       |      |         |

- Table 2A. -- Incomplete coded frequency distribution.
- 2-12. What is the value of $\overset{n}{\Sigma}$ $f_i$ ?
  - 8 1.

  <!-- -->

  - 2\. 21

  <!-- -->

  - 3\. 60
- 4\. 88
- 2-13. What is $u_i$ of the class interval
  - 211.7 221.7?

  <!-- -->

  - 1\. 4

  <!-- -->

  - 2\. -2

  <!-- -->

  - 3\. -3 4. -4
- 2-14. What is the value of C?
  - 1\. -4

  <!-- -->

  - 

  <!-- -->

  - 2\. 1 3. 8

  <!-- -->

  - 4\. 10

<!-- -->

- 2-15. Calculate the value of $\sum_{i=1}^{n} u_i f_i$ .
  - 

  <!-- -->

  - 2\. -42

  <!-- -->

  - 3\. 8

  <!-- -->

  - 4\. 142
- 2-16. What is the value of $\bar{x}$ ?
  - 1\. 251.93

  <!-- -->

  - 2\. 253.16

  <!-- -->

  - 3\. 254.37

  <!-- -->

  - 4\. 256.70
- Determine the median of the data 8, 2, 7, 5, 8, 6 and 9.
  - 1\. 5

  <!-- -->

  - 2\. 6

  <!-- -->

  - 3\. 7

  <!-- -->

  - 4\. 8
- 2-18. Find the median of the data 1, 3, 9, 5, 7, and 1.
  - 

  <!-- -->

  - 1\. 1 2. 3

  <!-- -->

  - 3\. 4

  <!-- -->

  - 4.5
- Select the statement below that is correct relative to the data 25, 30, 43, 43, 46, and 36.
  - 1\. The range equals 21.

  <!-- -->

  - 2\. The mean equals 38.

  <!-- -->

  - 

  <!-- -->

  - The mode equals 46. The median equals 44.
- 2-20. Select the statement below that is correct relative to the data 17.3, 21.7, 21.7, 16.9, 18.1, 25.5, and 23.3.
  - The range equals 9.2. The mean equals 21.3.

  <!-- -->

  - 

  <!-- -->

  - 3\. The mode equals 21.7.

  <!-- -->

  - The median equals 23.3.
- 2-21. Select the statement below that is correct relative to the data 42.3, 42.3, 37.5, 38.0, 46.9, 44.4, and 58.7.
  - 1\. The range equals 9.4.

  <!-- -->

  - The median equals 38.0. The mean equals 44.3. The mode equals 46.9.

  <!-- -->

  - 

  <!-- -->

  - 
- 2-22. Find the geometric mean if the log values of the items are 1.8142, 1.7293, 2.0180, 1.6198, 1.2920, and 2.2451.
  - 

  <!-- -->

  - Antilog 1.7864 Antilog 2.0164

  <!-- -->

  - 3\. Antilog 2.8192

  <!-- -->

  - 4\. Antilog 10.7184

<!-- -->

- 2-23. If a ship travels 40 nautical miles at 30 knots and the next 40 nautical miles at 8 knots, what is the average speed of the ship?
  - 1\. 12.6 knots

  <!-- -->

  - 

  <!-- -->

  - 13.4 knots 14.8 knots

  <!-- -->

  - 4\. 19.0 knots
- 2-24. A destroyer traveled 25 nautical miles at 20 knots, the next 25 nautical miles at 10 knots and the last 25 nautical miles at 30 knots. What was the average speed of the destroyer?
  - 1\. 22.6 knots

  <!-- -->

  - 

  <!-- -->

  - 20.0 knots 18.2 knots

  <!-- -->

  - 16.4 knots

Given statistical data, determine measures of variability by calculating mean and standard deviations.

Find the mean deviation for the given data in items 2-25 through 2-27.

- 2-25. Data: 8, 10, 12, 20, 17, 23.
  - 1\. 3.67

  <!-- -->

  - 

  <!-- -->

  - 5.00 7.80

  <!-- -->

  - 4\. 15.00
- 2-26. Data: 2, 6, 3, 5, 7.
  - 1\. 1.68

  <!-- -->

  - 

  <!-- -->

  - 

  <!-- -->

  - 2\. 2.34 3. 3.68 4. 4.84
- 2-27. Data 8, 8, 10, 8, 10, 9, 11, 12, 7.
  - 1\. 1.11 2. 1.18 3. 1.36

  <!-- -->

  - 

  <!-- -->

  - 

  <!-- -->

  - 4\. 1.54
- 2-28. What does $\sum_{i=1}^{n} (x_i  \overline{x})^2$ equal in the set
  - of data 4, 7, 3, 3, and 5?

  <!-- -->

  - 1\. 6.80

  <!-- -->

  - 2\. 8.96

  <!-- -->

  - 3\. 10.42

  <!-- -->

  - 4\. 11.20
- 2-29. By using the formula for s, determine the standard deviation of the data 20, 22, 24, 26, and 28.
  - 1\. 10.00

  <!-- -->

  - 7.94 2.

  <!-- -->

  - 3\. 6.28

  <!-- -->

  - 4\. 3.16

<!-- -->

- 2-30. By using the formula for s, determine the standard deviation of the values 43, 45, 45, 46, 45, 44, 45, and 47.
  - 1\. 1.1 2. 1.2 3. 1.3

  <!-- -->

  - 

  <!-- -->

  - 

  <!-- -->

  - 4\. 1.4

In answering items 2-31 through 2-33, use coding, the formula

$$ s=C\sqrt{\frac{1}{n-1}} \int_{i=1}^{n} (u_i-\overline{u})^2 f_i, \text{ and the following data:} $$

70, 60, 80, 90, 80, 70, 80, 50, 90, 60.

$(u_i \text{ of } 70 \text{ equals } 0).$

### NOTE:

If your answer to either item 2-31 or item 2-34 is opposite in sign of the alternative you believe to be correct, this is due to the fact that the "u" values may be assigned to the "X" values in two possible ways. Either way is correct. Choose the alternative in each item which is the same or opposite in sign of your answer as the correct answer and answer the remaining items based on your original tabulations.

- 2-31. Find u.
  - 1\. 0

  <!-- -->

  - 2\. -0.3 3. -1.3

  <!-- -->

  - 

  <!-- -->

  - 4\. -2.2

2-32. Calculate $$ \sum_{i=1}^{n} (u_i - \overline{u})^2 f_i $$ .

- 1\. 16.10
- 2\. 20.123. 25.43
- 
- 4\. 27.22
- 2-33. What is the standard deviation of the data?
  - 1\. 9.6

  <!-- -->

  - 2\. 11.4

  <!-- -->

  - 3\. 13.4

  <!-- -->

  - 4\. 15.2

In answering items 2-34 through 2-36, use the formula

\$\$ s=C\sqrt{\frac{1}{n-1} \begin{bmatrix} n \\ \sum i=1 \\ i=1 \end{bmatrix} u_i^2 f_i - \frac{1}{n} \left(\sum i=1 \\ i=1 \end{bmatrix} u_i^2 f_i} \$\$

and the data: 70, 80, 80, 70, 80, 60, 80, 90, 70, 50, $(u_i \text{ of } 70 = 0)$ .

2-34. Find $$ \sum_{i=1}^{n} u_{i}f_{i} $$ . 1. 4 2. 1 3. 0

- 2-35. What does $\sum_{i=1}^{n} u_i^2 f_i$ equal?
  - 1\. 13

  <!-- -->

  - 5 2.

  <!-- -->

  - 3\. 1

  <!-- -->

  - 
- 2-36. Determine the standard deviation using the given data.
  - 1\. 5.4 2. 9.2

  <!-- -->

  - 

  <!-- -->

  - 3\. 11.6

  <!-- -->

  - 4\. 13.6
- In answering items 2-37 and 2-38 use the
- formula $s = \sqrt{\frac{\sum x^2  (\sum x)^2}{n}}$ and the values 80, 90,
- 90, 80, 70, 60, 80:
- 2-37. Find $\Sigma x^2$ for the data:
  - 1\. 32,400 2. 35,600 3. 40,000

  <!-- -->

  - 

  <!-- -->

  - 

  <!-- -->

  - 4\. 43,900
- 2-38. What is the standard deviation of the data?
  - 1\. 9.8 2. 10.7

  <!-- -->

  - 

  <!-- -->

  - 3\. 11.4

  <!-- -->

  - 4\. 13.5

Discriminate between mathematical combinations and permutations and solve problems involving these two concepts.

- 2-39. If the watch bill consisting of 6 sailors is to be chosen from a group of 12 sailors, in how many different combinations can the watch bill be selected?
  - l\. 6

  <!-- -->

  - 120 432

  <!-- -->

  - 

  <!-- -->

  - 4\. 924
- 2-40. A mess cook interested in using some leftover meats and vegetables decides to make a stew consisting of three kinds of meats and five vegetables. If there are five different meats and eight different vegetables available, how many different kinds of stews can the cook make?
  - 1\. 40

  <!-- -->

  - 2\. 120

  <!-- -->

  - 3.560

  <!-- -->

  - 4.600

<!-- -->

- 2-41. In how many different ways can you appoint a president and a vice president in a club containing 10 members?
  - 1\. 20

  <!-- -->

  - 

  <!-- -->

  - 45 90

  <!-- -->

  - 4\. 720

Solve probability problems involving mutually exclusive and dependent events, and determine the applicability of binomial distribution.

- 2-42. Of twelve sailors in a group, seven are firemen, three are seamen, and two are airmen. One of the men is selected at random for a special work detail. What is the probability that a fireman will be selected?
  - 

  <!-- -->

  - 

  <!-- -->

  - 

  <!-- -->

  - 
- What is the probability of a four, 2-43. a three, or a one showing face up if a die is tossed?
  - 

  <!-- -->

  - 

  <!-- -->

  - 

  <!-- -->

  - 
- If a card is drawn from a standard deck 2-44. of 52 cards which contains four aces, and a second card is drawn from the remaining cards, what is the probability that both cards are aces?
  - 

  <!-- -->

  - 

  <!-- -->

  - 

  <!-- -->

  - 4\. $\frac{1}{221}$

<!-- -->

- 2-45. An urn contains five blue and eight white marbles. Two marbles are drawn successively from the urn, the first being returned before the drawing of the second. What is the probability that both marbles are the same color?
  - 1\. $\frac{25}{169}$

  <!-- -->

  - 2\. $\frac{64}{169}$

  <!-- -->

  - 3\. $\frac{75}{169}$

  <!-- -->

  - 4\. $\frac{89}{169}$
- 2-46. The probability of HHHH on four tosses of a coin is
  - 1\. $\frac{1}{8}$

  <!-- -->

  - 2\. $\frac{1}{10}$

  <!-- -->

  - 3\. $\frac{1}{12}$

  <!-- -->

  - 4\. $\frac{1}{16}$
- 2-47. What is the probability of a six showing only once in four tosses of a die?
  - 1\. $\frac{2}{3}$

  <!-- -->

  - 2\. $\frac{19}{54}$

  <!-- -->

  - 3\. $\frac{47}{108}$

  <!-- -->

  - 4\. $\frac{125}{324}$
- 2-48. Find the probability of at least three sixes showing in the roll of four dice. (Four dice rolled simultaneously is the same as one die thrown four times.)
  - 1\. $\frac{5}{324}$

  <!-- -->

  - 2\. $\frac{6}{324}$

  <!-- -->

  - 3\. $\frac{7}{432}$

  <!-- -->

  - 4\. $\frac{57}{432}$

<!-- -->

- 2-49. What is the probability of two fives showing if four dice are rolled simultaneously? (Four dice rolled simultaneously is the same as one die rolled four times.)
  - 1\. $\frac{1}{3}$

  <!-- -->

  - $2. \frac{25}{216}$

  <!-- -->

  - 3\. $\frac{30}{216}$

  <!-- -->

  - 4\. $\frac{150}{216}$
- 2-50. What is the probability that a two will come up less than three times on five spins of the roulette wheel shown below?
  - 1\. $\frac{7}{9}$

  <!-- -->

  - 2\. $\frac{64}{81}$

  <!-- -->

  - 3\. $\frac{99}{243}$

  <!-- -->

  - 4\. $\frac{211}{243}$

[Figure, page 207]

- 2-51 From a standard deck of 52 cards, a card is drawn at random; a second card is then drawn without the first card having been replaced. Why does the binomial distribution not apply?
  - 1\. The number of trials must be fixed.

  <!-- -->

  - The probability of successes must be identified.

  <!-- -->

  - Each trial must result in either a success or a failure.

  <!-- -->

  - 4\. All of the trials must be independent.

Find areas under normal curves by using a table of areas.

- Refer to table 4-1 in your text in answering items 2-52 through 2-55
- 2-52 Find the area under a curve from z equals 0.8 to z equals 1.2.
  - 1\. 0.0968

  <!-- -->

  - 2\. 0.1617

  <!-- -->

  - 3\. 0.2435

  <!-- -->

  - 4\. 0.6730

<!-- -->

- 2-53. Find the area under a curve from z equals -0.9 to z equals 1.7.
  - 1\. 0.1395

  <!-- -->

  - 2\. 0.4557

  <!-- -->

  - 3\. 0.5334

  <!-- -->

  - 4\. 0.7713
- 2-54. What is the area between x equals 82 and x equals 91 if the mean is 85 and the deviation is 4? (Assume a normal distribution.)
  - 1\. 0.7066

  <!-- -->

  - 2\. 0.7211

  <!-- -->

  - 

  <!-- -->

  - 3\. 0.7632 4. 0.7845
- 2-55. If a set of grades has a mean of 78 and a standard deviation of 5, what is the probability that a grade selected at random will be higher than 86? (Assume a normal distribution.)
  - 1\. 0.2124

  <!-- -->

  - 2\. 0.1020

  <!-- -->

  - 3\. 0.0862 4. 0.0548

  <!-- -->

  - 

Identify requirements for and solve problems using the Poisson formula of probability and the distribution table.

- 2-56. Which of the following is not a requirement for Poisson's formula of probability?
  - 1\. The average or mean must remain constant

  <!-- -->

  - 2\. The number of possible occurrences in any unit is large.

  <!-- -->

  - 3\. The particular occurrences in one unit do not influence the particular occurrences in another unit.

  <!-- -->

  - 4\. The probability of a particular occurrence is large.
- 2-57. A boiler has been breaking down on the average of three times per month. By the use of Poisson's probability formula, what is the probability that the boiler will break down only one time in a given month?
  - 1\. 0.134

  <!-- -->

  - 2\. 0.152

  <!-- -->

  - 3\. 0.169

  <!-- -->

  - 4\. 0.184

Refer to table 4-2 in your textbook in answering items 2-53 and $2-\overline{59}$

- 2-58. If sailors randomly enter the mess hall on the average of 1.2 every 10 seconds, what is the probability of four sailors entering the mess hall in a selected 10-second period?
  - 1\. 0.022

  <!-- -->

  - 2\. 0.026

  <!-- -->

  - 3\. 0.089

  <!-- -->

  - 4\. 0.126

<!-- -->

- 2-59. A certain type altimeter averages 0.80 failures per week. What is the probability that more than 2 altimeters will be broken in a given week?
  - 1\. 0.047

  <!-- -->

  - 2\. 0.078

  <!-- -->

  - 3\. 0.110

  <!-- -->

  - 4\. 0.129

Identify and use normal to binominal approximation in solving probability problems.

- 2-60. Which of the following equations may use the normal to approximate the binomial?
  - 1\. np = 1

  <!-- -->

  - 2\. np \< 33. np \< 5

  <!-- -->

  - 4\. $n\bar{p} = 7$

  <!-- -->

  - 
- 2-61. Which of the following is not a step in using the normal to approximate the binomial?
  - 1\. $np = \mu$

  <!-- -->

  - 2\. $\sqrt{npq} = \sigma$

  <!-- -->

  - 3\. Use the normal table

  <!-- -->

  - 4\. To find more successes, add 0.5 to x

Refer to table 4-1 in your textbook in answering items 2-62 through 2-64.

- 2-62. If the probability of a defective item is 0.10 and a sample of 400 items is taken from a large population, what is the probability of 28 or less defective items?
  - 1\. 0.0274

  <!-- -->

  - 2\. 0.1250

  <!-- -->

  - 3\. 0.2020

  <!-- -->

  - 4\. 0.4545
- 2-63. If the probability of a defective item is 0.1 and a sample of 900 out of a large population is used, what is the probability of exactly 102 defective items?
  - 1\. 0.0090

  <!-- -->

  - 2\. 0.0180

  <!-- -->

  - 3\. 0.0142

  <!-- -->

  - 4\. 0.0211
- 2-64. If the probability of a success in one try is $\frac{1}{4}$ what is the probability of at least
  - 17 successes in 48 tries?

  <!-- -->

  - 1\. 0.3333

  <!-- -->

  - 2\. 0.1542

  <!-- -->

  - 3\. 0.0932

  <!-- -->

  - 4\. 0.0668

<!-- -->

- 2-65. Refer to table 4-3 in your text. A set of data which is normally distributed has a mean of 82 and standard deviation of 5. Find the range of the data that will cover an area of 0.807.
  - 1\. 86.5 and 77.5

  <!-- -->

  - 

  <!-- -->

  - 87.5 and 76.5 88.5 and 75.5

  <!-- -->

  - 4\. 89.5 and 74.5
- 2-66. If the raw scores on an examination are 83, 88, 85, 90, and 94, the standard score of the raw score 90 equals
  - 1\. 0.34

  <!-- -->

  - 2\. 0.46

  <!-- -->

  - 3\. 0.61

  <!-- -->

  - 4\. 1.12
- 2-67. Change a standard score of 2.8 to a corrected standard score with a mean of 100 and a standard deviation of 10.
  - 1\. 112

  <!-- -->

  - 2\. 128

  <!-- -->

  - 3\. 142

  <!-- -->

  - 4\. 156

Solve problems involving random sampling.

- From a sample size of 121, solve for the standard error of the mean if the standard deviation equals 5.
  - 1\. \<u\>+\</u\>.04

  <!-- -->

  - 2\. $\pm .21$

  <!-- -->

  - 3\. $\pm .45$

  <!-- -->

  - 4\. +.89
- 2-69. For a given confidence level, if the mean and standard deviation of a sample remain the same as the size of the sample greatly increases, the size of the confidence interval (range about the mean) will
  - 1\. increase

  <!-- -->

  - 2\. decrease

  <!-- -->

  - 3\. remain the same
- 2-70. A random sample of 144 students had a mean grade of 79 and a standard deviation of 4 on a standard test. What range about the mean will give an 8 percent confidence level?
  - 

  <!-- -->

  - 79.43 and 78.57 79.58 and 78.42

  <!-- -->

  - 3\. 79.67 and 78.33

  <!-- -->

  - 4\. 79.73 and 78.27

### Assignment 3

### Number Systems

Textbook Assignment: Chapter 5

Learning Objective:

Identify structure and characteristics of number systems having various bases.

In items 3-1 through 3-58, numbers without a subscript indicating a particular base are written in the decimal system (base ten) unless otherwise indicated.

- 3-1. What is the radix in a senary system?
  - 1\. 6

  <!-- -->

  - 2\. 7

  <!-- -->

  - 3\. 9

  <!-- -->

  - 4\. 16
- The expression $3(10)^3 + 0(10)^2 + 1(10)^1 +$ $1(10)^0$ is a representation by positional values of
  - 1\. 3010

  <!-- -->

  - 

  <!-- -->

  - 2\. 3011 3. 27010

  <!-- -->

  - 4\. 30010
- 3-3. The polynomial form of 543 is
  - 1.500 + 43

  <!-- -->

  - 2.5 + 4 + 3

  <!-- -->

  - 3\. $(5 \times 3) + (4 \times 2) + (3 \times 1)$

  <!-- -->

  - 4\. $5(10)^2 + 4(10)^1 + 3(10)^0$
- 3-4. What is the largest probable system formed by using only the digits 0, 1, and 2? (The greatest digit in the number system with base n is n-1)
  - 1\. Binary

  <!-- -->

  - 2\. Ternary

  <!-- -->

  - 3\. Quaternary

  <!-- -->

  - 4\. Quinary

|         |     |     |     |     |     |
|---------|-----|-----|-----|-----|-----|
| **6** 5 | 64  | 63  | 62  | 61  | 60  |
| 0       | 0   | 5   | 4   | 2   | 3   |

Figure 3A.--Number System

When answering items 3-5 and 3-6 refer to figure 3A and consider characteristics of the number system represented.

- 3-5. What is the radix of the number system?
  - 1\. 6

  <!-- -->

  - 2.4

  <!-- -->

  - 3\. 3

  <!-- -->

  - 4\. 2

- 3-6. What is the value of the digit 4?
  - 1\. 4

  <!-- -->

  - 2\. (4\<sup\>6\</sup\>)\<sup\>2\</sup\>

  <!-- -->

  - 3\. $4 \times 6^2$

  <!-- -->

  - 4\. 6 $\times$ 4\<sup\>2\</sup\>

- 3-7. The expression, $a(7)^2 + a(7)^1 + a(7)^0$ , is a representation by place values of
  - 1\. 210\<sub\>a\</sub\>

  <!-- -->

  - 2\. 2107

  <!-- -->

  - 3\. 777\<sub\>a\</sub\>

  <!-- -->

  - 4\. aaa\<sub\>7\</sub\>

- 3-8. Which of the following is a characteristic of a vicenary system (base 20)?
  - 1\. The radix is two.

  <!-- -->

  - 2\. The number 20 is a digit of the system.

  <!-- -->

  - 3\. The number 12 is not a digit of the system.

  <!-- -->

  - 4\. Ten more symbols are needed than are used in the decimal system.

- - 

  <!-- -->

  - 

- 3-9. The number $B3BD_{16}$ means 1. $B(16)^3 + B(16)^2 + 3(16)^1 + D(16)^0$ 2. $B(16)^3 + 3(16)^2 + B(16)^1 + D(16)^0$ 3. $B(16)^4 + 3(16)^3 + B(16)^2 + D(16)^1$ 4. $B(16)^3 + B(16)^2 + D(16)^1 + 3(16)^0$
  - 

Learning Objective:

Perform addition and subtraction in various number systems.

When answering items 3-10 through 3-20, perform the indicated operation.

- $3-10.411_5 + 434_5 =$
  - 1\. 8005

  <!-- -->

  - 2\. 8455

  <!-- -->

  - 3\. 14005

  <!-- -->

  - 4\. 23105

$$ 3-11. \ 310_5 + 422_5 + 121_5 + 242_5 = $$

- 1\. 10955
- 2\. 12005
- 3\. 2150\<sub\>5\</sub\>
- 4\. 22005

### 3-12. 1110\<sub\>2\</sub\> + 1011\<sub\>2\</sub\> =

- 1\. 11112
- 2\. 100012
- 3\. 110012
- 4\. 111112
- 3-13.7418 + 6428 =
  - 1\. 1383\<sub\>8\</sub\>

  <!-- -->

  - 2\. 1403g

  <!-- -->

  - 3\. 1583\<sub\>8\</sub\>

  <!-- -->

  - 4\. 1603\<sub\>8\</sub\>

$$ 3-14. 386t_{12} + et4t_{12} = $$

- 1\. 116e8\<sub\>12\</sub\>
- 2\. 136e8\<sub\>12\</sub\>
- 3\. 11710\<sub\>12\</sub\>
- 4\. 1361012

3-15. In base 16; if A = 10, B = 11, C = 12, D = 13, E = 14 and F = 15, then $$ CDF_{16} + BCA_{16} = $$

- 1\. 17A9\<sub\>16\</sub\>
- 2\. 1809\<sub\>16\</sub\>
- 3\. 18A9\<sub\>16\</sub\>
- 4\. 235516

### $3-16. \ 2321_5 - 413_5 =$

- 1\. 14035
- 2\. 14085
- 3\. 1903\<sub\>5\</sub\>
- 4\. 19085

$$ 3-17. 11010_2 - 101_2 = $$

- 1\. 10101\<sub\>2\</sub\>
- 2\. 101112
- 3\. 11001\<sub\>2\</sub\>
- 4\. 1111112

$$ 3-18.7521_8 - 3546_8 = $$

- 1\. 37858
- 2\. 37838
- 3\. 3775\<sub\>8\</sub\>
- 4\. 37538

$$ 3-19. t91e_{12} - 8e21_{12} = $$

- 1\. 189t\<sub\>12\</sub\>
- 2\. 18et\<sub\>12\</sub\>
- 3\. 199t\<sub\>12\</sub\>
- 4\. 19et\<sub\>12\</sub\>

$$ 3-20. CAFE_{16} - BEAD_{16} = $$

- 1\. 0C41\<sub\>16\</sub\>
- 2\. 0C51\<sub\>16\</sub\>
- 3\. 1241\<sub\>16\</sub\>
- 4\. 1251\<sub\>16\</sub\>

Recognize characteristics of complements and use complements in solving problems.

- 3-21. If a = the number, b = the complement, and c = the reference power, which equa tion describes subtraction by complements?
  - 1\. a + b = c

  <!-- -->

  - 2\. a b = c

  <!-- -->

  - 3\. a + c = b

  <!-- -->

  - 4\. b + c = a
- 3-22. Which statement is true concerning subtraction by complements?
  - The true remainder of the apparent remainder 0562 is -562.

  <!-- -->

  - 2\. The true remainder of the apparent remainder 0743 is -257.

  <!-- -->

  - 3\. The true remainder of the apparent

  <!-- -->

  - remainder 1432 is -432. 4. The true remainder of the apparent remainder 1652 is +348.
- 3-23. In the binary system, what is the twos complement of zero?
  - 1\. 0

  <!-- -->

  - 2\. 12

  <!-- -->

  - 3\. 10\<sub\>2\</sub\>

  <!-- -->

  - 4\. 112

<!-- -->

- 3-24. What is the twos complement of $10101_2$ ?
  - 1\. 010102

  <!-- -->

  - 2\. 010112

  <!-- -->

  - 3\. 011002

  <!-- -->

  - 4\. 110112
- 3-25. Subtract 1010\<sub\>2\</sub\> from 1000\<sub\>2\</sub\> using complements
  - 1\. -00102

  <!-- -->

  - 2\. -00112

  <!-- -->

  - 3\. -01102

  <!-- -->

  - 4\. -01112

Perform multiplication and division in various number systems.

When answering items 3-26 through 3-35, perform the indicated operation.

- $3-26. 324_5 \times 242_5 =$
  - 1\. 2011135

  <!-- -->

  - 2\. 2332435

  <!-- -->

  - 3\. 2364435

  <!-- -->

  - 4\. 238223\<sub\>5\</sub\>
- $3-27. 1110_2 \times 101_2 =$
  - 1\. 1001102

  <!-- -->

  - 2\. 10001102

  <!-- -->

  - 3\. 10011102

  <!-- -->

  - 4\. 10101102
- $3-28.542_8 \times 42_8 =$
  - 1\. 227648

  <!-- -->

  - 2\. 253448

  <!-- -->

  - 3\. 274048

  <!-- -->

  - 4\. 294248
- $3-29. e6_{12} \times te_{12} =$
  - 1\. t456\<sub\>12\</sub\>

  <!-- -->

  - 2\. t566\<sub\>12\</sub\>

  <!-- -->

  - 3\. e366\<sub\>12\</sub\>

  <!-- -->

  - 4\. e456\<sub\>12\</sub\>
- $3-30. BAD_{16} \times AD_{16} =$
  - 1\. 7936916

  <!-- -->

  - 2\. 7C8D9\<sub\>16\</sub\>

  <!-- -->

  - 3\. 7E3E916

  <!-- -->

  - 4\. 7E42916

<!-- -->

- $3-31.4213_5 + 3_5 =$
  - 1\. 11125

  <!-- -->

  - 2\. 12115

  <!-- -->

  - 3\. 12215

  <!-- -->

  - 4\. 12225
- $3-32.\ 2046_8 \div 11_8 =$
  - 1\. 162\<sub\>8\</sub\>

  <!-- -->

  - 2\. 1668

  <!-- -->

  - 3.186\<sub\>8\</sub\>

  <!-- -->

  - 4\. 189\<sub\>8\</sub\>
- $3-33. 1000010_2 \div 110_2 =$
  - 1\. 11112

  <!-- -->

  - 2\. 11102

  <!-- -->

  - 3\. 10102

  <!-- -->

  - 4\. 10112
- $3-34.7 \text{tee7}_{12} \div 5_{12} =$
  - 1\. 1645212

  <!-- -->

  - 2\. 16t34\<sub\>12\</sub\>

  <!-- -->

  - 3\. 16e74\<sub\>12\</sub\>

  <!-- -->

  - 4\. 16eee\<sub\>12\</sub\>
- 3-35. BEE\<sub\>16\</sub\> + 6\<sub\>16\</sub\>
  - 1\. 1FD\<sub\>16\</sub\>

  <!-- -->

  - 2\. 1C8\<sub\>16\</sub\>

  <!-- -->

  - 3\. 1A9\<sub\>16\</sub\>

  <!-- -->

  - 4\. 19216

Learning Objective:

Given various number systems, convert to other specified number systems.

- 3-36. Convert \${\tt ACE}\_{16}\$ to the decimal system by use of the polynomial form.
  - 1\. 24,322

  <!-- -->

  - 2\. 8,944

  <!-- -->

  - 3\. 4,288

  <!-- -->

  - 4\. 2,766
- 3-37. Convert $7422_{12}$ to the decimal system by snythetic substitution.
  - 1\. 13,194

  <!-- -->

  - 2\. 12,892

  <!-- -->

  - 3\. 12,698 4. 10,488

  <!-- -->

  - 

<!-- -->

- 3-38. When converting $\ensuremath{\mathsf{ABC}}_{16}$ to the decimal system by use of repeated division where the remainders indicate the decimal equivalent, the dividends are divided by
  - 1\. A

  <!-- -->

  - 2\. ABC

  <!-- -->

  - 3\. 10

  <!-- -->

  - 4\. 16
- 3-39. Convert $6456_{12}$ to the decimal system by use of repeated division where the remainders indicate the decimal equivalent. The second quotient equals
  - 1\. 72

  <!-- -->

  - 2.84

  <!-- -->

  - 3.88

  <!-- -->

  - 4\. 92
- 3-40. What is the order of remainders (resulting from repeated division) which represent $6456_{12}$ in the decimal system?
  - 1\. 1011 2. 11010

  <!-- -->

  - 

  <!-- -->

  - 3\. 11101

  <!-- -->

  - 4\. 11110
- Convert the decimal to the given non-decimal in items 3-41 through 3-45.
- 3-41. Convert 415 to base five.
  - 1\. 2705

  <!-- -->

  - 2\. 2450\<sub\>5\</sub\>

  <!-- -->

  - 3\. 31305

  <!-- -->

  - 4\. 34905
- 3-42. Convert 1212 to base eight.
  - 1\. 22478

  <!-- -->

  - 2\. 2274

  <!-- -->

  - 3\. 24278

  <!-- -->

  - 4\. 24728
- 3-43. Convert 12468 to base 12.
  - 1\. 7207\<sub\>12\</sub\>

  <!-- -->

  - 2\. 7270\<sub\>12\</sub\>

  <!-- -->

  - 3\. 7702\<sub\>12\</sub\>

  <!-- -->

  - 4\. 772012
- 3-44. Convert 24862 to base 16.
  - 1\. 611E\<sub\>16\</sub\>

  <!-- -->

  - 2\. 61E1\<sub\>16\</sub\>

  <!-- -->

  - 3\. 6E11\<sub\>16\</sub\>

  <!-- -->

  - 4\. Ell6\<sub\>16\</sub\>

<!-- -->

- 3-45. Convert 69 to base 2.
  - 1\. 10001012

  <!-- -->

  - 2\. 10001102

  <!-- -->

  - 3\. 10010012

  <!-- -->

  - 4\. 10011002
- 3-46. Convert $642_{12}$ to the base eight by going through base ten.
  - 1\. 12268

  <!-- -->

  - 2\. 1262\<sub\>8\</sub\>

  <!-- -->

  - 3\. 1622\<sub\>8\</sub\>

  <!-- -->

  - 4\. 2621\<sub\>8\</sub\>
- 3-47. Convert 23425 to the base twelve without going through base ten.
  - 1\. 21e\<sub\>12\</sub\>

  <!-- -->

  - 2\. 24e\<sub\>12\</sub\>

  <!-- -->

  - 3\. 2e4\<sub\>12\</sub\>

  <!-- -->

  - 4\. e42\<sub\>12\</sub\>
- 3-48. Convert 234, to base two without going through base ten.
  - 1\. 10000112

  <!-- -->

  - 2\. 10001012

  <!-- -->

  - 3\. 10001102

  <!-- -->

  - 4\. 10010012
- 3-49. Convert $452_8$ to base twelve by the explosion method.
  - 1\. 3t0\<sub\>12\</sub\>

  <!-- -->

  - 2\. 2t0\<sub\>12\</sub\>

  <!-- -->

  - 3\. 20t\<sub\>12\</sub\>

  <!-- -->

  - 4\. 22212
- 3-50. Convert $\text{CA2}_{16}$ to base five by the explosion method.
  - 1\. 1004415

  <!-- -->

  - 2\. 1004405

  <!-- -->

  - 3\. 1004145

  <!-- -->

  - 4\. 1004045
- 3-51. Separate $1101101_2$ into groups for converting to base eight.
  - 100 1. 110 110

  <!-- -->

  - 2\. 110 110

  <!-- -->

  - 3\. 110 001 101

  <!-- -->

  - 4\. 001 101 10
- 3-52. Convert $110001111_2$ to base sixteen.
  - 1\. 18F\<sub\>16\</sub\>

  <!-- -->

  - 2\. 18916

  <!-- -->

  - 3\. 14916

  <!-- -->

  - 4\. 11416

<!-- -->

- 3-53. Convert $471_8$ to base two.
  - 1\. 100011101\<sub\>2\</sub\>

  <!-- -->

  - 2\. 100110101\<sub\>2\</sub\>

  <!-- -->

  - 3\. 100111001\<sub\>2\</sub\>

  <!-- -->

  - 4\. 1001110112
- 3-54. Convert 84 to the Binary Coded Decimal (BCD).
  - 1\. 1100

  <!-- -->

  - 2\. 10000100

  <!-- -->

  - 3\. 10000101

  <!-- -->

  - 4\. 10010100
- 3-55. Convert the Binary Coded Decimal $011101000010\ \text{to}\ \text{a}\ \text{decimal}.$
  - 1\. 343

  <!-- -->

  - 2\. 742

  <!-- -->

  - 3\. 743

  <!-- -->

  - 4\. 752

<!-- -->

- 3-56. A disadvantage of the BCD is that the code does not provide a "decimal" carry.
- 3-57. Add 18 and 43 in the excess three code.
  - 1\. 0100 0100

  <!-- -->

  - 2\. 1000 0010

  <!-- -->

  - 3\. 1001 0100

  <!-- -->

  - 4\. 1100 0010
- 3-58. Find the nines complement of 3 in the excess three code.
  - 1\. 0111

  <!-- -->

  - 2\. 1000

  <!-- -->

  - 3\. 1001

  <!-- -->

  - 4\. 1010

### Assignment 4

### Sets and Subsets; Boolean Algebra

Textbook Assignment: Chapters 6 and 7

Learning Objective:

Recognize terms and symbols concerning sets and subsets and the symbolic use of Venn diagrams.

- 4-1. Which notation is an example of a set builder notation?
  - 1\. A, B, C, · · ·

  <!-- -->

  - 

  <!-- -->

  - {r, s, t, u, n, w} {y \| y is divisible by 5}

  <!-- -->

  - 4\. "The set of numbers between two and ten"
- 4-2. If set $B = \{-3, 0, 3, 6, \cdots\}$ , which of the following is true concerning the elements of B?
  - 1\. 3¢B

  <!-- -->

  - 2\. $4\epsilon B$

  <!-- -->

  - 3\. 9EB

  <!-- -->

  - 4\. 8εΒ
- 4-3. Which statement correctly matches finite or infinite with the given set?
  - 1\. If set $R = \{5, 10, 15, 20, \cdots\}$ , then set R is finite.

  <!-- -->

  - 2\. If set $M = \{x \mid x \text{ is a plant on earth}\}$ , then set M is finite.

  <!-- -->

  - 3\. If set $D = \{x \mid x \text{ is an even integer}\}$ , then set D is finite.

  <!-- -->

  - 4\. If set B = {the days in a year}, then set B is infinite.
- 4-4. Which of the following two sets are equal?
  - 1\. $A = \{a, b, c\}, B = \{b, c, d\}$

  <!-- -->

  - 

  <!-- -->

  - 2\. $A = \{4, 8, 6, 6\}, B = \{4, 8, 6\}$ 3. $A = \{5, 4, 6, 3\}, B = \{5, 3, 7, 4\}$ 4. $A = \{x | x^2  5x = -4\}, B = \{2, 3\}$

  <!-- -->

  - 
- 4-5. The set B = $\{x \mid x^2 = 16, x \text{ is even}\}\ $ is an example of a null set.
- 4-6. If set $A = \{4, 6, 8, 10, 12\}$ , which of the following values of B is a subset of A? 1. $B = \{8\}$
  - 

  <!-- -->

  - 

  <!-- -->

  - 2\. B = {7, 9} 3. B = {6, 7, 8} 4. B = {10, 12, 14}

<!-- -->

- 4-7. Which of the following pair of sets is comparable?
  - 1\. $A = \{7, 8, 9\}, B = \{6, 7, 8\}$

  <!-- -->

  - 2\. $A = \{3, 5, 7\}, B = \{5, 6\}$

  <!-- -->

  - 3\. $A = \{4, 5, 6\}, B = \{5\}$

  <!-- -->

  - 4\. $A = \{6, 9\}, B = \{8, 7\}$
- 4-8. Which of the following represents a universal set?
  - 1\. The natural numbers

  <!-- -->

  - 2\. The Greek alphabet

  <!-- -->

  - 3\. The animals of the earth

  <!-- -->

  - 4\. All of the above
- 4-9. If set $A = \{1, 2, 3, 4, 5\}$ , how many subsets does A contain?
  - 1\. 32

  <!-- -->

  - 2\. 16

  <!-- -->

  - 3\. 8

  <!-- -->

  - 5 4.
- 4-10. Which of the following pairs of sets are disjoint?
  - 

  <!-- -->

  - 1\. A = {a, b, c}, B = {r, s, t} 2. A = {b, e, g}, B = {d, e, f}

  <!-- -->

  - 3\. $A = \{3, 4, 5\}, B = \{5, 6, 7\}$

  <!-- -->

  - 4\. $A = \{3, 6, 9\}, B = \{4, 6, 8\}$
- 4-11. Which Venn-Euler diagram represents DCE?

[Figure, page 215]

[Figure, page 215]

[Figure, page 215]

2\.

[Figure, page 215]

Perform the operations of union, intersection, difference, and complement on sets.

- 4-12. If set A = {2, 4, 5, 6, 8} and set B = {3, 6, 9}, what is AUB? 1. {3, 6, 9} 2. {2, 4, 5, 8} 3. {2, 3, 5, 6, 8, 9} 4. {2, 3, 4, 5, 6, 8, 9}
- 4-13. If set A = {1, 3, 5, 6, 7}, and set B = {3, 4, 5, 6}, what is A $\text{N}$ B? 1. {1, 3, 4, 5, 6, 7} 2. {3, 5, 6} 3. {1, 4, 7} 4. {1, 7}
- 4-14. If set A = {2, 3, 4, 5} and set B = {3, 5, 7}, what is B A? 1. {7} 2. {2, 4} 3. {2, 7} 4. {3, 5}

Use the following information for items 4-15 through 4-18. $A = \{2, 4, 6\}, B = \{4, 5, 6\}, C = \{3, 5, 7\}, and the universe <math>U = \{1, 2, 3, 4, 5, 6, 7, 8\}.$

- 4-15. The set $\overline{C}$ equals 1. {3, 5, 7} 2. {1, 2, 3, 6, 8} 3. {1, 2, 4, 6, 8} 4. {1, 3, 5, 7, 8}
- 4-16. The set (AUB) equals 1. {1, 2, 7, 8} 2. {1, 3, 7, 8} 3. {2, 4, 5, 6} 4. {3, 4, 5, 6}
- 4-17. The set (ANB) equals 1. {4, 6} 2. {1, 3, 7, 8} 3. {2, 4, 5, 6} 4. {1, 2, 3, 5, 7, 8}
- 4-18. The set (A C) equals 1. {1, 8} 2. {2, 4, 6} 3. {1, 2, 4, 6, 8} 4. {1, 3, 5, 7, 8}

Learning Objective:

Identify algebraic laws regarding sets.

4-19. BUB and B $\Pi\, \text{U}$ obey the idempotent law of sets.

- 4-20. Which of the following is an example of the distributive law of sets?
  - 1\. $XU(Y \cap Z) = (X \cup Y) \cap (X \cup Z)$

  <!-- -->

  - 2\. $(X \cap Y) \cap Z = X \cap (Y \cap Z)$

  <!-- -->

  - 3\. $(\overline{X} \cap \overline{Y}) = \overline{X} \cup \overline{Y}$

  <!-- -->

  - 4\. XUY = YUX
- 4-21. The expression $(X \cup Y) \cup Z = X \cup (Y \cup Z)$ is an example of which law of sets?
  - 1\. Idempotent law

  <!-- -->

  - 2\. Commutative law

  <!-- -->

  - 3\. Associative law

  <!-- -->

  - 4\. Distributive law
- 4-22. LUK = KUL obeys the commutative law.

In items 4-23 through 4-26 select the example that represents the given law of sets.

- 4-23. Identity law.
  - 1\. $M \cup M = M$

  <!-- -->

  - 2\. $M \cap \emptyset = \emptyset$

  <!-- -->

  - 3\. $M \cap \overline{M} = \emptyset$

  <!-- -->

  - 4\. $MU\overline{M} = U$
- 4-24. Complement law.
  - 1\. $P \cup \overline{P} = U$

  <!-- -->

  - 2\. $P \cap P = P$

  <!-- -->

  - 3\. $P \cap U = P$

  <!-- -->

  - 4\. $P \cap \emptyset = \emptyset$
- 4-25. DeMorgan's law.
  - 1\. LUU = U

  <!-- -->

  - 2\. LUK = KUL

  <!-- -->

  - 3\. $\overline{L \cap K} = \overline{L} \cup \overline{K}$

  <!-- -->

  - 4\. $(L \cap K) \cap N = L \cap (K \cap N)$
- 4-26. If $(A \cap B) \cap (B \cup C) = A \cap B$ , then by the principle of duality which equation is a valid theorem?
  - 1\. $(A \cap B) \cup (B \cup C) = B \cup C$

  <!-- -->

  - 2\. $(A \cup B) \cup (B \cap C) = A \cup B$

  <!-- -->

  - 3\. $(A \cap C) \cup (A \cup B) = A \cup B$

  <!-- -->

  - 4\. (AUB)U(BUC) = AUB

Learning Objective:

Identify classes and elements of Boolean algebra and their relationships to Venn diagrams.

- 4-27. Classes in binary Boolean algebra are formed only by elements having
  - 1\. no stable states

  <!-- -->

  - 2\. one stable state

  <!-- -->

  - 3\. two stable states

  <!-- -->

  - 4\. two unstable states

[Figure: Figure 4A.--Venn diagram]

- Items 4-28 through 4-34 refer to figure 4A.
- 4-28. The class "not A or not B" is represented by the shaded area in diagram
  - 1\. (A)

  <!-- -->

  - 2\. (C)

  <!-- -->

  - 3\. (E)

  <!-- -->

  - 4\. (F)
- 4-29. In what diagrams does the shaded area represent a minter-m class?
  - 1\. (A) and (E)

  <!-- -->

  - 2\. (B) and (E)

  <!-- -->

  - 3\. (A), (B), (E)

  <!-- -->

  - 4\. (B), (C), (D), and (F)
- 4-30. What class is represented by the unshaded area in diagram (F)?
  - 1\. A and not B

  <!-- -->

  - 2\. B and not A

  <!-- -->

  - 3\. A or not B

  <!-- -->

  - 4\. B or not A

<!-- -->

- 4-31. In what diagrams does the shaded area represent a maxterm class?
  - 1\. (A) and (C)

  <!-- -->

  - 2\. (C), (D), (E)

  <!-- -->

  - 3\. (B), (C), (D), and (F)

  <!-- -->

  - 4\. (A), (C), (D), and (F)
- 4-32. Let A represent cruisers and B represent flagships. If the shaded area of diagram (A) represents all ships that are neither cruisers nor flagships, the universal class with respect to this diagram consists of all
  - 1\. ships

  <!-- -->

  - 2\. cruisers and flagships

  <!-- -->

  - 3\. ships and objects that are not ships

  <!-- -->

  - 4\. ships that are neither cruisers nor flagships
- 4-33. What class (written in Boolean algebra notation) is represented by the shaded area in diagram (D)?
  - 1\. AB

  <!-- -->

  - 2.A+B

  <!-- -->

  - 3.A+B

  <!-- -->

  - 4.B+A
- 4-34. Classes represented by the shaded areas of which of the two diagrams are complements of each other?
  - 1\. (A) and (B)

  <!-- -->

  - 2\. (B) and (E)

  <!-- -->

  - 3\. (C) and (D)

  <!-- -->

  - 4\. (D) and (F)

Identify logic operations in relation to Venn and logic diagrams, truth tables, and switching circuits.

- 4-35. If A = 1 and B = 0, what is the value of
  - f(A,B) = AB?

  <!-- -->

  - 1\. 0

  <!-- -->

  - 2\. 1

  <!-- -->

  - 3\. 10 4. 0 \< f(A,B) \< 1

[Figure, page 218]

Figure 4B.--Logic Symbols.

(Note: Notice that some of the logic symbols in your textbook differ but are equal.) For example, the logic symbol and the logic symbol

[Figure, page 218]

[Figure, page 218]

In items 4-36 through 4-39, select a logic symbol from figure 4B that is equivalent to the shaded area of the indicated Venn diagram in Figure 4A.

- 4-36. Venn diagram (C).
  - 1\. (H)

  <!-- -->

  - 

  <!-- -->

  - 2\. (I) 3. (L)

  <!-- -->

  - 4\. (N)
- 4-37. Venn diagram (D).
  - 

  <!-- -->

  - 1\. (J) 2. (L) 3. (M)

  <!-- -->

  - 

  <!-- -->

  - 4\. (N)
- 4-38. Venn diagram (A).
  - 1\. (H)

  <!-- -->

  - 2\. (K)

  <!-- -->

  - 3\. (M)

  <!-- -->

  - 4\. (N)

<!-- -->

- 4-39. Venn diagram (E).
  - 1\. (G)

  <!-- -->

  - 2\. (I)

  <!-- -->

  - 3\. (K)

  <!-- -->

  - 4\. (L)

Items 4-40 through 4-45 refer to figure 4B.

- 4-40. What is the Boolean algebra notation for symbol (H)?
  - 1\. $\overline{AB}$

  <!-- -->

  - 2\. $\overline{A} + \overline{B}$

  <!-- -->

  - 3\. $\overline{A + B}$

  <!-- -->

  - 4\. $A\overline{B} + \overline{A}B$
- 4-41. What is the Boolean algebra notation for symbol (J)?
  - 1\. AB

  <!-- -->

  - 2\. $\overline{A} + B$

  <!-- -->

  - 3\. $\overline{A + B}$

  <!-- -->

  - 4\. $\overline{A}B + B$
- 4-42. What symbol represents $f(A,B) = \overline{A}B$ ?
  - 1\. (J)

  <!-- -->

  - 2\. (K)

  <!-- -->

  - 3\. (M)

  <!-- -->

  - 4\. (N)
- 4-43. The output of (N) is zero when the inputs
  - 1\. A = 0, B = 0

  <!-- -->

  - 2\. A = 0, B = 1

  <!-- -->

  - 3\. A = 1, B = 0

  <!-- -->

  - 4\. A = 1, B = 1
- 4-44. What symbol represents a circuit that has a zero output only when the inputs are A = 1, B = 0? (This means that there is an output when A = 0, B = 1; A = 1, B = 1; and A = 0, B = 0.)
  - 1\. (H)

  <!-- -->

  - 2\. (J)

  <!-- -->

  - 3\. (M)

  <!-- -->

  - 4.(N)
- 4-45. The truth tables of what two symbols are identical?
  - 1\. (H) and (L)

  <!-- -->

  - 2\. (J) and (N)

  <!-- -->

  - 3\. (K) and (L)

  <!-- -->

  - 4\. (M) and (N)

Determine the outputs of logic diagrams and the least number of gates required for a given output.

In items 4-46 through 4-48, find the output of the indicated logic diagrams.

[Figure, page 219]

- 1\. A + B + C
- 2\. A + BC
- 3\. AB + C
- 4\. ABC

[Figure, page 219]

- 1\. $(\overline{A + B})$ (CD)
- 2\. $(\overline{A + B}) + CD$
- 3\. (A + B) + (C + D)
- 4\. $(\bar{A} + \bar{B}) + (C + D)$

4-48. B C D E

- 1\. $(\overline{ABC})$ (DE)
- 2\. ABC + DE
- 3\. $\overline{ABC}$ + DE
- 4\. $\overline{ABC}$ + (D + E)

In items 4-49 and 4-50, determine how many gates are needed to construct the simplest possible logic diagram for the Boolean expression given.

- 1\. 4
- 2\. 3
- 3\. 2
- 4\. 1

$$ 4-50. (A + B)C + DE. $$

- 1\. 3
- 2\. 4
- 3\. 5 4. 6

Learning Objective:

Identify basic laws which represent given Boolean expressions.

- 4-51. A series circuit consists of a battery, B; two switches, X and Y; and a lamp L. The components are connected in the order, B, X, Y, L, and the lamp lights when both switches are closed. The fact that the operation of the circuit is unchanged when the order of the components is changed to B, Y, X, L, demonstrates what basic law of Boolean algebra?
  - 1\. Associative

  <!-- -->

  - 2\. Idempotent

  <!-- -->

  - 3\. Complementary

  <!-- -->

  - 4\. Commutative

In items 4-52 through 4-56, select the law of Boolean algebra that represents the given expression.

- 4-52. C + 1 = 1.
  - 1\. Law of union

  <!-- -->

  - 2\. Law of identity

  <!-- -->

  - 3\. Law of dualization

  <!-- -->

  - 4\. Law of intersection
- 4-53. LM + $\overline{LM}$ = 1.
  - 1\. Commutative law

  <!-- -->

  - 2\. Complementary law

  <!-- -->

  - 3\. Law of identity

  <!-- -->

  - 4\. Law of double negation
- 4-54. D + DF = D.
  - 1\. Law of union

  <!-- -->

  - 2\. Commutative law

  <!-- -->

  - 3\. Law of absorption4. Law of intersection
- 4-55. Z + Z = Z.
  - 1\. Idempotent law

  <!-- -->

  - 2\. Law of union

  <!-- -->

  - 3\. Law of absorption

  <!-- -->

  - 4\. Law of intersection
- 4-56. (L + P) (L + D) = L + PD.
  - 1\. Associative law

  <!-- -->

  - 2\. Commutative law

  <!-- -->

  - 3\. Complementary law

  <!-- -->

  - 4\. Distributive law

### Assignment 5

### Boolean Simplification; Matrices and Determinants

Textbook Assignment: Chapters 8 and 9

### Learning Objective:

Determine the order of expressions and identify and use laws of Boolean algebra in simplifying expressions.

- 5-1. What is the order of the expression A(B + C) + B?
  - 1\. 1st 2. 2nd

  <!-- -->

  - 

  <!-- -->

  - 3\. 3rd

  <!-- -->

  - 4\. 4th
- 5-2. Which expression is of the fifth order?
  - 1\. \[(pr + qt)s\]v

  <!-- -->

  - 

  <!-- -->

  - 2\. \[s(p + r) + q\]r + t3. \[p(rt + s) + q\]v + w

  <!-- -->

  - 4\. (pr + st + pq + vw)w + rs + vq

In items 5-3 through 5-8, the right-hand member of the given identity represents a simplification of the left-hand member by use of some of the basic laws listed below. Select the number(s) of the laws that directly apply to the simplification. Note that the groups of numbers are listed numerically and not necessarily in the order that they are applied.

> Commutative Law 1.

$$ AB = BA $$ $A + B = B + A$

2\. Idempotent Law

$$ AA = A $$ $A + A = A$

- Law of Double Negation
- $\overline{\overline{A}} = A$ Complementary Law

$$ A\overline{A} = 0 $$ $A + \overline{A} = 1$

Law of Intersection

$$ A \cdot 1 = A \qquad A \cdot 0 = 0 $$

Law of Union

$$ A + 1 = 1 $$ $A + 0 = A$

7\. Distributive Law

$$ A(B + C) = AB + AC $$

A + BC = (A + B) (A + C)

8\. Law of Absorption

$$ A(A + B) = A \qquad A + AB = A $$

Associative Law

$$ A(BC) = (AB)C $$

$$ A + (B + C) = (A + B) + C $$

10\. Law of Identity

$$ A = A $$ $\overline{A} =$

- 5-3. $(\overline{BA})$ $(\overline{AB})$ = AB
  - 1\. 1, 2, and 3

  <!-- -->

  - 2\. 1, 3, and 4

  <!-- -->

  - 3\. 2, 3, and 4

  <!-- -->

  - 4\. 3 and 4

5-4. (AB) $$ (\overline{AB}) = 0 $$

- 1\. 2
- 2\. 3
- 3\. 4 4. 6

5-5. $$ AB\overline{B} = 0 $$

- 1\. 2 and 4
- 2\. 4 and 5
- 3\. 4 and 6
- 4\. 5 and 6

5-6. $$ \overline{A} $$ + (B + $\overline{B}$ )A = A (Use the complementary law first.)

- 1\. 1, 2, 4, and 5
- 2\. 1, 4, 5, and 6
- 3\. 2, 3, 4, and 5
- 4\. 3, 4, 5, and 6

$$ 5-7. $$ $A\overline{B} + AB = A$

- 1\. 2, 3, and 5
- 2\. 2, 4, and 6
- 
- 3\. 3, 5, and 7 4. 4, 5, and 7

5-8. $$ \overline{A} + \overline{A}B = \overline{A} $$ (Do not solve by means of distributive law, the law of intersection, or the law of union.)

- 1\. 3
- 2\. 4
- 3\. 8
- 

In items 5-9 and 5-10, simplify the expressions given using DeMorgan's Theorem.

5-9. $$ (\overline{AB} + \overline{B} + \overline{A}) $$ (CC)

- 1\. AB
- 2\. ABC
- 3\. $\overline{ABC}$
- 4\. AB + $\overline{C}$

5-10. $$ (A + B + C) (A + B + \overline{C}) (A + B) $$

- 1\. ĀB
- 2\. ABC
- 3\. $\overline{AB} + \overline{AB}$
- 4\. A + B + C

In items 5-11 through 5-17, simplify the given expression using the fundamental Boolean laws.

$$ 5-11 $$ . AB + AC + ABC.

- 1\. ABC
- 2\. A + BC
- 3\. A(B + C)
- 4\. A(A + B + C)

5-12. $$ A + B + B $$ .

- 1\. 1
- 2\. 0
- 3\. x
- 4\. x + y

5-13. $$ \overline{AB} $$ + AB.

- 1\. A + B
- 2\. $\underline{A} + \overline{B}$
- 3\. $\overline{A} + B$
- 4\. $\overline{A} + \overline{B}$

5-14, $$ A(A + B)(\overline{A} + \overline{B}) $$ .

- 1\. 0 2. 1
- 
- 3\. $A\overline{B}$
- 4\. A + B

5-15. $$ AB\overline{B} + A\overline{A}B $$ .

- 1\. 0
- 2\. 1
- 3\. A
- 4\. A + B

5-16. $$ \overline{(A+\overline{B})(A+B)(\overline{B}+C)(\overline{B}+\overline{C})} $$ .

- 1\. AB
- 2\. A + B
- 3\. $\overline{A} + B$
- 4\. A + B + C

$$ 5-17 $$ . $\overline{A}C + \overline{A}\overline{C} + B\overline{D} + BD$

- 1\. $\overline{A} + B$
- 2\. $\overline{A}B + \overline{C}\overline{D}$
- 3\. $\overline{A}C + BD$
- 4\. $\overline{AC} + \overline{BD}$

Learning Objective:

Convert a given expression to minterm form, and correlate Veitch diagrams with Boolean expressions.

5-18. Convert $\overrightarrow{ABC}$ + B(D + E) to minterm form.

- 1\. $\angle ABC + BD + BE$
- 2\. $\overline{ABC}$ + BD + BE
- 3\. $\overline{A}$ + BC + BD + BE
- 4\. $\overline{A}$ + BC + B(D + E)

5-19. How many squares are needed in a Veitch diagram for six variables?

- 1\. 8
- 2\. 36
- 3\. 48
- 4.64

[Figure, page 221]

Figure 5A.--Veitch diagrams for three variables.

Items 5-20 and 5-21 refer to figure 5A.

5-20. $f(A,B,C) = ABC + AB\overline{C} + \overline{ABC} + \overline{ABC} + \overline{ABC}$

is represented by which diagram?

- 1\. (A)
- 2\. (B)
- 3\. (C)
- 4\. (D)

5-21. Which function is represented by diagram (C)?

- 1\. B + C
- 2\. $B + \overline{B}\overline{C}$
- 3\. $\overline{AC} + B$
- 4\. $B(\overline{A} + \overline{C})$

5-22. Which Boolean expression describes the Veitch diagram below with the least terms possible?

[Figure, page 222]

- 1\. $\overline{BC} + AC\overline{B} + ABC$
- 2\. $\overline{BC} + AC$
- 3\. $\overline{BC} + AB$
- 4\. AC + $\overline{B}$

[Figure, page 222]

[Figure, page 222]

Figure 5B.--Veitch diagrams.

In items 5-23 through 5-26, select the simplified Boolean expression representing the indicated diagram in figure 5B.

- 5-23. Diagram (A).
  - 1\. $\overline{ABC}$ + D

  <!-- -->

  - 2\. $\vec{A}\vec{B}\vec{C} + \vec{B}D$

  <!-- -->

  - 3\. $\overline{A}\overline{B}\overline{C}\overline{D} + \overline{B}D + B\overline{D}$

  <!-- -->

  - 4\. $A\overline{C}D + \overline{A}CD + \overline{A}\overline{B}D$
- 5-24. Diagram (B).
  - 1\. $\overline{A}C + BCD + \overline{C}\overline{D}$

  <!-- -->

  - 2\. $A\overline{C}\overline{D} + \overline{A}D + BCD$

  <!-- -->

  - 3\. ABCD + $\tilde{A}$ CD

  <!-- -->

  - 4\. $A\overline{C}\overline{D} + \overline{A}CD$
- 5-25. Diagram (C).
  - 1\. $A\overline{C} + B + D$

  <!-- -->

  - 2\. $ABD + \overline{B}\overline{D} + \overline{A}\overline{B}\overline{C}$

  <!-- -->

  - 3\. $A\overline{C} + ABD + \overline{A}\overline{B}D + \overline{B}\overline{C}$

  <!-- -->

  - 4\. $A\overline{C}\overline{D} + ABCD + A\overline{B}D + \overline{A}\overline{B}\overline{C}\overline{D}$
- 5-26. Diagram (D).
  - 1\. $\frac{3}{A}$ + B

  <!-- -->

  - 2\. $\overline{A}C + B\overline{D}$

  <!-- -->

  - 3\. AB + $\overline{B}\overline{D}$ + $\overline{D}C$

  <!-- -->

  - 4\. $AB\overline{D} + \overline{A}C + \overline{A}\overline{B}$

Learning Objective:

Recognize the laws of matrix algebra and perform indicated operations of matrix algebra on given matrices.

5-27. What is the matrix for the linear equations

$$ 4x - 2y = 5 $$  
$x + 3y = 1$ ?

- $\begin{bmatrix} 4 & 5 & 2 \\ 1 & 3 & 1 \end{bmatrix}$
- \$\begin{bmatrix} 2 & \begin{bmatrix} 4 & 2 & 5 \\ 1 & 3 & 1 \end{bmatrix}\$
- 3\. $\begin{bmatrix} 4 & -2 & 5 \\ 1 & 3 & 1 \end{bmatrix}$
- $\begin{array}{cccc}
  4 \cdot & \begin{bmatrix} 1 & 1 & 2 \\ 4 & 5 & 3 \end{bmatrix}
  \end{array}$
- 5-28. What are the dimensions of the matrix

$$ A = \begin{bmatrix} 2 & 4 & 2 & 1 \\ 3 & 1 & 2 & 4 \end{bmatrix} \quad ? $$

- 1\. A\<sub\>4x2\</sub\>
- 2\. A\<sub\>3x3\</sub\>
- 3\. $A_{3x2}$
- 4\. A\<sub\>2x4\</sub\>

5-29. Which pair of matrices is equal?

1\. $$ A = \begin{bmatrix} 1 & -2 \\ 0 & 4 \end{bmatrix} $$ $B = \begin{bmatrix} \frac{-4}{4} & \frac{-6}{3} \\ \frac{-4}{2} & 0 \end{bmatrix}$

$$ B = \begin{bmatrix} -4 & -6 \\ 4 & 3 \\ -4 & 0 \end{bmatrix} $$

2\. $$ A = \begin{bmatrix} 1 & -2 \\ 0 & 4 \end{bmatrix} \qquad B = \begin{bmatrix} 0 & 4 \\ 1 & -2 \end{bmatrix} $$

$$ B = \begin{bmatrix} 0 & 4 \\ 1 & -2 \end{bmatrix} $$

3\. $$ A = \begin{bmatrix} 1 & -2 \\ 0 & 4 \end{bmatrix} $$ $B = \begin{bmatrix} 1 & -\frac{4}{2} \\ 0 & 4 \end{bmatrix}$

$$ B = \begin{bmatrix} 1 & -\frac{4}{2} \\ 0 & 4 \end{bmatrix} $$

4\. $$ A = \begin{bmatrix} 1 & -2 \\ 0 & 4 \end{bmatrix} $$ $B = \begin{bmatrix} -2 & -4 \\ 2 & -2 \\ 4 & 0 \end{bmatrix}$

$$ B = \begin{bmatrix} \frac{-2}{2} & \frac{-4}{-2} \\ 4 & 0 \end{bmatrix} $$

5-30. What are the dimensions of the transpose of the matrix $\begin{bmatrix} 2 & 4 & 3 & 2 \\ 2 & 1 & 2 & 1 \end{bmatrix}$

- 1\. 4 x 3
- 2\. 4 x 2 3. 3 x 2
- 

4\. 2 x 4

5-31. Find the unknown elements in the following equal matrices. $\begin{bmatrix} x & 4 \\ 2 & y \end{bmatrix} = \begin{bmatrix} 1 & 4 \\ 2 & 1 \end{bmatrix}$

- 
- 1\. x = 1, y = 12. x = 1, y = 2
- 
- 3\. x = 2, y = 44. x = 4, y = 2

5-32. Add the matrices A and B if A = $\begin{bmatrix} 3 & 2 \\ 2 & 1 \end{bmatrix}$ and B = $\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$

- 
- $2. \quad \begin{bmatrix} 3 & 5 \\ 5 & 5 \end{bmatrix}$
- 
- 4\. $\begin{bmatrix} 3 & 1 & 2 & 2 \\ 2 & 3 & 1 & 4 \end{bmatrix}$

5-33. Subtract B from A if A = $\begin{bmatrix} 4 & 2 \\ 0 & 1 \end{bmatrix}$

$$ B = \begin{bmatrix} 1 & 2 \\ 1 & 1 \end{bmatrix} $$

- 1\. $\begin{bmatrix} 3 & \overline{0} \\ 1 & 0 \end{bmatrix}$
- $\begin{bmatrix} 3 & 0 \\ -1 & 0 \end{bmatrix}$
- 3\. $\begin{bmatrix} 3 & 0 \\ 1 & 2 \end{bmatrix}$
- 

5-34. Solve for the variable matrix in

$$ \begin{bmatrix} w & x \\ y & z \end{bmatrix} + \begin{bmatrix} 2 & 1 \\ -3 & 4 \end{bmatrix} = \begin{bmatrix} 5 & -1 \\ 2 & -2 \end{bmatrix} $$

- 1\. $\begin{bmatrix} \mathbf{w} & \mathbf{x} \\ \mathbf{y} & \mathbf{z} \end{bmatrix} = \begin{bmatrix} 7 & 0 \\ -1 & 2 \end{bmatrix}$
- $\begin{bmatrix} \mathbf{w} & \mathbf{x} \\ \mathbf{y} & \mathbf{z} \end{bmatrix} = \begin{bmatrix} -3 & 2 \\ -5 & 6 \end{bmatrix}$
- 3\. $\begin{bmatrix} w & x \\ y & z \end{bmatrix} = \begin{bmatrix} 3 & -2 \\ 5 & -6 \end{bmatrix}$
- 4\. $\begin{bmatrix} w & x \\ y & z \end{bmatrix} = \begin{bmatrix} 3 & -2 \\ -1 & -6 \end{bmatrix}$

5-35. Multiply the matrix $\begin{bmatrix} 3 & 2 & 1 \\ 4 & 2 & 5 \end{bmatrix}$ by the scalar quantity of 4.

- 1\. $\begin{bmatrix} 12 & 8 & 4 \\ 16 & 8 & 20 \end{bmatrix}$ 2. $\begin{bmatrix} 12 & 8 & 4 \\ 4 & 2 & 5 \end{bmatrix}$
- 
- 3\. $\begin{bmatrix} 6 & 4 & 2 \\ 8 & 4 & 10 \end{bmatrix}$
- 4\. $\begin{bmatrix} 3 & 2 & 1 \\ 16 & 8 & 20 \end{bmatrix}$

Multiply the given matrices in items 5-36 and 5-37.

$5-36. \quad \begin{bmatrix} 2 & 3 \\ 3 & 2 \end{bmatrix} \quad \begin{bmatrix} 4 & 5 \\ 4 & 3 \end{bmatrix} =$

- 1\. $\begin{bmatrix} 6 & 20 \\ 6 & 12 \end{bmatrix}$
- 
- 
- 

<!-- -->

- 5-37. \[5 4 2\] 1. \[24\] 2. \[27\] 3. \[31\] 4. \[33\]
- 5-38. Matrix multiplication obeys the commutative law.
- 5-39. Matrix multiplication obeys the associative law.

Solve for determinants and inverses of matrices.

- 5-40. Evaluate the determinant of the matrix $\begin{bmatrix} 4 & 2 \\ 3 & 3 \end{bmatrix}$ 1. 18 2. 6 3. -1
- 5-41. Solve for the determinant of the matrix 3 2 1 2
  - 3\. 1 4. -1

4\. -6

- 5-42. The product of a matrix \${\bf A\_{2x2}}\$ and its inverse matrix \${\bf A\_{2x2}^{-1}}\$ is
  - $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$ 2. \[0 1\] 1 0

  <!-- -->

  - 3\. \[1 0\]

  <!-- -->

  - 
- Before answering items 5-43 through 5-46, calculate the inverse matrix $(A^{-1})$ of the matrix $\begin{bmatrix} 3 & -1 \\ 3 & 2 \end{bmatrix}$ by the method given in your textbook.
- 5-43. Which matrix results when the necessary interchange of numbers and change of signs is performed in calculating the inverse matrix $\begin{pmatrix} A^{-1} \end{pmatrix}$ of A?
  - $1 \cdot \begin{bmatrix} -2 & -1 \\ 3 & -3 \end{bmatrix}$ **\_** -2 3. \[-3

<!-- -->

- 5-44. The inverse of the determinant $\delta(A)$ of A is equal to
  - 1\. -1/10 2. 1/9

  <!-- -->

  - 

  <!-- -->

  - 3\. 9

  <!-- -->

  - 4\. 10
- 5-45. The intermediate form of the inverse matrix $(A^{-1})$ is
  - 

  <!-- -->

  - 

  <!-- -->

  - 

  <!-- -->

  - 4\. 10
- 5-46. The final form of the inverse matrix $\begin{pmatrix} A^{-1} \end{pmatrix}$
  - 

  <!-- -->

  - 

  <!-- -->

  - 

  <!-- -->

  - 
- 5-47. Solve for the inverse of the matrix
  - 

  <!-- -->

  - 

  <!-- -->

  - 

  <!-- -->

  - 

  <!-- -->

  - 

In answering items 5-48 and 5-49 refer to the determinant

$$ \begin{bmatrix} 2 & 4 & 1 \\ 3 & -1 & 2 \\ 4 & 4 & 4 \end{bmatrix} $$

- 5-48. What is the expression for the intermediate step in the expansion of the determinant by minors about row one?
  - 1\. $2 \begin{vmatrix} -1 & 2 \\ 4 & 4 \end{vmatrix}  3 \begin{vmatrix} 4 & 1 \\ 4 & 4 \end{vmatrix} + 4 \begin{vmatrix} 4 & 1 \\ -1 & 2 \end{vmatrix}$

  <!-- -->

  - 2\. $2 \begin{vmatrix} -1 & 2 \\ 4 & 4 \end{vmatrix}  4 \begin{vmatrix} 3 & 2 \\ 4 & 4 \end{vmatrix} + 1 \begin{vmatrix} 3 & -1 \\ 4 & 4 \end{vmatrix}$

  <!-- -->

  - 3\. $4 \begin{vmatrix} 2 & 4 \\ 3 & -1 \end{vmatrix}  4 \begin{vmatrix} 2 & 1 \\ 3 & 2 \end{vmatrix} + 4 \begin{vmatrix} 4 & 1 \\ -1 & 2 \end{vmatrix}$ 4. $1 \begin{vmatrix} 3 & -1 \\ 4 & 4 \end{vmatrix}  2 \begin{vmatrix} 2 & 4 \\ 4 & 4 \end{vmatrix} + 4 \begin{vmatrix} 2 & 4 \\ 3 & -1 \end{vmatrix}$

  <!-- -->

  - 
- 5-49. The result of the expansion by minors about row one of the determinant is
  - 1\. 4

  <!-- -->

  - 2\. -20

  <!-- -->

  - 3\. -24

  <!-- -->

  - 4\. -38

Learning Objective:

Identify properties used to simplify determinants, and solve systems of equations using determinants.

- Kefer to the properties described on pages 173 and 174, of your textbook in answering items 5-50 and 5-51.
- 5-50. Which property is represented by the

<!-- -->

- 1\. Property (1)
- 2\. Property (2)
- 3\. Property (3)
- 4\. Property (4)

5-51. Which property is represented by the

- 1\. Property (2)
- 2\. Property (3)
- 3\. Property (5)
- 4\. Property (6)
- In items 5-52 through 5-54 solve the systems of linear equations by the use of determinants.

5-52. $$ 3x + y = 7 $$  
$2x - 5y = -1$

1\. $$ y = 2 $$ $x = 1$

1\. $$ y = 2 $$ $x = 1$  
2. $y = 1$ $x = 2$  
3. $y = -2$ $x = 3$  
4. $y = -1$ $x = 2$

3\. $$ y = -2 x = 3 $$

4\. $$ y = -1 $$ $x = 2$

5-53. $$ 3x + 2y - z = 4 $$

5-53. $$ 3x + 2y - z = 4 $$  
$2x - y + 3z = 5$  
$x + 3y + 2z = -1$

2\. $$ x = 2 $$ , $y = -1$ , $z = 0$

3\. $$ x = 1 $$ , $y = 1$ , $z = 2$  
4. $x = -1$ . $y = 1$ . $z = 1$

5-54. $$ x + y + 4z = 1 $$  
$-2x - y + z = 2$  
$3x - 2y + 3z = 5$

1\. $$ x = 1 $$ , $y = 1$ , $z = -\frac{1}{4}$

2\. $$ x = \frac{1}{3} $$ , $y = \frac{1}{2}$ , $z = 2$

3\. $$ x = \frac{1}{9} $$ , $y = \frac{5}{2}$ , $z = \frac{7}{6}$

4\. $$ x = \frac{1}{18} $$ , $y = -\frac{3}{2}$ , $z = \frac{11}{18}$

# About this edition

NAVEDTRA 14142 — NAVEDTRA 14142 — Mathematics, Introduction to Statistics, Number Systems and Boolean Algebra

DISTRIBUTION STATEMENT A: Approved for public release; distribution is unlimited. NONRESIDENT TRAINING COURSE August 1986 Mathematics, Introduction to Statistics, Number Systems and Boolean Algebra NAVEDTRA 14142 DISTRIBUTION STATEMENT A: Approved for public release; distribution is unlimited.

Public domain (U.S. Government work). Mirrored by [T.REX ARMS](https://trex-arms.com).
