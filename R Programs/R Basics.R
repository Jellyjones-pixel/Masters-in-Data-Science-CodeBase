# R Basics
# Introduction

x <- seq(1, 20, 3)
library(tidyverse)
x <- seq(-5, 5, 1)
x <- seq(by=-2, 1000, 8)
length(x)
mean(x)
sd(x)
sqrt(x)
x <- x^2

#Matrix
m1 <- matrix(c(1:9), nrow=3, byrow=TRUE)
m1 <- matrix(c(1:9), nrow=3, byrow=FALSE)

#Categorical data
f <- factor(c("Male", "Female", "Male", "Female"))
nlevels(f)

#Data Frames
BMI <- data.frame(
  gender=c("M","F","F","F","F"),
  age=c(20, 27, 130, 190, 29),
  size=c(150, 190, 201, 210, 150))
#Data Structures in R
#1. Vectors
mangos <- c(1:10)

#2. List - Contains different types of list
list1 <- list(c(2,4,5),mangos)

m2 <- matrix(c(1, 2, 3, 4), nrow = 2, ncol = 2)
mat <- matrix(1:4, 2, 2)
mat <- c(1, 2, 3, 4)
