import sys
# ！！！写到目标包的上一层！！！
sys.path.append('/home/kk/GeneralCode/EmbodiedAI/python_package')
# 当然本例子在同一子目录下，可以直接导入，无需上述设置
# 还可以设置PYTHONPATH：如在终端执行
# export PYTHONPATH=/home/kk/GeneralCode/EmbodiedAI/python_package:$PYTHONPATH
#################################
from my_packages import module_a
from my_packages import module_b

module_a.hello()
module_b.hello()