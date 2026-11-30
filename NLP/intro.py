"""
Natural Language Processing (NLP) is a branch of artificial intelligence 
and computer science that helps computers
 understand, interpret, and generate human language.


 mainly used for sentiment analysis - example..fetching reviews to 
 identify positive negative and neutral comments.

used to identify words that people use frquently and commnly


pre processing
=====================

optional 4 steps
================

1) Remove HTML tags - <head>, <title>, <body>, <h1>, <h6>...

2) Remove extra white space

3) convert accented character into ASCII

4) Expand short form

Mandatory steps
==================

1) Remove stop words - 198 words

2) convert all text to lower case

3) tokenization - splitting word by word

    N - gram, N means no.of word to be token
    2 - gram means 2 woerd together form a token

sun rises in the east 
sun rises
rises in
in the
the east

4) Lemmatization or stemming

To find root word

reaching - reach
jumping - jump

Stemming worked based on cutting tail part of words

Lemmatization worked based on algorithm

5) Remove special characters

regular expression - re

6) Vectorization

convert words into numerical data

method - TF IDF Term frequency - inverse document frequency

eg:

S1 : earth is the third planet from the sun     TD : Total document
S2 : jupiter is the largest planet              AD : Available document

words       TF(S1)      TF(S2)      IDF = log(TD/AD)        TF-IDF(S1)              TF-IDF(S2)

earth       1/8         0           log(2/1) = 0.30         1/8 * 0.30 = 0.0375     0

is          1/8         1/5         log(2/2) = 0            1/8 * 0 = 0             0

the         2/8         1/5         log(2/2) = 0            0                       0

third       1/8         0           log(2/1) = 0.30         0.0375                  0

planet      1/8         1/5         log(2/2) = 0            0                       0

from        1/8         0           log(2/1) = 0.30         0.0375                  0

sun         1/8         0           log(2/1) = 0.30         0.0375                  0

jupiter     0           1/5         log(2/1) = 0.30         0                       1/5 * 0.30 = 0.06

largest     0           1/5         log(2/1) = 0.30         0                       0.06


converting this result to daaframe

number of rows of the dataframe will be equal to number of reviews
number of columns = number of unique words

        earth       is      the     third       planet      from        sun     jupiter     largest 

S1    0.0375        0       0       0.0375      0           0.0375      0.0375      0       0

S2      0           0       0       0           0           0           0           0.06    0.06









"""