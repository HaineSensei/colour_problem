# Colour problem

I came across this problem on Instagram:

Starting with 🟦🟦🟥🟨🟥, you are allowed to switch adjacent pairs of different coloured blocks for the other colour of the three colours (🟥🟦🟨).

What is the quickest way to make all the blocks the same colour?


## Examples

✅
🟦🟦🟥🟨🟥
🟦🟦🟦🟦🟥
since the 🟥🟨 adjacent pair can be switched for 🟦🟦.

✅
🟦🟦🟥🟨🟥
🟦🟨🟨🟨🟥
since the 🟦🟥 adjacent pair can be switched for 🟨🟨.

❌
🟦🟦🟥🟨🟥
🟨🟦🟥🟨🟨
not allowed since the outer two are not considered adjacent.

❌
🟦🟦🟥🟨🟥
🟨🟨🟥🟨🟥
not allowed since we cannot change the adjacent pair 🟦🟦 as the two blocks do not have different colours.

❌
🟦🟦🟥🟨🟥
🟦🟦🟦🟨🟥
not allowed since we cannot change the adjacent pair 🟦🟥 to 🟦🟦 since 🟦 is not the other colour to 🟦🟥.