#Test if the peope irrespective of their education level
#Earn some income
library(lm)
library(car)
library(tidyverse)
Ed_lev <- factor (c("P","S","S","P","S","T"))

income <- c(27000,80000,30000,100000,260000,700000)

#Combine two the two data
df <- data.frame(cbind(income, Ed_lev))

#One way Anova
one_way_anova <- aov(Ed_lev~income, data = df)
summary(one_way_anova)

#post hoc test
post_hoc<- TukeyHSD(aov(income~Ed_lev), conf.level = 0.95)

#Group Mean
group_mean <- tapply(income, Ed_lev, mean)
group_mean
