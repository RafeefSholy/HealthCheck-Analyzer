
echo "enter num value : "
read num

if [ "$number" -gt 0 ];
then
    echo "its a pos number"

elif [ "$number" -lt 0 ];
then
    echo "negative number."

else
    echo " it is  0000-zerozzzzz-0000 ."
fi

echo " try anathor num "
    exit 0
fi

# !/bin/bash

while true;
do
read - p
"Enter an 8bit binary number  "
input

if [["$input" == "q" | | "$input" == "Q"]]; then
echo
"Goodbye."
exit
0
fi

if ![["$input" =~ ^[01]+$]]; then
echo
"Error: input must contain only binary digits 0 and 1."
continue
fi

if [[ ${  # input} -ne 8 ]]; then
echo "Error: ."
continue
fi

pos = -1
for ((i=7; i >= 0; i--)); do
bit =${input: i: 1}
if [["$bit" == "1"]]; then
pos =$i
break
fi
done

result = ""
if [[ $pos -eq -1]]; then
result = "$input"
else
for ((j=0; j < 8; j++)); do
bit =${input: j: 1}
if ((j > pos)); then
result += "$bit"
elif ((j == pos));
then
result += "1"
else
if [["$bit" == "0"]]; then
result += "1"
else
result += "0"
fi
fi
done
fi

echo
"Original:      $input"
echo
"2's complement: $result"

read - p
"Convert another? (y/n): "
ans
case
"$ans" in
[Yy] *) continue;;
* ) echo
"Done.";
exit
0;;
esac
done


