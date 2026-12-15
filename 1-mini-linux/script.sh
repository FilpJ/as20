#!/bin/bash

#ANSI-färgkoder!
RED='\033[1;31m'
GREEN='\033[1;32m'
CYAN='\033[1;36m'
PURPLE='\033[1;35m'
ORANGE='\033[1;38;5;208m'
NC='\033[0m'   # No Color – återställ

#Banner > en banner laddas in från en textfil istället för att skrivas direkt i skriptet.
clear
echo ""
echo ""
awk '{print "\033[31m" $0 "\033[0m"}' ASCII/ART.ascii
##cat ART4.ascii 
echo ""
echo -e "${PURPLE}[--------------- Detta är din dator: ---------------]${NC}"

#Output
echo -e "${ORANGE}[---${GREEN}R${ORANGE}andom.${GREEN}A${ORANGE}ccess.${GREEN}M${ORANGE}emory---]${NC}"
lshw -short -C memory | grep "/0/1/" | awk '{$1=$2=""; print "slot " NR ":" $0}'
echo ""
echo -e "${ORANGE}[---${GREEN}G${ORANGE}raphics.${GREEN}P${ORANGE}rocessing.${GREEN}U${ORANGE}nit---]${NC}"
lshw -C display | grep -E "^ *(product|version|clock):" | sed -e 's/^ *//' -e 's/product/model/' -e 's/clock/clockrate/'
echo ""
echo -e "${ORANGE}[---${GREEN}C${ORANGE}entral.${GREEN}P${ORANGE}rocessing.${GREEN}U${ORANGE}nit---]${NC}"
lshw -C cpu | grep -E "^ *(product|version|clock):" | sed -e 's/^ *//' -e 's/product/model/' -e 's/size/clockrate/'
