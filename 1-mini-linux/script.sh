#!/bin/bash
#
# Samlar in grundläggande info om systemet (recon)
# Fungerar utan att installera något, även på Metasploitable 2
#
# Kan användas för följande attacker:
#  - privesc via gammal kernel eller sårbar sudo-version
#  - brute force mot konton som har shell
#  - attacker mot öppna portar/tjänster
#
# Author:       Filip J
# Last Update:  2026-12-20

#ANSI-färgkoder!
RED='\033[1;31m'
GREEN='\033[1;32m'
CYAN='\033[1;36m'
PURPLE='\033[1;35m'
ORANGE='\033[1;33m'
NC='\033[0m'   # No Color – återställ
#Riktig orange kräver 256 färger, annars blir det gult (gamla terminaler)
[ "$(tput colors 2>/dev/null)" -ge 256 ] 2>/dev/null && ORANGE='\033[1;38;5;208m'

#Kollar om lshw finns, annars används /proc och lspci längre ner
command -v lshw >/dev/null 2>&1 && HASLSHW=1 || HASLSHW=0

#Banner > skrivs direkt i skriptet med en heredoc
clear
echo -e "${RED}"
cat <<'EOF'                                                                              
      ..      .                      .                ..   
   x88f` `..x88. .>                 @88>             888B. 
 :8888   xf`*8888%   .d``           %8P             48888E 
:8888f .888  `"`     @8Ne.   .u      .          .   '8888' 
88888' X8888. >"8x   %8888:u@88N   .@88u   .udR88N   Y88F  
88888  ?88888< 888>   `888I  888. ''888E` <888'888k  '88   
88888   "88888 "8%     888I  888I   888E  9888 'Y"    8F   
88888 '  `8888>        888I  888I   888E  9888        4    
`8888> %  X88!       uW888L  888'   888E  9888        .    
 `888X  `~""`   :   '*88888Nu88P    888&  ?8888u../  u8N.  
   "88k.      .~    ~ '88888F`      R888"  "8888P'  "*88%  
     `""*==~~`         888 ^         ""      "P'      ""   
                       *8E                                 
                       '8>                                 
                        "  
EOF
echo -e "${NC}"
echo ""
echo -e "${PURPLE}[--------------- Detta är din dator: ---------------]${NC}"

#Users
echo -e "${ORANGE}[---${GREEN}U${ORANGE}sers---]${NC}"
echo "inloggad som: $(whoami)"
cat /etc/passwd 2>/dev/null | grep "sh$"
echo ""

#System
echo -e "${ORANGE}[---${GREEN}S${ORANGE}ystem---]${NC}"
uname -a
# os-release finns inte på gamla system, då används /etc/issue
cat /etc/os-release 2>/dev/null | grep "PRETTY_NAME" || cat /etc/issue
sudo -V 2>/dev/null | grep "Sudo version"
echo ""

#Output
echo -e "${ORANGE}[---${GREEN}R${ORANGE}andom.${GREEN}A${ORANGE}ccess.${GREEN}M${ORANGE}emory---]${NC}"
if [ $HASLSHW -eq 1 ]; then
    lshw -short -C memory 2>/dev/null | grep -iE "dimm|bank|system memory" | awk '{$1=$2=""; print "slot " NR ":" $0}'
else
    grep "MemTotal" /proc/meminfo
fi
echo ""
echo -e "${ORANGE}[---${GREEN}G${ORANGE}raphics.${GREEN}P${ORANGE}rocessing.${GREEN}U${ORANGE}nit---]${NC}"
if [ $HASLSHW -eq 1 ]; then
    lshw -C display 2>/dev/null | grep -E "^ *(product|version|clock):" | sed -e 's/^ *//' -e 's/product/model/' -e 's/clock/clockrate/'
else
    lspci 2>/dev/null | grep -iE "vga|3d|display"
fi
echo ""
echo -e "${ORANGE}[---${GREEN}C${ORANGE}entral.${GREEN}P${ORANGE}rocessing.${GREEN}U${ORANGE}nit---]${NC}"
if [ $HASLSHW -eq 1 ]; then
    lshw -C cpu 2>/dev/null | grep -E "^ *(product|version|size|clock):" | sed -e 's/^ *//' -e 's/product/model/' -e 's/size/clockrate/'
else
    grep "model name" /proc/cpuinfo | head -n 1
fi
echo ""

#Network
echo -e "${ORANGE}[---${GREEN}N${ORANGE}etwork---]${NC}"
# ip finns inte alltid på gamla system, då används ifconfig
if command -v ip >/dev/null 2>&1; then
    ip a | grep "inet"
else
    ifconfig 2>/dev/null | grep "inet"
fi
echo -e "${CYAN}öppna portar:${NC}"
# samma sak här: ss eller netstat
if command -v ss >/dev/null 2>&1; then
    ss -tuln | grep "LISTEN"
else
    netstat -tuln 2>/dev/null | grep "LISTEN"
fi
echo ""
