Q:Why should text from an external system be converted before arithmetic? Explain ValueError and why bool("False") is not a reliable way to parse a textual Boolean.

A: 
we cannot perform arthmetic operations with text values. 
value error occurs when when we cannot covert the value. 
in Python, any non-empty string is considered `True` when converted to a Boolean.