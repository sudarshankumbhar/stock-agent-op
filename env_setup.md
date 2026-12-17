

mv /c/Users/sudarshan/anaconda3/Library/usr/bin/cygpath.exe /c/Users/sudarshan/anaconda3/Library/usr/bin/cygpath.exe.bak

code .

eval "$(/c/Users/sudarshan/anaconda3/Scripts/conda.exe shell.bash hook)"
echo "alias code='code.cmd'" >> ~/.bashrc
source ~/.bashrc

 python -m pip install pandas numpy matplotlib yfinance jupyter ipykernel

use this command for download the data
 python src/data/download_data.py
