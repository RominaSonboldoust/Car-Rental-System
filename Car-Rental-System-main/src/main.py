"""
Car Rental Management System - Desktop GUI
Connects to Supabase via REST API (PostgreSQL)
"""

import tkinter as tk
from tkinter import ttk, messagebox
import requests
from datetime import datetime
import ctypes
import sys

# Fix blurry UI on Windows high-DPI / 4K screens
if sys.platform == "win32":
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(2)
    except:
        try:
            ctypes.windll.user32.SetProcessDPIAware()
        except:
            pass


#  LOGO (embedded as base64)
import base64
from io import BytesIO
try:
    from PIL import Image, ImageTk
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

LOGO_B64_SMALL  = "iVBORw0KGgoAAAANSUhEUgAAAJAAAACQCAYAAADnRuK4AAABCGlDQ1BJQ0MgUHJvZmlsZQAAeJxjYGA8wQAELAYMDLl5JUVB7k4KEZFRCuwPGBiBEAwSk4sLGHADoKpv1yBqL+viUYcLcKakFicD6Q9ArFIEtBxopAiQLZIOYWuA2EkQtg2IXV5SUAJkB4DYRSFBzkB2CpCtkY7ETkJiJxcUgdT3ANk2uTmlyQh3M/Ck5oUGA2kOIJZhKGYIYnBncAL5H6IkfxEDg8VXBgbmCQixpJkMDNtbGRgkbiHEVBYwMPC3MDBsO48QQ4RJQWJRIliIBYiZ0tIYGD4tZ2DgjWRgEL7AwMAVDQsIHG5TALvNnSEfCNMZchhSgSKeDHkMyQx6QJYRgwGDIYMZAKbWPz9HbOBQAAAh0UlEQVR4nO2deZgcV3W333NvVa+zSzOyrM2yZMmWhHdsvI5kiBecQBwzAowJOI5DCIsBhyUQMhpCFngSHCeB8JhAzOYPawLYEPCGkSYx3oJsY1uyZW3Was1omb17uqvuvd8fVdXTMg7xx/J5Rq73cT8t93T39FT9+pxzzzn3FKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkvBzIy/0BpgTOSdfqXjWwrF0AOpavdADLunCbeuNj1BU9dWD9emE9wHr6wNLT4wD3MnzqlJeVri7d2b3Ow7lf7Uskis5167yurrWaV+AX8pX2B0tnd7fu+9Rfhjhbe3Dh2WfPajztt5d7zbPO0IXGBaGT4zOtbRPOmAaVL4wrpcNqtexceQw3URmkWnquPHRg+8imx57e++NvPUligUTous3q3o1rHD099n/4DEcVrxQBSddap3pXi0keWH71R87NLjz19bS0rPIzuRVe48wmKTajlMaJqh0ZpwQRhWARceAEZ0NcUMUM7seaylPhyKGHS08/ePemWz53FzAK0LXW/QIhdSs4OgR21Auoa+1a3bt6tQGYO7epbdZb/uZtmY6Fvy9NM89UzTMxoiAIcDawDuKT6gQRh3PiRECJUwKCwyEgGhFEeVprPwvaw4wPEu7ftSfcv/u2kf/+4Re23Ped7dHvd7p3tVgiK/VzQp7uHMUCctLtkB4Rezw0t37w8zfI7MV/6M9aMFvEw1QnnMManBUnohARUQIS3wCpv4/+wyHxQXM4wSHOKZQVJUpns8pTHtWBvaMjB/feOn7/v39p2w9u3YAIZ1z3RX/Dze8KAGbPnj1/yZIl+/r6+sKX59j8+jg6BdS1VtMbWZ1X/eGn3tlwwtmf0B1zF1eNYIOyAUSJUpF7EpwQCye6T4RTE1LybxEkMiQ4HKjoaTp+nnPWiSijvKwnuSy2f6fR+57+Qn/3tZ/YDKPHzyp2FN786Q83z1vxnvDgvosf/sw77u/qWqt74886HfFe7g/w6yZ2GWbO4rPmzrzyvTflFiz7PefnmBgvh8pZLUprK2BxYGMxiEMkindqFkgUOEciIadAnIui5URfSRQjSQytRByerU44F1SN19yhi8ce/74Zf/+9VZf2b7p9bMZJ16r5K2Zni00MDu2/ELg/SR1MV44mAUln9zrdu1rCuZf/8SUdr77kFn/OSccE5WFDMCJKeZ5FIbEohJp+gFgYllgMEgXPMCkY63Ayea6jl0X/b8UiIvWWSkScZ4Iqo0OHjb9wxYrhOctXLG7y+dAZzZWvPVPK/IfzTgNgJdDzmz84vymOGgHFwWm45M0f/oum017Xo5s6CMYOhYjyEIWzDrAgHOGyXE0mElmcJN4xpubCnEAcTCd6i15R5+Jc/FpJLJgTlAiBc/rAoRH728c12I+dM1PPLOa9+/YaEaWPgy69fuVKM51N0NEgoJrlWXzN33629VUXfthoz4alUVCe53CIi2MWF8UtTlxNQCKClXjRJXKEEKReKAowcoRwXPx6VxdKRq9XeFoYDy2+M3z01bPU769oVcZqwMjsoqBzxY5uepMsZs3YTTfUy/0BflU6u9fpvp5V4dLrblwz45RVHw6tDcPKhDhRClzkkZwFZ3FYrIuF5BzORjesxVmLWBu5uOQx52o3LGAtYl3dDTAOW3teFBQpsQyWyixpFP71soVcc0oHxnqYKEsgx+adzbe0dtx92VXLEXF0dU3b8zBtPzhAZ3e319ezKlzylk98pGnJGd1hNQwIQi0gNhYF1hCt1iMRiTPRybb14qi7GTf5c2sjoTkbiyz6mbUW56L3T+6tjcRaNYbDYwFXLm7mXy9fxKs6GqgGFqVBKwWIzC4q1zZzZs67oOsrQKZ77dpaNDbdmLYC6upaq/t6esLj3nj9Jc3Lzv+Ms9oQVDwnIi4WAsbWrMykZZm0MDVLEz/uTCwaEwkGEz/fTL4H1kbPtZOWTIwjg2NsIkSFhk+dfww9K4+j4CmCMESrOhdnYFYhpwt2wujjTz/zrE989es9Iraze51+GQ/nL830FFB3t1q7tssee+bF85qXnvNNybdaG06IU0qcs0eIJTnZztrY1VCzPNbF4nGRl7M2fqzOdcXeL7ZOxK4MxAo2/l0+jqFSlRVtPt9442K6VhxDEFpMHEhDtLjTgHGO5qzPzEJGjw0NhYWTzl297H3/9Gd9PavCzu7uaReTTksBdS1fLiKiWk7/nW9m2hfMqJZGnXOibGI1TOxanKvFNsTWBmNxxtbcVc3a1FkpV7NKsTUyiXWK7qlzb5XAcHi8wtuWtfCVN57IiR1FKkGIEnmRgxsXQ0RxTEFTrVZ0GAameemZf3XSlTec3dfzqTCu6k8bpp2Aurqi2taiq/7iD/LzX3VBMD4SAjpxPc4msYmrxSi2LtapuSiTxDeTz4sCa4msjEli7yjmwVmcNThnsM6ADQkDS0ELf3fJcXzioiUUsj6g8PX/rAEXr7VmFTMEToTKhGRbO2TGmRf+Kzh/2bKuaRUPTS8BdXer3mUbXdtruuYUOk74rDXGOhPG4ql3V5FlmXRjRwoL9wIhWYsklilOF5GsspJVm7W1m1iLMRbfGK45fRaLZhR4fO8gzw6M8HT/KBNhGKWCErUQva1ztdQS8xozaGvRSiszPhxm5q9Y8ar3/sOHe3rEdq110+a8TBulw2Rl/cR3fObrxUVnXx2UR41opZ0oRPRkiYE4qVz76ybrXLV7JvM5UY1LsC/4WS0pGGcPo5xPnPtxUQ3MWcNEYMj5iqpRnDGvyOevXEHWU5PmBlBxEnIiNOR8j0f3jPAntz9LxvcwDifZrCsd2Dvc/++fOWHfIz86HKe1p3xuaNoone5u1bt6tZmz6upTMjMXvtVWShZETy7D61zYC/I8ifVJVlYujnlsXa7HOnuElXHOYq3BmRCMiaxb8r5xZG2NwTrI+x7WKQqe45O/tYhCRseZ7wgROFyqcrBUIecrjHXMac3SnIWKsRjrpFqesIVZC1rbz7ni/Yi4zu710yIWmjYC6lq+XADys0/6kF9s1TaoWuUcykVFTkwStBwZ09TfkqV3lAS0R4ir9vw4OJ4MsCddY/RYtGyXWCACiBJGyxNcf+Ecjp/ZSCV2YRC9RCnNXU/386YvPcqT+0bRStGS0TRlNZXARJls67QNQ5ftWPDu5gWntPR96qKQaeAhpomAnPSuXm2KJ1/RkW059gpXnXAg0TfUOLBRYOvipCFxsOuSpKGbtB44WwuEk4wySYBdv3xPBMWk8BLLQxwrOSdopRkuGS5dOoM3n7mAqjFomTysEgdVP9kxwo4Rwx/1buL2p54n6/t0FDyCSoBYg8OJLZWs3z6v/dhLr74S55gOuaFpIaDEnM8+6ZS35ttmN4ZhaJxzYp3FYutDjZoAVGwlJLZS2k2GPwqHEtBxiUs78BA8QOPwnCPKGUexjmNyqe9sVLqwLnrvcmCZ06j4xKVL4kbGydjLOfC1Yu9wicf2jtLelCUUjz+7cxs3/ddWOpp8jIsiHTEOYw1OZV2u47irAFm5ZuWUb3udFomr9WtWGulBFZtmvl2JjvstJvt5EEedQ0GppMELrLUYGyX1jLOEzuGc4OLKlBD3/ogAKvIZKnoPTwmer8h4kaVRTK6msBYnDlO1fPKKkzimqUAQGiaNj2CxIJoHtw8xWDK0FDTWOhoyGb70YD+tBY/GrIeJYzEBFU6U8IotFy6+9I+O7xHZRne3msoN+lNfQN3dSkTs3NMuXiSZ4qlBtSKCUzbejaXiRZKOrcVEaKgEhqq1+DgKOZ+ZTVnaG3O0FnM0FTyKOU0ho2kuZGjIZoDIEwbWMl61DJerDJYChktVDoxVGRitMjRepWodWU9RyHhkM5qBkXH++PzjWLVkFhVzZMkCHIpIqHc/ewiIxUyk1YLvMV4RtNi4G0lwCnEmDP3mY7yGpWeex103b+tkpeqbwg34U15AnetRfWBz81ZcSLZZu2pgRCmtBUQcobFUgpCJ0JH1Pea25lgxbyanL+rglHktzG1voL0px4t56/FKhe0DY/HPLOOVgGpoQQRPC1prVCzM4XKVp/YO8cDWw2zuL7Gzf5zzlszg+tcuJjQuOpB1rtQ6h+8pdhwc5/Gdw+R9IbQhoKK2EUwkMBfFUyISlUxEQGkkl78E+FqyyXGqMuUFxMqV0NdDNj/jvIzyCYKyM9ZjIrSEztLoO1bMaeTCZbN43SkLWD6/DRBGJyps3z/Kf258nj2HRhkuVfG0MKMpz5Jjmzl5fhviLPc/vZ9b/msb2wZGach4aN/DKQ+tFVocxaxPe0OWeTPynDKvhesvWoTv+/xkywHedOYcsr5PNQjx9JECjeIyxd2bBjg8PkFbQ47QRKJPEKKeIisWcYJyAoK4oIrf0HwKoHq7mLLWB6aBgFay0vaBHg79JRNjFaiOSXNjkXMXz+D8Fcdw/tJjWDS7idA6Nu4a5MbvPspDWw6yrX+coXIVEwe9SS4RFLmsx5y2AheuOJZ3di7kmlUn8KX7NvP1+3dwuCK05D3EOUInWAN7Dpd5tn+Ue57spyGnWTankTecPi9uwIdsxicIQ0iSiwKeBmMt9z7dT0ZrbJLlrvNyjqSpLW5JE8BaZYMqFv+EjjMvP25AZPtUjoOmep4h6dTL9nzlB1uPX3jC3FkN4k6Y2yrzOxpRKopfdg4M0vPNh7j3p7sohYpCIU9jMUcuo1GxYUjaWEUJ4jSBtZQCS8GDN54xm493ncn4RJXPfu9xvv3TvSjxaSpmojjdWUQJSilC6ygHIVXjaMn7XLC4hTefczznLG4HFNZYqsaS8TV9m/v5g69uoCnng+fja6kdcIdg6zYJTWbFQbRvdVhVBx+446Jt37txHV1dmt7eKblzY0pboO7ubunp6XFXXHFF819cdV4T2eYXfd6CjlY+/57X8diWfh7cvJ8ndg6yY2CUg8NlSkGULUYplNaIKJQotAKtFaWq5Yv3beHeJ/v59FtP42+vOofLT9/LTXdv5aGtA2gRRCmIto6hFWR8RUPWIzCWO3/Wz71P9nPB0nbefsFizlvSQU5Hh/W5QyOc2J6nFDqGygHDZYexDk8rfF+T8wSldJyKiFaCyoEYa/HyKjuz/ViAzmXLpO//21H/f2NKC2jTpk3Rqrp18fyP3vJwk5W8syaUTMajpTFDR2uRBTOLHDermbntDZy7fC7nLp8LQGgCnhsYZffBUfYPljk8WmW4HDJSDihVq5QDSxAYnINcLksQOm79z2eZ05bjghPncP7SDr714A427RvH10LVWErVkHLVcLgUsO9wiUMjJQIjGKu466mD3L91iDMWtnLWggaOm9XM6fPauGzFXDKeohwY9g1XeGbvIA/vGORnu4fYNxaglVDMZfC0w9rE5IagNPm2uXEicSVTdevGlBbQwMAyAXj8+eqih/r2oMXafFbr8YrBGk0xH23TaSzm6GgrcGx7A8e1F1jQ3sCxMxuZ01bg1ONm0rIij8hLy5lWAsPh0RKhMbz+1HlccnKUGggt+ErI+BpRGu0Mo+WATc+P8NCzAzyy7RDbDozzoyf20veUJZdR+H6WGY155s0osKijgdPmt3De4plcfc4CQuvYsHOI2x9/nnWbBzhUElqzKmpsw6C1T+nwofm/0QP8a2BKCyjBBWHhnRcv5YoLFru2osfeQ2VuW/cs923YQ7GYI7Swa6DE1v3j/NgYrDWICL4vNGSzNOZ9CjmPYs4j52s8T6F0NDTBOUdoDIGBIDBMhIbxqqFcNQShAQXDpSqVqiHrKxRCW9Fj0Zw2XrVgBuec0M4HLjuJpnyG/942wLce2MFPNg9wsGzxlM9w2bJ/xxAPbDnE1+7fQUbD8e0FLloxm989fR5/+3snc2C0zGfu3Mztjz9PY9ZHK4t1oPzclD8/UzqIds5pETG3f//ON7zxty+9g6ipNDbrjr/5xoPccs+zNDYWopUW0ZYdiQPUKOMshI5aO6tNWloxJJlnERXt+VLRm2sdCQxRjJbLnLt0BpecNp/mQpbnBka47/HdbHhujGzWAxwdTRk6T2znPZcvZ/7MFrYPDPLDx/fx7f/ew+5D4+QyGQpZBQ6MdZStomochYzitPnN/OGFx3HB0tl8b8Nz/PntG7FWwsaWNq/0/DPdT9x4zac6u9d5fT2rpuQ++imt8N7eXgAytjpQrQYorcXZqAShFXz0ba/hqZ2DbNg2RCGjMcZGZY14a7JIVPPKRIWtI5bykVRq8zaAaEnu4r4gpRXjFcufXLKUG373NFSdC3zv60/mX+56ii/cvYV8LkOpErD2wZ3c9fge/um613DhsgW89+JWul6zkO888hy9D+9i2/4RlKcpFPLkMpqCKJyxPLz1EPc/M8DFy9v4yze/mm9e18A7b36YcmAw5fG0mPqrsHHjRgcQiuyrVisVTysliPOUwhhQorju9SdFPTvWIM5EnWSOI/ZtOQPWWGxgMaHDmqij0BqDi/pxonqZidpflThGxyqsPLGFD19xOtY5qkFANQipBCGGSETXvnYxQ6MlPBFmNBawzuf6f3uMtT/ZSiUImdVU4N2vW8Y9H38t/3LNq7n0lNm05TNUA0tYrWBMlYKvaCn6/PjpQd742R8zPhHwzfecS5O2VEaGSi/rCXgJTGkBrVmzxgHs2rXrsIgMQW0XO1oprLWctWwOc9uyjJeqcTVc4YlCK4UWwRPQYmvWSMf9QCrejVGrjh7RHy0oZ7m6c0lkkYyL3k8JnlIoawhDw/svX8GJxzQyXokSlhlP45zw57f9jLfe+GM+d8ejfPuhZ3nk2QMsndPGBy9dzkdefwKdi5vBhPF+MoMNHU15n7Gq4x1ffIDmnMe1585h+76xPQCsX/9yHP6XxJR2YRLn/Z944okKMGysm2Wtc8mYgyC05DI+Z5wwk+f7d+Arn4oxVCuW0EZbaJyNdqSKVigVCSvKAwmiJc7zxBV8iSr7xliOndHEsgUzwbladT/6TCCiCYwh6/n83jnz+cveJ2nMa0Ib1dGKWY+n9ozw6I7DiBI838PzNFppsr7CIxIpcYYcFVlG3/dRKsuEQXwx2AP7R6Z0kMoUFxCAc06JSPCPN93Ur5Us0dnMzxUX/+q6C/jTt76GctUwOh4wPFbi8HiZwZEqh4dLDJWqDI8HjIxXGS0FjJQCxsshpWoYVe6NJTQWJwpRQjU0NOY0+YyebIl+ASruj75w+bG03bUF52z8WNTh2JDVqJxfaxew6KjRMQzjLsUoQSlxrl1wTAQhTRnN3LaCOjA4Cvt3PA/Q17FpyhZUp7yA1qxZrwC75u9ufbR51okXtDT4rqkpQyHv09jg09KQZUZLA62NeVobc/izXsqf5BifCBgtTTA4VmVwLGBwtMzgaJlDwxP0H57AuoAgDAhDjXWu1qqR7LSQ+MzPntFAzoNdByfIRKMcULFFk2Q1hwaSrsiofcOJkGz6wBqUsmQ9n5Pmt1tfaSW2spNDfU8rpTC9vVOyDgbTQEDrY///b73rHmpdWLk+DJwIBghRSuFnsuQLOXIZj2xWk8sKhZymoZClpTFHa1Oe5oZsJLCmLM3FLE0NWRqLPo35HAtnN3GS7/FSwkFrjzyPzjgKvuZdl5zAln3jjJYrjJUDyoEhMI7ASVTMtUQttIDyFHlf01jI0N6c45iWAnPbGlnYnmNBewPtTQ12uByqA/t2PQCM/+i++7xVq6bmEh6mgYD6+qJ2hkUNI/8Z6GrZFZrzYiaclZxEW3kUJnSMhgFDoxWMMxhrCR3RJsE6/6NEUAo8DzKeIuNrcjmPfC5LY8GjqZilqZijpZijsaBobsySzXgUcz6rzphPUzFfC1sEh9KCtY53XLTil/77qmGVobEquw+Nc+dje3h02wHZtKfE5ocf+yHAmjXrf6Xj95tmygsoGofbrR54oGffaZef8TPtN50dhNaK9nS0bcrU5vx4GjwV5XicqLhdNXqXqF0icjsuDmIrgaVcCTk4XMEQNck7l0wmcwyPjtPemuejb3s1Od+v9YsZa/E9jx88spV/+s7PmNlSJOdrCnmNn/HI+pqMjoq3xE1jgXFUQ0M5CClVDGPlKkOlKqMThvFq1FsdhDjfF+1VDlYzB59dD5NfoKnKNBAQdHai+vqwlZF9t+Tys18DnpOofS/OOMfDnpDJ3aBia60Sk3dSSzRGA8c0Sgu+JBlpwfM15dBSCQPecdlyPnTV2RzT1oCxttZxqBRUQ8MX73iCZ3YPkxsoR65K4rYRR/KBamPxooJ+5Ca1RCtA0UlqQGjKepD3rJcv6NGdW3+y9ZHv7u3udqqnR1IB/ar09fUYgMNb7vvOrKa5f+M3zGmxYcU5J+IkziU7QKJpZJNz6OK9xHWj6xImtx1HAlQSZaAHD48yd3YDH7rqfN5w3hIAKmGAF2eijbVkfJ/vP/gsz+waZWZLAWOi/meriEoiiYaT1ADEMxel1uHkajnw6PcbE439UGEFSmP/ALj169doSC3QrwPX2dnt9fX1HGgfO/yPunFBt7GV0Ir1kjMSaSayMLho8ipMaiaulBGfxsmRdwLaU0xUQqqVKm9YdTwfu/pcOtoaCUy0t8+Lhp3hiBKY5WrAv/1gI15GYeKpHSFucj91omcrtTF4WKm52oTIo8YTYq2zftZTwcBzu/K9n74T56RPZMoGzwlTOhNdTxQLOBna/uTN5eE9ZYWnMMYp61DJ0IN4mRz1REyOaqllm+tGuohxcUVMGByZ4Ji2LP/4kYv43PsvoaOtSBBWa/vGEtdljUVrzXf7nuHJ7YMUPI0LTd2WZ1fbP5bc6gc8JAMgXuwmzjkJq1Lat+UzGyDoWt07Lc7NdLFAQI/t6lque3t/tC83e9FNmdkzPqZCDNpF7exJgKySAQiR+0rmaU5uPrTgBM/TlKsh1oS8/eKlvP9tZ9PWVCQMoylSOo5Xktc6F3USDo2X+cr3NpL3BBvY2IJM7k87Yjg5xDsuaiHR5AeJs94giLXWyxdVef+Wrc/+8MYvO+dEZGrHPgnTQuUJvb2rLd3dassjt396YmT3Lu0XFQbrbLwlxgoSgthopyc2GbLpajctCi2Kw8PjzGvP8YU/+y3WvPsi2poKBGEYJQBF1VZk0fmOkn5Ka779o01s3X2InC9xo/zkoE6xHDkSpv5WP1avZhGJrKVSzgUlGT+w7YNAZXVkfaZs9rmeaSUgwHVt2iTQP14e3P5+wnFRoq1yLxCKjYeJH+kiyCjFxETIeLnEO39nObd99k2sPGsx1SDAmHqrc2TxwjmLpzSDYyW+cefTNORyWENt8pm8YIZQNHxhUsRHTA1JJqElN2NDz8/p8d2bv7/jns//x3S79MF0ExC9vb2ms7Pb2/b4rXeMH9x6s6d9zzkX1p8UnVTZAXHRpj/thMGhEscfW+TmNb/DJ//4tTQ15AjCEE/rydnPSSxTh40Lqv/nzqfYtW+EvOdhw7hQWzfBA6LBDbVxMu7IwZ7JIIfk3y401vNzunpo58H+p+77k+5up3p7N04Ly5Mw7QQE0bK+q2utfvqhmz5YOrz9aa2zng2NSZbPLjlJzuEpRWm8ykS5zB9ceQq3/n0XF5y+kGoYYOyk1Un4OesD+Npj38ERvvH9jTTmshgTIm5yZrSrt3R1FikR0aRoqA1okNA68bS1lWEZ2/Xk2w9v7duzadNqmW7XEZtGQfQRuKhbUUpD+37a1ebnH/KzM4rWVa1IFFNrEUJrOTg0yqkndvDRd6/krFMX4JwjCAI8nVyh8hd/4a2zeFrz1dsfo39ghNbWImHiYJI0j0m6IJPuRjeZC4r16FS8jRlBnMNqL/RF+0PbHv3ktr6b7+rs7PZ6e3um/LL9hUxLCxTRazo7L/R2b7t74+jzj602ZgRUxjpjrKdgrFzFGcv7fv8svnnTWzjr1AUEgcFah64NwfzfxOPwtGbHvkN8+55naCzmMYGrSxkw6apqsZc7Yo50MvFVbDwMy4YAQUZ7/sjux2/csu6fPx3nuKadeGBaCwj6+vrCzs5ub/vT376z1P/4tTYY88IQ1T8wZM5cMZuvfe5KPnBtJ5mMTxCEaC3Ue6gXysdRF/9IVBtToril91GGh8pkELAW5YgHkNuaW0oGkhMSTTF7gVuLRgQbBxL62vPH9j150+Yf/PWHurrW6iTTPh2Z6g1vL4nkG3zCmW/+o2Pmnn3je679rULXZctCpZVXrQYopY7oKkyoXekkiZ2SdDNRN6PveTyzbT9vuf7f8ZSPk8gFocDWX6knrq1Fda/JfJAgtXKGdYFVXg5RqMHnn7hpx71//4F4xRV3cU9PprUFSujr6wnXrl2rt/z0tptveOfcV192YcePlVZeaIyNLsbzC74ndYF3/WlMWjb+5RsPUx6roCTOJLu6YDl+rkqCZGNRdRdkiVZ0Bmdt6PsNylVH3NCuDR84WsQDR4kFSqjPoezYsePjs2fP/nQ2mxVjTAhoqVNSclmnFy7ZYbJguuGpXVxz/XfJZL1aF6Gru0zU5NE70jUiEmfEnUV7ZPI5VR3r3za4c8N1Ozfcum665Xp+EUeFBUro7V1turu7lXNOFi5c+NePPvroqqGhoae01p7WWqy15ojh30mV/gUkwvrSNzYQhg7toupoLdeUxDdmchi5Ta7y4wDjrLPWKC+rxFZVuX/zl3et/6vTd264dV202jo6xANHmQWqxznniUh4ww03FN/1rnd9bO7cudfn8/lGwIVhaAElL6Ieayx+xmf9g5t590e/T2MxF03+lbp6fm0AeSRAG3khJxaLVqIyOaVwVMb3PzZ28JmebRu+fgfAVB7T8sty1AoIYO3atXp1fM34e++9d8mKFSs+3tTU9I5CoQCAMSa01iqJSV7nEK5+z9f52ZMDNDTkoyQzbnIfa9Te6Jw4h0QXTFVKa6V8QlvCVMY2mbF9n9v40D9/FQiPlnjnxTiqBQTgnBMia2MA1q1bd+aiRYs+MmPGjDcUCoVs8jxrrQ2NtRnf466+TbzvT++guaUQjeFNLnsQF91BlChRKI1SUc9XtTI0aiojfRNj/TdvfezLdwEBIvCmNx11Vqeeo15ACd3d3WrNmjWSCOmee+454eSTT35LLpd7ved5S4vFYmvy3Le86zae2XyAbM6Le8SiJblTAlhcOEEYlKqhrW4xlbEnw2rp7lL/xh/t3dsX7SRF6Oq67ai1OvW8YgSU4JyL24cm+22+/OUvty9atGhFc1vznG3bD8244c+/dVpTQ1EbA1Z7YBUidtzZ8SIm2CJOrx87uGXv7t3rttW/d3e3Uz2bVgvRPq6jWjiveOLVmhe7uF8Soatrre7s7Pag+6ha0b5UXnEW6MVwzklvb69qb28X+N/3YvV1bHL0LnPQU9c4kpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkpKSkvLK4/8Cjp+nclmSr1AAAAAASUVORK5CYII="
LOGO_B64_MEDIUM = "iVBORw0KGgoAAAANSUhEUgAAAMgAAADICAYAAACtWK6eAAABCGlDQ1BJQ0MgUHJvZmlsZQAAeJxjYGA8wQAELAYMDLl5JUVB7k4KEZFRCuwPGBiBEAwSk4sLGHADoKpv1yBqL+viUYcLcKakFicD6Q9ArFIEtBxopAiQLZIOYWuA2EkQtg2IXV5SUAJkB4DYRSFBzkB2CpCtkY7ETkJiJxcUgdT3ANk2uTmlyQh3M/Ck5oUGA2kOIJZhKGYIYnBncAL5H6IkfxEDg8VXBgbmCQixpJkMDNtbGRgkbiHEVBYwMPC3MDBsO48QQ4RJQWJRIliIBYiZ0tIYGD4tZ2DgjWRgEL7AwMAVDQsIHG5TALvNnSEfCNMZchhSgSKeDHkMyQx6QJYRgwGDIYMZAKbWPz9HbOBQAAA3X0lEQVR4nO29eZgcV3mo/37nVG/Ts0sardZmSbYl7wbvWLYBE7MHMnJYDSEhQJJLgAA3N79kJHjIBZJLciEJhIsJJCEEDQQCmIAB2wrY2DjgDcm7ZcmLrF2z9lJ1zvf7o6q6e8YLgUASZs77PD093V1dVd19vjrffiAQCAQCgUAgEAgEAoFAIBAIBAKBQCAQCAQCgUAgEAgEAoFAIBAIBAKBQCAQCAQCgUAgEAgEAoFAIBAIBAKBQCAQCAQCgUAgEAgEAoFAIBAIBAKBQCAQCAQCgUAgEAgEAoFAIBAIBAKBQCAQCAQCgUAgEAgEAoFAIBAIBAKBQCAQCAQCgUAgEAgEAoFAIBAIBAKBQCAQCAQCcxn5rz6BeUr6vY+MCLt2CQwzDBw4sFOGhjZpvtFox19GNypsU0Bn7yzw8yMIyH8OwvCw2bxxowxt2qqjV1iH+p9iL4J6L1tGMQd2bpUd4NkWhObnSRCQnxsjZvMIZmjTVh3dIm7Wi9INC4bOvXyp6154XDTQ7xcfv2nswO771wysXv1IoViOa7UatSMHqB3ZT3zkKLVHdz1y9IGdY8D4zD0Jw5/zltFRRke3eIKw/EwJAvKzRYaHtxuGh+kUij4YWPTLV57QvXTt2dK37FzbPXC6LZaXSbHSJ119mGKEsREYi+a/iIJ3TUhiNGniavUa9YkJ16w9nEyM3T+978E7yo89/JU7v/UPDwJT2eEZ3u7t6M6tyrZtP8UUFZhNEJCfDbJ5ZMTueM97k1x1Wrr2rJXdF734xX2rN2z2XdXNxZ6BRYW+xVAq4xRwDrwDxXm8CICKeoMIIEYweEAQEVFrRYzFGoOYCBqTxEf30Zie2Kv79t5U27Xj67u+/NkvAscARlTNti1bhNHR2bNX4CcgCMh/kOHh7Xb081c4VAHMqa9+xwtKSze8Lhpa/ZzCouW9rlwl8SBxQ1HvUEXwxouIGJHWT5DdeZFUQhAs7UlAUVUExKgI3hiDGBvZQhlnBT9xiMYjD+2ffuiur0/f9r2/3nPjl74HoKqyZcuoGR3d8tSCMjJiAMKs80SCgPy0DA9btm/3iCjQe8qr3/6a4vpn/Fpl8bozTc9CmkmMOpfgYlFJDFIQEYOKBxFETHtfIjP/FxAk23WKYhDAAGo0NTRUVURVvFFMRFS21pgi8WMPUn/8wasnH/y3P7n77z6yA0CMQf/wD80sIZDh7dvN6JanEZ55ThCQnxwZ3q4mtzFOe+Xbf6u47px3RitOWJWUu6E+7fFeBTVijWiqIqFoy74QEVTSe2hb1emEIq1tnvTgCGp0xsRjsn/UexXEm0LBFMtVqR86wNhjO2/UH1z31zu/+Im/Bdg8MhLt2LbNDQ9vN/nM17f0+DOXbDjd3LPjC/9GembB0M8IAvKTMDxs+fznHaqc8IItz+s540UjXStOPC8ulWk0fGJ904gRo1ggtSOUTCAANZJ+4fksMUsI8u3yTfKfZ/Z2KpmAZEPZzJqBjCrO4ySyxnaVRI4eQ3fffP2Rb3zuXTu/9+1bEENmK/VsePlv/+6CMy59j/ho941/9OINqLoZU9c8JwjIv5Ph7dttpor0bnrj+97Xve6Zv20XriSpTTslFoNNjYNZA1szdQmhYwbJhaXjCWYKggAqHQLViTBzBsmPKelslG8tCqriTclod1fV+r331Pff9I0/OvzpD1y19oo3/lKy4bw/bh5/7qpCqYvo2OP1ye3bTrz1uq/tQVWCkKRE/9Un8AuAjKjKNhG34rznXrTwwlf9v9K6MzckcVPjiaPeGmOR1JwWBQwomg5w1fbgFgXRjgEvrdfF2Mym6LxiCWS2hpCpYbmwecWIyTbOzPdso87ZRFOb3mjsmD465eyS48t9l73ig4PrT3r3wuVrFjxWOZ5NpXHXkKY+VO8p15ed8iz42p7NW7faHZD83L/ZXwDMj99kPjNiMEa3ifjjXvybb1182Zt3lNeds6FZqzlcQ0TEelVUPaqKouAV0fQGtJ5XTQPerbC311QgFNQr4gHNt6PjPZmgqWbvSZ/z6vHe4326XeetE9XUM+aNs83Jo5qYsktOunTB3sJSf9niuv/w89fZF6ztwluhvHBoXfqui3/u3+wvCmEGeSqGh618/j1OvQ6s/9V3fnrw7Be9SEvdGk8dUmMi6zGkLltJR2F+mZdZMwe5WNAa3K33tSYXTTUaJXXsSq4uteYO2nNLpxIFIsosmeg4fradOpwHsVWZbNRsz/SEvu2c48wVmxYCwrLuIjYq4TDrfjZf3twhCMiTMTJieM97nKoObvyND36x/7RnXxS7JNHaRIQppJq+5pNvPgizGcS0xCEby5INc0F9arhDOgO0bBBcaz+Z1oQA3khuYLTFI9snZDZOS+b0STxfBkFBIrAJR2qTnNhd4n8+a7mcs7SH6VioRLC4u2CKBprlvnWgcv1WnGz7mXyTv/AEAZnN8LCV97zHlQcGVqzesvVrvZsuPKVen06ASCQi1flpzwbZBKJkAzQzRtKLePqiSofn1PvMnshegyfaK52vO215t1oCoLktQ2u2yclVrPQphzFCUx3NWpNfWbuA3z13EQtKhlodrPWIFwYrET2RY6p/USVT+oLzJiPYIDMYMfL5LzhVrax55f/e3rfpglPi2rFY1UepTLRtgNzOEFU0i3i3LAxt32bYD17BecQrktkT+X3n9vkts+tnvKf9XmC2/eF9Zg+lDgArjql6kx5t8p5nreC9lyxjoGhpJBGFCMR4Yg8DZSt9JTzlnuM3bdp0khijDA/b/6pf4b8TQUDayPD2raLqq5t+4/1f7dpw5nnNqalENCqIB/GeXBTUK+lU4VF12f8ONB+gHcY1bUM9/Z90cHcY3ZrNJJ0C2Nq4pUOB9761rVfFZ8fzLcEweDyiDlCOTDY5dbDAXz//eF68YSHNRPFqiCIFIwgWJ45yFMniUqLlBUurAy/6Hx9H1Qxv3w4hDBAEJGfzyHV2dIu4DVf8/qf7Nj7nUqYmY1GNfDaYfX6Fdj5Vk7ymN+24smvHfap3od63hcHl/6fvJ9sHnbfWjJMJg7bvgdZMIdkM03qPTwXIemXCwdhkwus2LuCjL1zPuoEu4iTBZnlebSVMERUgYk1f2dZrNVc949kXnvE7H/qzURG3eeS6eT+LBAEhT7+4JFnzsre9Y/CM57681qzHOC1IyzXbqSb5GQO6pe7MGKz5wE8HcnumoD1jZAIwc7++LUit51J1TmcJUS54oiBeMF4pSMJYTejXJn/67MW861krKYqh4d3MaDvp+WpLQJTV/RXUJ7bRdPHgWZf9jxNf8Xtv37HtkmTzyMi8tlPn/RTK8LBldNQtP//Flyy65PXXFnsXJy6etmqjpwwlSyti3n7ccr6amYZ27nRKHbsme6xtF++svCzBtAz0mRH29Ajp9h3vRyiI4o3laD3hvKVF/vCS41k7WCWOE4yAGtOKy8xEcQrFKOKHjx/jLV/ZQ0FQKZVdcmhftOfazz7nsa9+/NsMb7c8XTbwHGZ+zyAjI2Zk+3atDq1ZPHDm5X9f6FukcWPKKEZSNcjPuLJ3GsMzZ5AOW6JD9dKO984wxj2pypQb8R2zg/rUc5VOWp37JJs52ufhVYnUMwXEjWl+8/QBPv6SjawdKNOIGxiTJj8+uXCkSJafsqhaojtSEkWS2pRh8XG69JnP+9vq0MmLdfuwb6XEzzPm5YfOGd60SbaJ+KWbX/3JrhWnLYtrU14wRnN1iFaGSKYq+ZZtMMNm6PQudQqO1yxSntkemqlcmkXOOwSnU/BkltC0jtvxnPcei+dowzOoMR943vG87cLjESskzmHN02tGrflKQNUxUI7ojZQ4cRhjjE5OuJ71Zy47Ycuv/bmI6OZ5Olbm5YeGrNBpyxa36vLfuLz7hLOf36xPOdRbry67YntweTpH5imClrdJ8Sg+Nd470zw6Zw3NPVNt41p96mFKXbGSypjP4idq0pkhOx7qQB2qLvOfeTwO8QleLYfGm5y0oMDHX3YCz163mEYS4z0IP9627pxTnEI1sgxUSzS8ol4wELlGPVlwxiW/evKWt750x7ZtyfDw9nlntM9XAZGNG4eVgbV9XStP/ZgpdanGTcnjB09wwT6VKvQk28y8zTToW6pYbmDTOTtlMZUZrl2dccsF0KlgGjV+7azFfObVp7NuUR8ApahA0RpsZFsR+xku5KfAK4gYlnUX8InHGhBrkXjcxF39vrrxgr/o66N/48bhlqk1X5iXHorh4e1m2zZxa375Xdu6l5y0slFrJEaI8D6LemdGseYp6VkUIzPbpe0rJa9Y0swM74x2t1J0mZn6rpCmpHSkrCOpcEpusHcIipAa5q0MdOextsCeIzXe8bnbiUWoFjxdhRKRtSTe8VvnH8fyge5UZcr230nnSE/jOrC6t4h4EHXYBDAlk0yMJaU1py9f+JI/eve2bfL7w9vVPkmXljnL/BOQkREz+p4r3KqzNp/YveKk346996KJVWzHVbbDAMm8SUJ6pYU8LSTfJBOkTKhUtJUW0pkble5bWtF2zd4HtAQnz83STuHL7tPn8vdbfBLz3fsb6fHFAEoU1ZmsN/iV0xYz1FfFOX2Cezc/C4shUZe+N9MjVi3spss+jnqL4okxiGsaXNF3n3D2byxZd/qHRoc5xDyqOpx3Ktbwpk2CKqV1F40UF662EtdUxaZTwuygnfMttUZnqTszVa2OGMaMWEge5GurOTPVtex9mTqW2j8OdW5GnGTGvVfEJ6hCd9FSLVmqRUNv2SJ4zlxWZevla4l48hZZBsWpUHeeQmRRn7S2Om6gRDVSEtU0ppkkeG+Nr9d977I1CwYvuuKtiOjmkevnjS0yzwRkxIxu2eIH159zUjS46grXrHtVb8R7WlWsSsdAz+J/pKkduXDkieSthPK29d7yUOV1Hl59Kwr/BAFrba+ppezax82j8nkAsh01b38an3nbFCX2oM0a73z2aroKRZq+szgrRQFjDUfqdV77dz/g2vsOUCwUW0n1S6oR1aIlThKcgqpJP6FTmyjac9yGN1WH1izesfXidvrxHGdeCcjw9k0CaM+G83+rMrhMaNa8YqXlem1dqbP8KvWIb980z31SN3M26DSuM3euatIWllzYOmeTJyuIyu2Wluer/Zq6/Dzy17KqRBRMgfHJaV5//grOWb2IOI4xWT18LtAKOJ8aTLc/OsGteyZ52+fv5+Pf3U0pStPiqwXLQFdE3Gx/1lSd9KLTTV9csXbBiue86tXpLDIyL2aR+SQgMnrFFY5FG7vLS9YNpwPeGEkNBoCWutQeHKmQ5DfV1LX7BO8WdDyXbqOZoDB75niSW2sgzt5vrqq1vF/5Nq2PhJEC9ekmZ6/s503POp7YObC2o9Ykn+AESwIo1957GFMuU6pE/NkNj/C/rr6XY/WYyBYYrEQ04wSrSevzOAQTN8VJpJXl618PFK7funVeGOrzRkA2bx6xqLLyrEtfWl103FCcJA5R81SlqjlPSD/PA3z5446ZoT1L+Nbjloo0O129IyDYkrFZx5uR+9U+IdpGvpKop1p0/OEL1lOxaW37E/KusjkkigyHaw2+v2eCSkFQMfR1V/jK3Yd5/Wfv4N7D45y6uELDeVCLydQ845TEqEnqTS0OHbdpzS+97nQRmRcp8fNGQC6+eKsHpHvRqjeWimXyaLlqmlLiW2nqHQOQWQLi87oMyVI/PEZdOpBI+1UZBJtFqEUUMYrJXLRGwJj0NSu5DZM2CcoFLj2uB5IsGAmotgKSPp9JvEcEpqebvPPZqzlxqJ/YgTVPjHkI6fuQiB/uOcL+8SaVgkmFM/Z0lUrce6jBmz/3I24/HNNTsnhtz3yiCR6DOu9L/UNUVp35eoDh4e3/WT/ffxnzxM07YrZtE7/wpNPXd/X2n9uME7VgW36efDbILrzpBdunLlBpKyuaVQ0KYMWhCA7wTvEa43xCgsF7QdXhSWMdlqyTopiWS9eQulfFGIxRrAjWGmyUzgAipmWDpAm3qUCnZbYOawxjEw1eduogLz9zJUnisaIzJhvIt1dMKtFce+8xPJnxrYoDiBO6ixFH6/Cvdx+hVIiy/WQXCcmTHb1JEqW8YOj5QGn0CtP4+f1m/z2YFwKyeTNmxw784KpnPtd0DxWaSZIgErWMazK1pDUI6eg3leIVat4TN2N84lCxlApCtWTpKxforpTpLheolqBSiigXLOWCUIosRixGJPOGeZrOM50o0w3HZL3BsboyVWsy3UyYaCjNpkMx2CiiUogoRNIqy1UFsUJcn2Z1XzfvvnwDXh3Otgd9Kxs4e49HKFjhwGSNG/aMUSoYEudApVVa73w6GDQq4rwieV/gfF9GUMUkcUOjvqUrTnrRr6+76yuf2JlnQ/8n/ZT/6cwLARn6rU3KDtDuxRcnRGjSEGmN/tQTlDZRSNUgxKJiSBLHdAISNykVCyztK7P6uDKrh3pZOVRl9aJulg1UGOwuUS2XKBcKWJN1LPkJvKCKp+E8U03H0ckGe49Mcf+BaX708FFuf/QYew9NkwDd5SLdUQHvHBM+4r0vPp7BrgrNRClKgpfUBpmdvaveQaHAjQ/u5/FjNfq6SqkQiGTesBSfedhSz5eHrHNLKnf59Oqc7R2IzMLVzwV2bt64UXb8tD/MLwDzQUBkdMsVbjFUo0L3hRo3ER8bodBSnyIjGCD2hlozoRFPY61l6WCVZx3XzzPX9HHq2kWcsHwB3aXCjztcdu+ZaCTsuP1BvvfAGONNwRpPPY6ZqjsSF6NiiGxEpRTRVYzorpRY1Fth1WCFs1f185LTlmGN576DU3z3roPsuPcw9xyaYnqqzh+8ZCPnrltGM46xxuCxafzkSc4ovRZ4rvnR/rTPScveSgWkszuKZJWL6V/XLk3xkqW8gBgh6l94CfDnQ5u2KszdFihzX0CGhw2jo86ftnl9ody/hDhRwYsYj5EIVaUWQ5zEVIhZs7CbM45fwsUbl3L2hqX093S1djVWb/CD3Qd5cN84Dx2cYP/RKY5N1Ui8UrSGvmqJFQu72bRygFNXLmCor8rmTSupxY/x2Zt28/3dR8AY+gqpwxUTodmiOaoe71ymzRgKFnpKhnWL+7nkpIW87Kzl/PZzN3Dr3mPcsecIv/6s1cRJgjFP72fxCoXIcv/BSb730BiVArjE546tdt4X+cyX1YiYTEhagpNrW95o4ij3D60DCqPDc7sD49wXkIzeJScvNl39ErvEJS6xjVqMqmGgWuDU5b2ce+IqLjpxCSevGqRUKgFQix033/Mot9yzjx8+NMaD+yc5MN7I3KDZjiVV0kQE5xWPpVQUlvUVOWPtEl5y7kqGL1jH8AXr+NbtD/FX37yb2x8Zp1zpoVI0uKwsV7HYos2M+XRf0y7hBw8d4eYHDvHhb97Dict6efkzV7Ll/NVENj1H55s4bxAxWHxrmKfhQZ8Necs1O/dzbDpmoKeUpc5khlaHOpYnXKpkRVuZVEhH6pWAcXGsXgonrjz9wvV7RXYxMjJ7WYU5w5wXkM0HUh3ZucbzCl0lyj7RwXLEqsU9nLp+KeefuIRNKxZgo9Sl30hivnrTPVx/xwF+9PB+9h1uMhkrJjIUCwUKUUSlZLJIeLoClCcbSGIyD5TlSA2uvm0fX7v9Mc5YWeW1F53A5Wet5pJTV7L9u/fzye/cx/0H6/SWhQiLojRtKVVxfNJS/UplizFFEu+585EJfrj3Tj5yzf1ccGI/Lzl9BeevX0oxErxLSNSkLmORNCsZiESInefaux6jXLRI7EiMTYUayPxYrW7yufNKRFKZUG2pWXm2sXp1hVJP5BZsOAm+u4vrMeRa2RxjzgvI1uu3cols439deZl99nMvpasg9FYLdJXK5PGGxAnNLC3ceTg6XeeefQfZ+9g4TQ9RsULZRhhr0hQO71OhyGMTmU1ujMf7dNhZY+gtG5wUuOPhJm+96ga+9P3djFzxDF7xrA1cdvoyPvHtu/jUDXsZdxELuyyGGOeztURyN6xKGqPBUy1ZrC0y6Txf/LdDXP39xzh9dS+/ev56nnfackqRRb0n8YrB4zBYa/juPfu47dE6fUVABasGk/W+9mSesWyWSEW+Te4mzv8XBXUJUqhQXrhkKcDmi2HHHLXU57yAXJxd2Z6xYenqtYt7Z70qQJHIKmBw6olEeM2lp/GqS0/lRw/u56a7H+fW3Ye4f/80+49NMT6VEDvBGDDGYK3FRgZrhbR+xLTcw94DklAuKl3FMtfdfYgHPnw97/rlk7nstNW8+6XP5PlnreZjX9/F1XePUyKhGBkw6T7SsGOmJIlNn/NKAeirCOqK/OChCW5+4BbO+te7edWFG7jstOOoFLIAt3d4dVx71z56bAPvIqaStCoREYyJKFqhaAGTdaj3jrRbfV5/kto4ncnt4j0alSmUqutb3/IcNdTnfEamMQbvffGq7V//0foTN66frsfeCEYRSkVLb3eBwd4KC3q66C5FPFVywbGpafYenOT+x47y0P5xHj4yxeHxGuNTMRMNpZF4mk5pJukV3Hdk8qbnEVEslYgbCfXaJG+6/ER+5wWn0lUqo3j+6eYH+Ktr7mb/pMNma4c4ryTOp4t+Zlf3WC1GPcUIStZSsRasYaKhJC7h5OU9vOjM5Zx7/CBLB7vprRTBe5qJcmg6Zt+xOo8emeD+g9PsPjjFnsMTPDIWM1FPc69K5RLVgkVMR4ZLrj5qqoQ5laRQ6orcvnv+5JY/ffW7No9cF+3YdsmcNNbnuoAIoBeecsrAsdNec5+vLFsgSaw+q2QyVrAilItF+rstSweqrFs2yAnH9bJmaT/LF/bQ3xNRKZSf8gCJeuqNhOmGY7qZUGs0qccJ07GnEXtclsJurFCIDJExYARLzBmrh4iiCIMDKZBowpGJOA0oeqXpHfXE0Wg6xmuOQxN1Hj44wQOPj7Hn4CQPH2syVnOIKsVCRFcpouGh3mhSNU0W9pVZMtDN8gU9HL+4h43Lejl+qJslfV20LwSO3fvHuWXPMW554BA/eGyCR8djLEqp0pXOhj4NKppMYDxJUij1RM2Hd37q1g+/4fVzucpwbqtYmYv3YRla3VfoG0wSVSNIuWhxqtRjxRZKJF557GCNPY9P891dBxBjKRUNvT1lFvcVOG6gwuLBKkP9VRYPlFnUV2FRb4WBni6qpYhqOaK7XPyJTy9OlInpOo3EM92YSgNyCE3nacQOVaFcsAxUCqzo66Jr7RCVjvTAw1N1bn/oEN+//yC3PHiE+w5MUWvEdBUiTFRk31iTh48c5Mb7j6BiKUeGcjFiQbXAuqEqm1b0csaqQU5btYAtiwfYcvYaJut1dtx/jGvufISbHjzMkbhIf0mz2pa8FNkJ6qlPja8B2Dj8JJVZc4S5LSAZRyfiqKcxJS+99ES99IzjWLagzHTNcdsDB/nidx/k/n1T9HdFlDRKq1eN4BGmao57JmN+9NA4cZJW3hmjFCNDd6lMd6VAtWzoKpeoli3VghAVLFEUZY0PDGkjCE+cOGLniBOhGSc0mjHTiTLVcNQaCXHisg6/mm2vNGIlEsUWClSs0F0S+ntKrFk6yJlrFnD28Qu4dNNyLt20AlDu2L2ff77jca69bS97D9UoFCMqXT30WAM+9bYl6tk31uSRIzW+tfMARpRlfQXOXtPHJaeu5qINi3jByUt4wclLuG3PIf7fjt1cc89hKuUCJTTr7pIma5pi15xUqzqZ0yrW8PCwHR0ddc+85OWb3v8n22699KxNEbM+85HJOu+96jtc/W+P0ttbwjuDzzw8+eq0QKuRQ+oGTd2hTiHJXKHq88pDsoIqP2MhTpNKHth0v4Y08zayZsYaIBJBI1HEJSweqNDfXWKq1uTRQ9NMTtcplkpgCqCOatGyfFE3F2xYxEueeRwnrxoC4PDkJN/60T6+fMtebn1kisQLPWWbFgf6tOw2T7URdUw7S9MpZeM4bqiPyzYt4qVnLGdN1i3lMzft5sP/sotxX6BaVFyiLqr02njf3dfe/uE3PHtE1WwTmZNu3jktIKoqIqJvectblnzgf//xvV093T1JnBYRinq8h0IU4QV++/98g+/ccYBybwWfZOkWmjpcZ3cEMWneOuSpF0jHJtnAy90+Kq0s4PRhXt+X3UmaMCgIYgxjE1OcuabKb15+CmcdP0S1XKYeOx47NM63bn+Ez93wEIdrQnclIk4cTZfQjBO6jOe8TUv4g5efwXELeshzzL57zwH+7jsPcOO9+6k7S3epgLGauqPVISbCiEGsRcXiXEKtmdBXtrzw1EW87uL1rBzs4Y5HDvPuz97CA4cSeiuRk64+29h/77V3fuh1QUB+gclHY88DDzx479q1a5bEcaxi0mu4iuKdo1iIeOTIFFeMfJXJhmANuLxmPOtSopknB2h3K8niH4rMOFj76O2s2vb78pVrszi3KGqEyFomG57nn76QP37teVSLBWhVL4KY1Ph48MAY7/7Ujdyxd5quriJ4ly3DpoyNTbN+RTdX/dZFrFg4SCNxlLIA6E337+Mz/7qb6+7ez2QjoVosEZUMGJuet1gMYNLEXWIXMzbtWN0Hb3zeibzi3A3sH5vkNz5xE3ftq7kFS4bs2O7brr37r940pwVkrhdMqaZpqJOVrvKjACLi847m6RrjlmYzZsVgD6+4eA0TtWYaT87UpLw5SKsFKR0NFfKeuVkBk2q7oUNaY6Iz7tvVhnnjuDQHyqJM1WJOX1Hig1eeS6WQprk453FeUlUuST1aa4d6+PibL2Td0m4ajRhFcYlHPQwO9PDQoYTXfexmdu45kAYO8cRJwrnrlvCRXzuHT7/lfF5zznH0dCUcm4qZrHkaziJeUZfgfEIziTFqGewpcDg2bP3CPbz972+iqxjxt2++kDNX9zExWaMweXiuj585LyCQfkb1zu/NHuvMeVMxJkLV86IL1jPYBXEzRrzDaNbtRNN8JPGKSTuA0tHupFVwhU+bK2jefSR/PhOuVh06tGvOM3tE4jq/+UsbKRWKNJyhbPKYdna6JrVZ6rFnoKeHD175TEo0cc6TW0dJAv3liH1Hmlz50e/xZ1+5g92PH6MQCek6iIazVi/mva88l+v/vxfxidefwxVnLWFln0Vdkt7UpRWMxPg4oazCQKXI1374KK/4yHc4NlnnY284R4/vK1DX0gMAu0bnriYyH7xYAlAqlQ4+5QZZcuDKJYNsXNnPzXcdpreriFdBs7wlAJ9nwOYzgmiWFgKieSBN2naL5GZGx/hR2u8hFb7pWFm7rI8LTlqeqnyi6Kxrl6hg1WEMNJuOTSsGefHZ6/nUdbsY7Ktm+VNKXS0lq8RO+Ytv3Mvf7bifTcurrFoywNKBMguqZbq7inRXSvR1RzzvjKWsGqrwjdse5959x4iiqONULU0BozF9fX3sevgof/HNe/jTV53DOesGueGaI4cBDuy8PgjILzqNRuMI5Al37d8zTxdPnCeylk2rF/C179yH7+tBsZjIpsuVicFiECOIkTQpESUyipoIxGS153ltRd7eh1SYoMNSyeMJaT26a3pOWTNEpVRM1/TIli3otF9A8WLT/Zo0Pf6lFyxj9Mb78ZqeT3osh8vks7crIk48Nz04xg33HsaJhSiiaPNgSloWVRGHtVE6k3pte9/EtWZP7z3lcpGlg90AOBfTnBifSPdz/c/2x/pvxLwRkEql8mA6giTLkcpeUJ/NAJ44iRm+9ERWDvXS9DBdazIxrYxN1hifqnG01mRiOmZyOmZ6uk49dtRjwblm6uYVi/rUo2UkEyST1prnzRqMyZZBM2kvqkjSK//ywSqQGu6GJ2m8kHvBFMQozimnrFzAKasGuWPvGJVy1C6CIo3EiypioFougFTSakfJBS37+Jp2ik+7wnc4FFSz3DKf1qygGGNYP5TWx0xPN7QxNfkwMJflY14IiALs2rXr8QsvvJBCqpA/CekSz2uXDrB26YIn3cJrTKPpqTUc0/Um082YyVrC2FST8akmxyZrjE02ODLe4OhEg2NTMePTDSZrCZO1hFocU2/Eaa5WtvRBZIUjUw3q9TpAq3n1bAHpfGwRYlXKpsjpawf4/kPH6Mahasj7duURHKNpar6YGJd2iaDVEzgd9hiUorpUwCVbM0Q6iqgktaucg0U9ZQAzNj4h8dG9ewF2DO0KkfRfVCRzP/7lBz/4/U/+04+O9Sxc2z/YE2l/b0l6eipUKxHVapH+3iL91RK93VW6ugpUihGloiWy7a/ISIFKCSolGOztespjtnFpXlbDMVXzTNUTJqfrjE/XODLR4Oh4g2PjMXsOjXPcYDoDpAvaPP14y8InAKwcqhLXmjSibhJppusVmrSAKjfu0xhlnhlsUl9upgZKVnPuTAFIkyxjBHWKczGxdxiEciHm+AVdDPVWvKoa15x4kD3X3pzFmuakixfmgYAAiqr8o8j+dRefsCdaUOz39boKXrwC2kjtiiiiVCjQXa1Q7SpSKRWpVixdFaHaVaKnu0h/V4X+nhL9fSUGeir0dBXprpTp6SrQVS5QLkWUIpMZugLYrLsJZKr7050lLk7S8ltSAXiqctrcRFCF1Yt7OW1VFa8FxusxtUZM7IRm2lwXbwQVS277pP6FpF38lM0YBWsoFiO6S5aeSkRftZtFvRVWDESsXdTDuuV9nLhskGqp6AFTqB26CZi+/noimLtlt/NBQNh88Va7A5I+27yuXC2eNl3AF1SNkqCUWl1I1FjqTZhuNvGujvOK8x7nE7z3OElXhbViMQUhskIxspQKlq5yRFepQKUS0d1VpKdi6e0q0tNdobe3TG+1SH+1TF93gZ6uEt1dZbqKEZVyia6iEEWCLUYz1oZKm9m1slxa5KqTkHD++iX88x89n3rDMdXQtOlEM6bWjKknnmacpro3vUtT8F0reQYxhoK1VIpCd6lAT7VEf3eJ/q4SJTtbOD2PH5vkxnsPyDU/2Mu/XHPddYBs3br15/fD/TdgXgjIUKYj1yf2/4uZnv5dNVYS10Bzz4+YVC3JdHdrBGuFQpSnkqT1317agyZt7JYG/+pNmG7EONfAky3XlpWoppqMTyPWJm3GUCwYioWISjGiq1SkXBJKBaG7WqS/u4jXAmuXlXj1L51OT1cFr2npVHZkhAS1wnRTKRSgYIp0V6C78h//rqYaMYfGJjkyXufxYzUeOjjO7oM17nv8KA8/PqZHamplcmK6efDw1wHdsWNultrmzAsBGR0d9QC2fsttvr5xypaXV716hYKIsWk+lNKqMW8lJXpQ8S0PUnskCJ1ahYhgjaT2iviWoS1koXeN0piJuDRurkLTQ7PmOTpVJ9E0KNlMHIfHa1x08hCvfM4F9FQqqbcVSd2vCE4dhSji6u/fzwf/4YcsHKxQshHVUkSlbCmW0mziYsFQtGCMbdkkqumM2EyUZuKIk4Tp2FFremqNhMl6g8lazFTTU0+EOF2mERUhEqFkIz/QVzL1Yw/cfu+dX39krtsfME8EBNDh4e12dHTLgZMXHPl8ubL0StWCEyHKm6zlwbvUY9PxRjpjGOkLMwJ/kMU52vEPJDeiU4+RiG8FDyVr/IkxqFgKkacSFRmfrrOw2/IHV27mNZefikFwvkMkRVAcRiyN2PPxL9/B3kNTHJqIibN8LS+5JpYb4e0ZL/Nwkx26lReWlt6mzSaMJXNNWwoGShbERFneWAHVRNXFcuix3dcDXLx1q2UO2x8wfwSEUUYBmDhw96dM98orTaHHCC4NlWl6lWypRBmttQjzQJ/kr0vHNtnjXNDyeEXHVq2mB5l71QsYpxSso6aG6fFpLjl9Ke9+1fmsO26A2CUkpO7cVuKvpLGNQmT4l5vv5c7dYyzsrRADpbz5W+bBbSVFZkFRbZ9oimkvGZedIACuFWzU1hpC+ARrBDWqUijZ5tHHp448uPOvAXbM0VY/ncwbAWF01KEqe0S+c/LCE3eWlp+xydXrTkWsajtlpFX+AeQtb2YE6UTyZWHT57witmPwtaQinX1mrNMh+U5AreXo+BQLB8u885Vn85rLTgGgmSTpVbzjXNJjK1YK1Joxn/z6XVRKFRxZlV+e+uJppc53ki8g2vpf2/+TXwTyc2sdMN8GnFqM975QLJmkNvbP9Ye+t2cul9l2Mh+SFVsMb9liAFebfOQPpFkDMdnKUZqtS97Ovm0NMW3fWmud54mGHYmH7Vli9vvambyoJzKCa8Kxo+NcdNYSPrP1hbzmslNxPib2Po26yxMHubq0hv7rNz3InQ8cplIm7YPVsQ4i5Mu/dRyzdRo6Q+Dy885VwjwpcvYt/T4SBBE/eUjc3pv+EpDR0S0/mx/lvznzZwYhNdYzw/LLXd0b7i0vOWG9q017tZi8kRq0x5GQt9/s9LW2o9DtJZ+zZ1TbAboODUYkbROEtRwbn2Kov8D/esMF/OpzTwUMcdzEWknbx3U2Ve84H2tgqlbnqq/eSaEQ4Z1ivM+sIu14Q7Ygj7TPMz9/RelsfNWaDXPLpeMLmGFnee8KxYqd3H3brTuv+8JtIyMjsm3btjk/e8A8ExBAt2wZtYAbP3rvn5UWrPioqnjjXLoGhrR0jZbKLrnK0tJLaNkkLZVrhi7UNuQ1u4+MoZYkNKabvPD81bzjyvNYMdSPS+ooFpvFHFLBkhkzEoB3nqhY4AvfvIOdu8cYHKik/XXz0+mQ3fwTzJgBn1DF2DbaO+VgRlWk+pbQGSs0Jw8x+eCt7wCmt+3aNedXlsqZVyoWwOjoFj8yMmL23PGFT00+ft9dxhgjTr1AumaOapq27tNbq/6jtexapopo+uWZ7P/8lnuQ1GevG8PR8WmGug0feuuF/Nk7L2fFUB9xnIAUZyyXNnvxm/y5yBoOT0xx1VfvobuYFk91LkPdXtZt5vqJnSpjvn2ufqWfsb2PzltexWgUDN5FxYqdemTn9Xt+8OXrRkbUzOX1QGYz32YQAN22a5cBqR/dv+u3Sr1D10bRAo9LyIIOMy6rki14rEjqxcrKCk3LcE9XgMoXAxWfqlimINTimGSqycsvXsPbX38hQ4M96eAWsDYLNHZ4qvL9QRb7EEW9w0RFPvfNO3j4kTEGF5RpOj9DBco1wLTXdIc61XGOafO39HFLkLPjtGahTgTEO6VUonlsX3J0787fRVW2bdkye8s5zbybQQAYHXXDw5+z+x+45rr6oQc+a4uRVST15yutqyizrryz1y5vXaHzS79qWpdhhSNjkyzpqfChd13C+9/xSwwNdtPMaj1y4ZLOQTsrtpI2x05TQQ6NTbP9a/dQqhZwSZxpefnx80N3PPb5gqPZ7JLrgz5ddbflaIAZq/B2LjBqXUyixhlTsBN7b//Lg7ddffvwltF5NXtAp0N//mFUVRcs2LBs2ckvv6MysK7fNWsiecFGBwptXQpatgUmrypXjFgiK0w1Y5Kkycufs4G3vfYiFg50k8QJSGbAzw4yQquIa3YWr/dQKFj+7/ab+PBnbqW/r4J3grMeo23Bmnn1nzULdvgRJHvNS1s4jdL6HDMrH523lS6pPXzPgZ3/9METRkaOTGzblhcQzx/mo4qV42XLFsuR+x4tHbzrDcurQ18UW0nw7gnfiYggHny2DGDreZ/aI8YaRDxjYw1Wr+jhHW94Ns897wQA4jjBWiHzUbXe+3T1HpC2HLLWsv/QBKNfv5PuShlNfNpdJU84lLZwkT8Wn3luTRaFkfwlcvtIcreuMalgZOvpeNE8IR5TKHmdOhIdve/7b4SjY9t2bbHM0SUOno75qWLljI66zZtHon13/fOXxvbv/JgxUaTqkpaKlZMFEiVv0JA9hyrWCvV6wuS04xUv2Mg/fGiY5553Akkck/gk81AJ/icZW5l/2RjhE1+5nf0HEoo2U/06GkKkiVI6Q71qOQs64iNPNNo7tut4reAUUY83mkSG6OiDP/zTx+784pc3bx6J5ptqlTOfVawcGR7ebkZHtxQ3nfO7N3ct2nRK0px2xti0YZSZMWVkKSkQGYOXtBfVhrV9/N4bL+GSc9aBT3tKSZR1Qnmar/jJCqNE0vpvay33PXqUK97+jwhlEG3VirS2BTRXj5Dscpcb8ILOqifJXc/5rNOeeaTV7TGxmpRLlWhi9799c9fV77988+YR2bFjm2OeqVY581nFytHR0Z0KUju479svXVys3F7sXlkV1/A+MkbyYIECXjDikcgyNV1HFH59+DTe/Npn0dtdJk6SrNBJEDUtnf/HVQh24hU8MZFEfOoLNzM5ntA34ElcK4+kjaStiFpeqzzGkaXIdPqN87UIBVpCr23RAlUSvCtFvdH4njsev+vqT75GVb3I1lmBnvlFEBAAtnmGh+2B0dEHi2bBCxeuKl4vvYs8zVgxkYhJVZDIGhItcPToOCdvWMi733QJ5521BtXc1jDkjROA9qD9CfCaUIjK3PnAPq6+7iGqvUV8nCcderJsxHT/WV5XO5dqpm2er03S8nrlL2bRdFFJbZb0ra5YqtqpI/cePHjHt58PB/bLli0W5qdqlTO/bZBORkfd8PB2+8hD1++YOPqD19pGzZqolHjXVJwSWWG81gQavPW15/DZj7ya885aQ7PZxGnSjobLE5xgPwGpaiTAVf94C1ONmKLaViO6lutW2wG/ll2Uu6Rdtiio9x32SnZrd9fGZEFRUQ8ucYVCycaHHz104O4dlx3a86+3Mjxs56vd0UmwQWaxefNItGPHtmTNxhe+vXfZ+f9HbJ9PmhM63fT2omes5ffe/Cw2nbAM7x2JU6K0uOPJv8nZNsOTBAShHaRzXilFET/cuYcr3/VlSqUIvMG10l7kiROS6Uhnz71Tua3BzDhLPtnkDbRFBG+SpFjsihpHHzu29+HvXjJ2yz/fln8HP903OLcIKtYsduzYlmQD5EOrxJX7l57/vkWLlvDKF5/krrzibFuICjTjGCMmrZOA/8CMMRMLqHr+6h9uoRkrlciS4NqGfsveaJMLnWSqXWrIZ6pV2mCrZX+knU0AYsCgXpJCsRpNHLr/0MFdN71w7L6vBeGYRZhBnoKsAtFtPPUVF370Y+/+yEXnnXY6Cdr0idoI044ezuzUOIMnmUGezGDPi6GKUcS3b7qPt/zPr9DTW8ls7E7DYmagb+axWpGOdpGUSU9C8sBhK+PXqVjjomI5mtj/wG2P3Hz1qyaPfH8Xm0cignDMIAjI05BfTd/2thWVF7/sMyPPOOOsd3dXqySxS8Sks+9TCUdnAK8VIHxSgz0LepCuLvXqt25n567H6aoWcdpeg2TGsYx0/HIyc1ed52BSmyYt0IK0a73xUaFsDDHH9t3xhXuv/fPfBA6zeXPEjh1BOGYRBOTHMTxs5fOfd6rKN77xjcvOO/e8q3p6e1Y455z33lhrn/Q7nCEgT+vmTTsWFosRX732R7xz2zV095TTru1CR+cVaWWRdOp0+YwxQ07z45rMDoFMSGxSLBejpH6kdvSRO9+3+8ar3pce5FfmvbfqqQherB/H6KhTVVHV6HnPe941n/ybT15w3333bbfW2kKhIKqa6FNIQB7BfrqkRE+aqlJvxHzqs7dRLBQRR5prlXmtTOqnbXulOr1aeTS8lapOO8Ey81R5dc4b0YKxUX3/A7fs3/X1c3ffeNX7RkY0XUQxCMdTEmaQn4Dt27fbLVu2OIDbb7/9ymXLlr1/4cKFSwCSJHHGpMtA/SSBwcRBqWjZ/qVb+cMPfZv+7qwYKk9CzG8zqptm2iV5wmT6vEl7aIlHVZwWxEZRmcbE40lj/P4P3nvDVe8F6rmN9TP5YuYwYQb5CdiyZYsbGRkxqmpPO+20T//O7/zO6bt27fqriYmJOIoia4zxzjn37xUQVSWKhLGJST7+DzdSiiLU+RmCoKqomzVDZLlW0pHCbhSsN9jEqfokAesLpaotNBpa23fXl/bde/W5995w1R8gUocRE4Tj30eYQX5KVNWKpF09vvSlLz3j9NNP//1ly5a9rFAoAPg4jlVEjDyliwu89xQKBf7672/g/f/3WoYGB0jUATY1DWaU7+YqWlYrkj1P28zxiFG1JrLWovUpGrX9354+eOe23Xdd/R1oeeby9bEC/w6CgPwHyNY/NLmgfOELX3jBueee+6ZFixa9MBMUnHNJZsMYSSH1J3mMWI6MT/KyKz/N+NEGtmTxmq4bImLSXCvNljJoGevpgRVRNeIFEWMja6IIdQ2aU4fG6/WDn6+N3fGph+/61+8AjIyo2bZtKzD3+1j9rAkC8jNAVdOIQ9aGc3R09IUXXHDBr1Wr1ef29va2+rp771VVnarinadYKsqHP3G9fPijNzAw2INziYC01jBHTBoJEQRVjxEVjFERI8ZgRfA+Jm4cSzSevH56+ug3pvfdsH3fvl17s/OSNNkwCMZPSxCQnyHbt2+3w8PDmgvK3/zN36y++OKLf7VSqTyvWq2eUCwWlxaLxdb2R6cSXvaqv2FyKgFcWq5hchNEMJL1DTaCEQM+xic1Go3Jumrz7rh+7EfNybHrDx544IbJw9+7O99vqkqNErxT/3GCgPwcyASFXPUC+MAHPtBz/PHHn7Fq1aqNR8fG1p926qauj37yG8d98m9vPKN/oAeXZKkippDeqyKGMU0me9XHEol+S5Drjhw7eGBy/IFdY/tvf6jzmCMjaq6/fqtJu62HGSPwC0Dm8YpyFewpqDzNTYBy9v9MRBge3m6Hh7dbGAneyMAvNqoq27dvt9ddd12UCU0mOK1AxxORdiBkZETN5s0jEcPDQSD+Ewkq1n89/97fILhmA4FAIBAIBAKBQCAQCAQCgUAgEAgEAoFAIBAIBAKBQCAQCAQCgUAgEAgEAoFAIBAIBAKBQCAQCAQCgUAgEAgEAoFAIBAIBAKBQCAQCAQCgUAgEAgEAoFAIBAIBAKBQCAQCAQCgUAgEAgEAoFAIBAIBAKBQCAQCAQCgUAgEAgEAoFAIBAIBAKBQCAQCAQCgUBgvvP/A4Om2K4fNrl6AAAAAElFTkSuQmCC"

def get_logo(size="medium"):
    if not PIL_AVAILABLE:
        return None
    try:
        data = LOGO_B64_MEDIUM if size == "medium" else LOGO_B64_SMALL
        img  = Image.open(BytesIO(base64.b64decode(data)))
        return ImageTk.PhotoImage(img)
    except:
        return None




#  CONFIG
SUPABASE_URL = "********************************"  # e.g. https://xxxx.supabase.co
SUPABASE_KEY = "********************************"  # your anon/public API key

# Supabase/PostgreSQL uses lowercase table names
TABLES = ["booking", "car", "customer", "insurance", "payment", "staff", "usergroups", "users"]

TABLE_DISPLAY = {
    "booking":    "Booking",
    "car":        "Car",
    "customer":   "Customer",
    "insurance":  "Insurance",
    "payment":    "Payment",
    "staff":      "Staff",
    "usergroups": "UserGroups",
    "users":      "Users",
}

TABLE_COLUMNS = {
    "booking":    ["booking_id", "customer_id", "car_id", "staff_id", "start_date", "end_date", "total_amount"],
    "car":        ["car_id", "model", "make_year", "status", "mileage"],
    "customer":   ["customer_id", "user_id", "first_name", "last_name", "email", "phone"],
    "insurance":  ["insurance_id", "provider_name", "coverage_type", "expiry_date"],
    "payment":    ["payment_id", "booking_id", "status", "payment_method", "amount"],
    "staff":      ["staff_id", "user_id", "first_name", "last_name", "email"],
    "usergroups": ["group_id", "group_name"],
    "users":      ["user_id", "username", "password", "group_id"],
}

# SERIAL primary keys — excluded from INSERT (auto-generated by Supabase)
TABLE_PK = {
    "booking":    "booking_id",
    "car":        "car_id",
    "customer":   "customer_id",
    "insurance":  "insurance_id",
    "payment":    "payment_id",
    "staff":      "staff_id",
    "usergroups": "group_id",
    "users":      "user_id",
}

# Dropdown options for constrained fields
FIELD_OPTIONS = {
    "car_status":     ["Available", "Rented", "Maintenance"],
    "payment_status": ["Pending", "Completed", "Failed"],
    "payment_method": ["Cash", "Credit Card", "Online"],
    "group_id":       ["1", "2", "3", "4"],
}

ROLES = ["customer", "employee", "administrator", "technical_staff"]

ROLE_PERMISSIONS = {
    "administrator": {
        "Car":        ["SELECT", "INSERT", "UPDATE", "DELETE"],
        "Customer":   ["SELECT", "INSERT", "UPDATE", "DELETE"],
        "Booking":    ["SELECT", "INSERT", "UPDATE", "DELETE"],
        "Payment":    ["SELECT", "INSERT", "UPDATE", "DELETE"],
        "Staff":      ["SELECT", "INSERT", "UPDATE", "DELETE"],
        "Insurance":  ["SELECT", "INSERT", "UPDATE", "DELETE"],
        "Users":      ["SELECT", "INSERT", "UPDATE", "DELETE"],
        "UserGroups": ["SELECT", "INSERT", "UPDATE", "DELETE"],
    },
    "employee": {
        "Car":      ["SELECT", "INSERT", "UPDATE"],
        "Booking":  ["SELECT", "INSERT", "UPDATE"],
        "Customer": ["SELECT"],
    },
    "customer": {
        "Car":     ["SELECT"],
        "Booking": ["SELECT"],
        "Payment": ["SELECT"],
    },
    "technical_staff": {
        "Car": ["SELECT", "UPDATE"],
    },
}

COLORS = {
    "bg":      "#f4f7fb",       # light grey-white main background
    "sidebar": "#1a4fba",       # deep logo blue sidebar
    "card":    "#ffffff",       # white cards
    "accent":  "#1a4fba",       # deep blue accent
    "accent2": "#2e7dd1",       # mid blue
    "text":    "#1a2340",       # dark navy text
    "subtext": "#5a6a85",       # muted blue-grey subtext
    "success": "#1e9e6b",       # green
    "warning": "#d48c00",       # amber
    "error":   "#d63b3b",       # red
    "hover":   "#e0eaf8",       # light blue hover
    "border":  "#c5d5ee",       # soft blue border
    "sidebar_text": "#ffffff",  # white text on sidebar
    "sidebar_sub":  "#a8c4f0",  # light blue subtext on sidebar
}

ICONS = {
    "booking": "📅", "car": "🚘", "customer": "👤", "insurance": "🛡",
    "payment": "💳", "staff": "👔", "usergroups": "👥", "users": "🔑",
    "Dashboard": "📊", "Functions": "⚙", "Roles & Permissions": "🔐"
}



#  ROLE-BASED ACCESS — pages visible per group
GROUP_NAMES = {1: "Administrator", 2: "Employee", 3: "Customer", 4: "Technical Staff"}

GROUP_PAGES = {
    1: ["Dashboard", "booking", "car", "customer", "insurance", "payment",
        "staff", "usergroups", "users", "Functions", "Roles & Permissions"],  # Administrator — full access
    2: ["Dashboard", "booking", "car", "customer", "Functions"],               # Employee
    3: ["Dashboard", "car", "booking", "payment"],                             # Customer
    4: ["Dashboard", "car", "Functions"],                                      # Technical Staff
}

# Tables where each group can INSERT/UPDATE/DELETE (others are view-only)
GROUP_WRITE_TABLES = {
    1: ["booking", "car", "customer", "insurance", "payment", "staff", "usergroups", "users"],
    2: ["booking", "car"],
    3: [],
    4: ["car"],
}

# Currently logged in user
CURRENT_USER = {"user_id": None, "username": None, "group_id": None}




#  SUPABASE CLIENT
class SupabaseClient:
    def __init__(self):
        self.url = SUPABASE_URL.rstrip("/")
        self.key = SUPABASE_KEY

    def headers(self):
        h = {
            "Content-Type": "application/json",
            "Prefer": "return=representation"
        }
        # Support both new-style sb_publishable_ keys and legacy anon keys
        if self.key.startswith("sb_publishable_") or self.key.startswith("sb_secret_"):
            h["Authorization"] = f"Bearer {self.key}"
        else:
            h["apikey"] = self.key
            h["Authorization"] = f"Bearer {self.key}"
        return h

    def get_all(self, table):
        r = requests.get(f"{self.url}/rest/v1/{table}?select=*", headers=self.headers())
        r.raise_for_status()
        return r.json()

    def insert(self, table, data):
        r = requests.post(f"{self.url}/rest/v1/{table}", headers=self.headers(), json=data)
        r.raise_for_status()
        return r.json()

    def update(self, table, pk_col, pk_val, data):
        r = requests.patch(
            f"{self.url}/rest/v1/{table}?{pk_col}=eq.{pk_val}",
            headers=self.headers(), json=data
        )
        r.raise_for_status()
        return r.json()

    def delete(self, table, pk_col, pk_val):
        r = requests.delete(
            f"{self.url}/rest/v1/{table}?{pk_col}=eq.{pk_val}",
            headers=self.headers()
        )
        r.raise_for_status()

    def call_function(self, func_name, params):
        r = requests.post(
            f"{self.url}/rest/v1/rpc/{func_name}",
            headers=self.headers(), json=params
        )
        r.raise_for_status()
        return r.json()

    def get_stats(self):
        stats = {}
        for table in TABLES:
            try:
                # Simplest approach: fetch all rows and count them
                r = requests.get(
                    f"{self.url}/rest/v1/{table}?select=*",
                    headers=self.headers()
                )
                r.raise_for_status()
                stats[table] = len(r.json())
            except:
                stats[table] = "?"
        return stats

db = SupabaseClient()



#  RECORD FORM — smart dropdowns for constrained fields
class RecordForm(tk.Toplevel):
    def __init__(self, parent, table, columns, existing=None):
        super().__init__(parent)
        pk   = TABLE_PK[table]
        mode = "Edit" if existing else "Insert"
        self.title(f"{mode} Record — {TABLE_DISPLAY[table]}")
        self.configure(bg=COLORS["bg"])
        self.resizable(False, False)
        self.result = None
        self.entries = {}

        tk.Label(self, text=f"{mode} {TABLE_DISPLAY[table]} Record",
                 bg=COLORS["bg"], fg=COLORS["accent"],
                 font=("Segoe UI", 13, "bold")).pack(pady=(18, 4))

        if not existing:
            tk.Label(self, text=f"ℹ  {pk} is auto-generated — leave blank",
                     bg=COLORS["bg"], fg=COLORS["subtext"],
                     font=("Segoe UI", 9, "italic")).pack(pady=(0, 8))

        form = tk.Frame(self, bg=COLORS["bg"])
        form.pack(padx=24, pady=4)

        for i, col in enumerate(columns):
            is_pk = (col == pk)
            lbl_text = col + (" (auto)" if is_pk and not existing else "")
            tk.Label(form, text=lbl_text, bg=COLORS["bg"],
                     fg=COLORS["border"] if (is_pk and not existing) else COLORS["subtext"],
                     font=("Segoe UI", 10), anchor="w", width=20).grid(row=i, column=0, pady=4, sticky="w")

            # Determine dropdown options for constrained fields
            options = None
            if col == "status" and table == "car":
                options = FIELD_OPTIONS["car_status"]
            elif col == "status" and table == "payment":
                options = FIELD_OPTIONS["payment_status"]
            elif col == "payment_method":
                options = FIELD_OPTIONS["payment_method"]
            elif col == "group_id":
                options = FIELD_OPTIONS["group_id"]

            if options:
                var = tk.StringVar()
                current = str(existing[col]) if existing and col in existing and existing[col] is not None else options[0]
                var.set(current)
                cb = ttk.Combobox(form, textvariable=var, values=options,
                                  state="readonly", width=26, font=("Segoe UI", 10))
                cb.grid(row=i, column=1, pady=4, padx=(8, 0))
                self.entries[col] = var
            else:
                state = "disabled" if (is_pk and not existing) else "normal"
                bg    = COLORS["sidebar"] if (is_pk and not existing) else COLORS["card"]
                fg    = COLORS["border"]  if (is_pk and not existing) else COLORS["text"]
                e = tk.Entry(form, bg=bg, fg=fg, insertbackground=COLORS["text"],
                             font=("Segoe UI", 10), relief="flat", width=28, state=state)
                if existing and col in existing:
                    e.config(state="normal")
                    e.insert(0, str(existing[col]) if existing[col] is not None else "")
                    if is_pk:
                        e.config(state="disabled", fg=COLORS["border"])
                e.grid(row=i, column=1, pady=4, padx=(8, 0))
                self.entries[col] = e

        btn_frame = tk.Frame(self, bg=COLORS["bg"])
        btn_frame.pack(pady=16)
        tk.Button(btn_frame, text="Save", bg=COLORS["accent"], fg=COLORS["bg"],
                  font=("Segoe UI", 10, "bold"), relief="flat", padx=20, pady=6,
                  command=self.save).pack(side="left", padx=8)
        tk.Button(btn_frame, text="Cancel", bg=COLORS["hover"], fg=COLORS["text"],
                  font=("Segoe UI", 10), relief="flat", padx=20, pady=6,
                  command=self.destroy).pack(side="left", padx=8)

        self.grab_set()
        self.wait_window()

    def save(self):
        result = {}
        for col, widget in self.entries.items():
            if isinstance(widget, tk.StringVar):
                result[col] = widget.get() or None
            else:
                val = widget.get().strip() if widget["state"] != "disabled" else None
                result[col] = val if val else None
        self.result = result
        self.destroy()



#  SETTINGS DIALOG
class SettingsDialog(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Supabase Connection Settings")
        self.configure(bg=COLORS["bg"])
        self.resizable(False, False)

        tk.Label(self, text="⚙  Connection Settings", bg=COLORS["bg"], fg=COLORS["accent"],
                 font=("Segoe UI", 13, "bold")).pack(pady=(18, 8))

        form = tk.Frame(self, bg=COLORS["bg"])
        form.pack(padx=24, pady=4)

        tk.Label(form, text="Supabase URL:", bg=COLORS["bg"], fg=COLORS["subtext"],
                 font=("Segoe UI", 10), width=14, anchor="w").grid(row=0, column=0, pady=8)
        self.url_entry = tk.Entry(form, bg=COLORS["hover"], fg=COLORS["text"],
                                  insertbackground=COLORS["text"], font=("Segoe UI", 10),
                                  relief="flat", width=44)
        self.url_entry.insert(0, SUPABASE_URL)
        self.url_entry.grid(row=0, column=1, padx=(8, 0))

        tk.Label(form, text="API Key:", bg=COLORS["bg"], fg=COLORS["subtext"],
                 font=("Segoe UI", 10), width=14, anchor="w").grid(row=1, column=0, pady=8)
        self.key_entry = tk.Entry(form, bg=COLORS["hover"], fg=COLORS["text"],
                                  insertbackground=COLORS["text"], font=("Segoe UI", 10),
                                  relief="flat", width=44, show="*")
        self.key_entry.insert(0, SUPABASE_KEY)
        self.key_entry.grid(row=1, column=1, padx=(8, 0))

        btn_frame = tk.Frame(self, bg=COLORS["bg"])
        btn_frame.pack(pady=16)
        tk.Button(btn_frame, text="Save & Connect", bg=COLORS["accent"], fg=COLORS["bg"],
                  font=("Segoe UI", 10, "bold"), relief="flat", padx=20, pady=6,
                  command=self.save).pack(side="left", padx=8)
        tk.Button(btn_frame, text="Cancel", bg=COLORS["hover"], fg=COLORS["text"],
                  font=("Segoe UI", 10), relief="flat", padx=20, pady=6,
                  command=self.destroy).pack(side="left", padx=8)

        self.grab_set()
        self.wait_window()

    def save(self):
        global SUPABASE_URL, SUPABASE_KEY
        SUPABASE_URL = self.url_entry.get().strip()
        SUPABASE_KEY = self.key_entry.get().strip()
        db.url = SUPABASE_URL.rstrip("/")
        db.key = SUPABASE_KEY
        self.destroy()




#  LOGIN / SIGNUP WINDOW
class LoginWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Car Rental System — Login")
        self.geometry("480x740")
        self.resizable(False, True)
        self.configure(bg=COLORS["bg"])
        self.logged_in = False
        self._build_ui()

    def _build_ui(self):
        # Logo area
        top = tk.Frame(self, bg=COLORS["sidebar"])
        top.pack(fill="x")
        # Logo image or fallback emoji
        logo_img = get_logo("medium")
        if logo_img:
            lbl = tk.Label(top, image=logo_img, bg=COLORS["sidebar"])
            lbl.image = logo_img
            lbl.pack(pady=(18, 4))
        else:
            tk.Label(top, text="🚗", bg=COLORS["sidebar"],
                     font=("Segoe UI", 48)).pack(pady=(18, 4))
        tk.Label(top, text="Car Rental Management", bg=COLORS["sidebar"],
                 fg="#ffffff", font=("Segoe UI", 14, "bold")).pack()
        tk.Label(top, text="Sign in to continue", bg=COLORS["sidebar"],
                 fg=COLORS["sidebar_sub"], font=("Segoe UI", 9)).pack(pady=(2, 14))

        # Tab bar
        self.tab_frame = tk.Frame(self, bg=COLORS["bg"])
        self.tab_frame.pack(fill="x", padx=32, pady=(20, 0))

        self.active_tab = tk.StringVar(value="login")
        self.login_tab_btn = tk.Button(self.tab_frame, text="Login",
                                       bg=COLORS["accent"], fg="#ffffff",
                                       font=("Segoe UI", 10, "bold"),
                                       relief="flat", padx=24, pady=6,
                                       command=self.show_login)
        self.login_tab_btn.pack(side="left", padx=(0, 4))

        self.signup_tab_btn = tk.Button(self.tab_frame, text="Sign Up",
                                        bg=COLORS["hover"], fg=COLORS["subtext"],
                                        font=("Segoe UI", 10),
                                        relief="flat", padx=24, pady=6,
                                        command=self.show_signup)
        self.signup_tab_btn.pack(side="left")

        # Form container
        self.form_container = tk.Frame(self, bg=COLORS["bg"])
        self.form_container.pack(fill="both", expand=True, padx=32, pady=16)

        self.show_login()

    def clear_form(self):
        for w in self.form_container.winfo_children():
            w.destroy()

    def input_field(self, parent, label, show=None, row=0):
        tk.Label(parent, text=label, bg=COLORS["bg"], fg=COLORS["subtext"],
                 font=("Segoe UI", 10), anchor="w").grid(row=row*2, column=0,
                 sticky="w", pady=(10, 2))
        e = tk.Entry(parent, bg=COLORS["hover"], fg=COLORS["text"],
                     insertbackground=COLORS["text"], font=("Segoe UI", 11),
                     relief="flat", width=32)
        if show:
            e.config(show=show)
        e.grid(row=row*2+1, column=0, sticky="ew", ipady=6)
        return e

    # ── LOGIN ────────────────────────────────
    def show_login(self):
        self.clear_form()
        self.login_tab_btn.config(bg=COLORS["accent"], fg="#ffffff",
                                   font=("Segoe UI", 10, "bold"))
        self.signup_tab_btn.config(bg=COLORS["hover"], fg=COLORS["subtext"],
                                    font=("Segoe UI", 10))

        form = tk.Frame(self.form_container, bg=COLORS["bg"])
        form.pack(fill="both", expand=True)
        form.columnconfigure(0, weight=1)

        self.login_user  = self.input_field(form, "Username", row=0)
        self.login_pass  = self.input_field(form, "Password", show="•", row=1)

        self.login_msg = tk.Label(form, text="", bg=COLORS["bg"],
                                   fg=COLORS["error"], font=("Segoe UI", 9))
        self.login_msg.grid(row=4, column=0, pady=(8, 0), sticky="w")

        tk.Button(form, text="Login", bg=COLORS["accent"], fg="#ffffff",
                  font=("Segoe UI", 11, "bold"), relief="flat",
                  padx=20, pady=8, cursor="hand2",
                  command=self.do_login).grid(row=5, column=0,
                  sticky="ew", pady=(12, 0))

        # Bind Enter key
        self.bind("<Return>", lambda e: self.do_login())

    def do_login(self):
        username = self.login_user.get().strip()
        password = self.login_pass.get().strip()

        if not username or not password:
            self.login_msg.config(text="⚠  Please enter username and password.")
            return

        if not SUPABASE_URL or not SUPABASE_KEY:
            self.login_msg.config(
                text="⚠  No Supabase credentials. Set them in the main app Settings.")
            return

        try:
            r = requests.get(
                f"{db.url}/rest/v1/users?username=eq.{username}&password=eq.{password}&select=*",
                headers=db.headers()
            )
            r.raise_for_status()
            users = r.json()

            if not users:
                self.login_msg.config(text="✗  Invalid username or password.")
                return

            user = users[0]
            CURRENT_USER["user_id"]  = user["user_id"]
            CURRENT_USER["username"] = user["username"]
            CURRENT_USER["group_id"] = user["group_id"]

            self.logged_in = True
            self.destroy()

        except Exception as ex:
            self.login_msg.config(text=f"✗  Error: {ex}")

    # ── SIGN UP ──────────────────────────────
    def show_signup(self):
        self.clear_form()
        self.signup_tab_btn.config(bg=COLORS["accent"], fg="#ffffff",
                                    font=("Segoe UI", 10, "bold"))
        self.login_tab_btn.config(bg=COLORS["hover"], fg=COLORS["subtext"],
                                   font=("Segoe UI", 10))

        form = tk.Frame(self.form_container, bg=COLORS["bg"])
        form.pack(fill="both", expand=True)
        form.columnconfigure(0, weight=1)

        self.su_user  = self.input_field(form, "Username", row=0)
        self.su_pass  = self.input_field(form, "Password", show="•", row=1)
        self.su_pass2 = self.input_field(form, "Confirm Password", show="•", row=2)

        # Group selection
        tk.Label(form, text="Role", bg=COLORS["bg"], fg=COLORS["subtext"],
                 font=("Segoe UI", 10), anchor="w").grid(row=6, column=0,
                 sticky="w", pady=(10, 2))
        self.su_group = tk.StringVar(value="3 — Customer")
        ttk.Combobox(form, textvariable=self.su_group,
                     values=["1 — Administrator", "2 — Employee",
                             "3 — Customer", "4 — Technical Staff"],
                     state="readonly", font=("Segoe UI", 10),
                     width=30).grid(row=7, column=0, sticky="ew", ipady=4)

        self.su_msg = tk.Label(form, text="", bg=COLORS["bg"],
                                fg=COLORS["error"], font=("Segoe UI", 9))
        self.su_msg.grid(row=8, column=0, pady=(8, 0), sticky="w")

        tk.Button(form, text="Create Account", bg=COLORS["success"], fg="#ffffff",
                  font=("Segoe UI", 11, "bold"), relief="flat",
                  padx=20, pady=8, cursor="hand2",
                  command=self.do_signup).grid(row=9, column=0,
                  sticky="ew", pady=(12, 0))

    def do_signup(self):
        username = self.su_user.get().strip()
        password = self.su_pass.get().strip()
        confirm  = self.su_pass2.get().strip()
        group_str = self.su_group.get()
        group_id  = int(group_str.split(" ")[0])

        if not username or not password:
            self.su_msg.config(text="⚠  Username and password are required.")
            return
        if password != confirm:
            self.su_msg.config(text="✗  Passwords do not match.")
            return
        if len(password) < 4:
            self.su_msg.config(text="✗  Password must be at least 4 characters.")
            return

        if not SUPABASE_URL or not SUPABASE_KEY:
            self.su_msg.config(text="⚠  No Supabase credentials configured.")
            return

        try:
            # Check if username already exists
            r = requests.get(
                f"{db.url}/rest/v1/users?username=eq.{username}&select=user_id",
                headers=db.headers()
            )
            if r.json():
                self.su_msg.config(text="✗  Username already taken.")
                return

            # Insert new user
            result = db.insert("users", {
                "username": username,
                "password": password,
                "group_id": group_id
            })
            self.su_msg.config(
                text=f"✓  Account created! You can now log in.",
                fg=COLORS["success"])
            # Switch to login tab
            self.after(1200, self.show_login)

        except Exception as ex:
            self.su_msg.config(text=f"✗  Error: {ex}")




#  TYPE COERCION — converts string form values to correct DB types
# Fields that must be integers
INT_FIELDS = {
    "booking":    ["customer_id", "car_id", "staff_id", "total_amount"],
    "car":        ["make_year", "mileage"],
    "customer":   ["user_id"],
    "insurance":  [],
    "payment":    ["booking_id"],
    "staff":      ["user_id"],
    "usergroups": [],
    "users":      ["group_id"],
}

# Fields that must be floats
FLOAT_FIELDS = {
    "payment": ["amount"],
}

def coerce_types(table, data):
    """Convert string values from form entries to correct Python types for Supabase."""
    result = {}
    int_cols   = INT_FIELDS.get(table, [])
    float_cols = FLOAT_FIELDS.get(table, [])
    for k, v in data.items():
        if v is None or v == "":
            result[k] = None
        elif k in int_cols:
            try:
                result[k] = int(v)
            except (ValueError, TypeError):
                result[k] = v
        elif k in float_cols:
            try:
                result[k] = float(v)
            except (ValueError, TypeError):
                result[k] = v
        else:
            result[k] = v
    return result



#  MAIN APPLICATION
class CarRentalApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Car Rental Management System")
        self.geometry("1250x740")
        self.configure(bg=COLORS["bg"])
        self.status_var  = tk.StringVar(value="Ready")
        self.search_var  = tk.StringVar()
        self._all_rows   = []
        self.group_id    = CURRENT_USER["group_id"]
        self.username    = CURRENT_USER["username"]
        self.allowed_pages = GROUP_PAGES.get(self.group_id, ["Dashboard"])
        self.write_tables  = GROUP_WRITE_TABLES.get(self.group_id, [])
        self._build_ui()

    def _build_ui(self):
        # ── Resizable PanedWindow
        self.paned = tk.PanedWindow(self, orient="horizontal",
                                     sashwidth=5, sashrelief="flat",
                                     bg=COLORS["sidebar"], borderwidth=0)
        self.paned.pack(fill="both", expand=True)

        # ── Sidebar outer container
        sidebar_outer = tk.Frame(self.paned, bg=COLORS["sidebar"], width=215)
        self.paned.add(sidebar_outer, minsize=160)

        # ── Scrollable canvas for sidebar
        sidebar_canvas = tk.Canvas(sidebar_outer, bg=COLORS["sidebar"],
                                   highlightthickness=0, bd=0)
        sidebar_scroll = ttk.Scrollbar(sidebar_outer, orient="vertical",
                                        command=sidebar_canvas.yview)
        sidebar_canvas.configure(yscrollcommand=sidebar_scroll.set)
        sidebar_scroll.pack(side="right", fill="y")
        sidebar_canvas.pack(side="left", fill="both", expand=True)

        # Inner frame that holds all sidebar content
        self.sidebar = tk.Frame(sidebar_canvas, bg=COLORS["sidebar"])
        win_id = sidebar_canvas.create_window((0, 0), window=self.sidebar, anchor="nw")

        def _on_configure(e):
            sidebar_canvas.configure(scrollregion=sidebar_canvas.bbox("all"))
            sidebar_canvas.itemconfig(win_id, width=sidebar_canvas.winfo_width())
        self.sidebar.bind("<Configure>", _on_configure)

        def _on_canvas_resize(e):
            sidebar_canvas.itemconfig(win_id, width=e.width)
        sidebar_canvas.bind("<Configure>", _on_canvas_resize)

        def _on_mousewheel(e):
            sidebar_canvas.yview_scroll(int(-1*(e.delta/120)), "units")
        sidebar_canvas.bind("<MouseWheel>", _on_mousewheel)
        self.sidebar.bind("<MouseWheel>", _on_mousewheel)

        # ── Logo centered
        logo_small = get_logo("small")
        if logo_small:
            lbl = tk.Label(self.sidebar, image=logo_small, bg=COLORS["sidebar"])
            lbl.image = logo_small
            lbl.pack(pady=(18, 8), anchor="center")
        else:
            tk.Label(self.sidebar, text="🚗", bg=COLORS["sidebar"],
                     fg="#ffffff", font=("Segoe UI", 36)).pack(pady=(18, 8))

        # ── User badge
        role_name = GROUP_NAMES.get(self.group_id, "Unknown")
        user_badge = tk.Frame(self.sidebar, bg="#2e5fc7", padx=10, pady=6)
        user_badge.pack(fill="x", padx=12, pady=(0, 8))
        tk.Label(user_badge, text=f"👤  {self.username}", bg="#2e5fc7",
                 fg="#ffffff", font=("Segoe UI", 9, "bold"),
                 anchor="w").pack(fill="x")
        tk.Label(user_badge, text=role_name, bg="#2e5fc7",
                 fg=COLORS["sidebar_sub"], font=("Segoe UI", 8),
                 anchor="w").pack(fill="x")

        ttk.Separator(self.sidebar).pack(fill="x", padx=12, pady=4)

        # ── Nav buttons — only allowed pages
        self.nav_buttons = {}
        all_pages = ["Dashboard"] + TABLES + ["Functions", "Roles & Permissions"]
        pages = [p for p in all_pages if p in self.allowed_pages]

        for page in pages:
            label = TABLE_DISPLAY.get(page, page)
            icon  = ICONS.get(page, "•")
            btn = tk.Button(self.sidebar, text=f"  {icon}  {label}", anchor="w",
                            bg=COLORS["sidebar"], fg=COLORS["sidebar_text"],
                            font=("Segoe UI", 10), relief="flat", padx=12, pady=7,
                            activebackground="#2e5fc7",
                            command=lambda p=page: self.navigate(p))
            btn.pack(fill="x", padx=8, pady=1)
            self.nav_buttons[page] = btn
            # Bind mousewheel on each button too
            btn.bind("<MouseWheel>", _on_mousewheel)

        ttk.Separator(self.sidebar).pack(fill="x", padx=12, pady=10)
        settings_btn = tk.Button(self.sidebar, text="  ⚙  Settings", anchor="w",
                  bg=COLORS["sidebar"], fg=COLORS["sidebar_sub"],
                  font=("Segoe UI", 10), relief="flat", padx=12, pady=7,
                  command=lambda: SettingsDialog(self))
        settings_btn.pack(fill="x", padx=8)
        settings_btn.bind("<MouseWheel>", _on_mousewheel)

        logout_btn = tk.Button(self.sidebar, text="  🚪  Logout", anchor="w",
                  bg=COLORS["sidebar"], fg="#f38ba8",
                  font=("Segoe UI", 10), relief="flat", padx=12, pady=7,
                  command=self.logout)
        logout_btn.pack(fill="x", padx=8, pady=(2, 16))
        logout_btn.bind("<MouseWheel>", _on_mousewheel)

        # ── Content panel
        self.content = tk.Frame(self.paned, bg=COLORS["bg"])
        self.paned.add(self.content, minsize=600)

        # Set sidebar to 215px after window renders
        self.after(100, lambda: self.paned.sash_place(0, 215, 0))
        self.navigate("Dashboard")

    def logout(self):
        CURRENT_USER["user_id"]  = None
        CURRENT_USER["username"] = None
        CURRENT_USER["group_id"] = None
        self.destroy()
        main()

    def navigate(self, page):
        for p, btn in self.nav_buttons.items():
            btn.config(bg="#ffffff" if p == page else COLORS["sidebar"],
                       fg=COLORS["accent"] if p == page else COLORS["sidebar_text"])
        for w in self.content.winfo_children():
            w.destroy()
        self.search_var = tk.StringVar()

        if page == "Dashboard":
            self._build_dashboard()
        elif page == "Functions":
            self._build_functions_view()
        elif page == "Roles & Permissions":
            self._build_roles_view()
        else:
            self._build_table_view(page)


    #  DASHBOARD
    def _build_dashboard(self):
        frame = tk.Frame(self.content, bg=COLORS["bg"])
        frame.pack(fill="both", expand=True, padx=24, pady=24)

        tk.Label(frame, text="📊  Dashboard", bg=COLORS["bg"], fg=COLORS["accent"],
                 font=("Segoe UI", 18, "bold")).pack(anchor="w")
        tk.Label(frame, text="Live overview of all tables in your Car Rental database",
                 bg=COLORS["bg"], fg=COLORS["subtext"], font=("Segoe UI", 10)).pack(anchor="w", pady=(2, 14))

        cards_frame  = tk.Frame(frame, bg=COLORS["bg"])
        cards_frame.pack(fill="x")
        status_label = tk.Label(frame, text="", bg=COLORS["bg"],
                                fg=COLORS["subtext"], font=("Segoe UI", 10))
        status_label.pack(anchor="w", pady=8)

        def load_stats():
            if not SUPABASE_URL or not SUPABASE_KEY:
                status_label.config(text="⚠  Configure Supabase credentials in Settings.",
                                    fg=COLORS["warning"])
                return
            try:
                stats = db.get_stats()
                status_label.config(
                    text=f"✓  Connected  •  Refreshed {datetime.now().strftime('%H:%M:%S')}",
                    fg=COLORS["success"])
                for w in cards_frame.winfo_children():
                    w.destroy()
                colors_cycle = ["#1a4fba", "#2e7dd1", "#1e9e6b",
                                "#d48c00", "#d63b3b", "#2e7dd1", "#1a4fba", "#1e9e6b"]
                for i, (table, count) in enumerate(stats.items()):
                    card = tk.Frame(cards_frame, bg=COLORS["card"], padx=16, pady=14)
                    card.grid(row=i // 4, column=i % 4, padx=8, pady=8, sticky="nsew")
                    cards_frame.grid_columnconfigure(i % 4, weight=1)
                    tk.Label(card, text=ICONS.get(table, "•"), bg=COLORS["card"],
                             font=("Segoe UI", 20)).pack()
                    tk.Label(card, text=str(count), bg=COLORS["card"],
                             fg=colors_cycle[i % len(colors_cycle)],
                             font=("Segoe UI", 22, "bold")).pack()
                    tk.Label(card, text=TABLE_DISPLAY.get(table, table), bg=COLORS["card"],
                             fg=COLORS["subtext"], font=("Segoe UI", 9)).pack()
                    card.bind("<Button-1>", lambda e, t=table: self.navigate(t))
            except Exception as ex:
                status_label.config(text=f"✗  {ex}", fg=COLORS["error"])

        tk.Button(frame, text="🔄  Refresh", bg=COLORS["card"], fg=COLORS["text"],
                  font=("Segoe UI", 10), relief="flat", padx=14, pady=5,
                  command=load_stats).pack(anchor="w", pady=(0, 6))
        load_stats()

    # ─────────────────────────────────────────
    #  TABLE VIEW
    # ─────────────────────────────────────────
    def _build_table_view(self, table):
        cols = TABLE_COLUMNS[table]
        pk   = TABLE_PK[table]

        frame = tk.Frame(self.content, bg=COLORS["bg"])
        frame.pack(fill="both", expand=True, padx=24, pady=24)

        # Header
        hdr = tk.Frame(frame, bg=COLORS["bg"])
        hdr.pack(fill="x", pady=(0, 10))
        tk.Label(hdr, text=f"{ICONS.get(table,'•')}  {TABLE_DISPLAY[table]}",
                 bg=COLORS["bg"], fg=COLORS["accent"],
                 font=("Segoe UI", 18, "bold")).pack(side="left")

        bf = tk.Frame(hdr, bg=COLORS["bg"])
        bf.pack(side="right")

        def sbtn(txt, color, cmd):
            is_neutral = color == COLORS["hover"]
            tk.Button(bf, text=txt, bg=color,
                      fg=COLORS["bg"] if not is_neutral else COLORS["text"],
                      font=("Segoe UI", 10, "bold"), relief="flat",
                      padx=12, pady=5, command=cmd).pack(side="left", padx=3)

        can_write = table in self.write_tables
        if can_write:
            sbtn("＋  Insert",   COLORS["success"], lambda: self.insert_record(table, cols, pk, tree))
            sbtn("✏  Edit",     COLORS["accent2"], lambda: self.edit_record(table, cols, pk, tree))
            sbtn("🗑  Delete",   COLORS["error"],   lambda: self.delete_record(table, pk, tree))
        sbtn("🔄  Refresh",  COLORS["hover"],   lambda: self.load_table(table, tree))
        if not can_write:
            tk.Label(bf, text="👁  View only", bg=COLORS["bg"],
                     fg=COLORS["subtext"], font=("Segoe UI", 9, "italic")).pack(side="left", padx=8)

        # Search
        sf = tk.Frame(frame, bg=COLORS["bg"])
        sf.pack(fill="x", pady=(0, 8))
        tk.Label(sf, text="🔍", bg=COLORS["bg"], fg=COLORS["subtext"]).pack(side="left")
        tk.Entry(sf, textvariable=self.search_var, bg=COLORS["hover"], fg=COLORS["text"],
                 insertbackground=COLORS["text"], font=("Segoe UI", 10),
                 relief="flat", width=36).pack(side="left", padx=8, ipady=4)
        tk.Label(sf, text="Filter all columns", bg=COLORS["bg"],
                 fg=COLORS["subtext"], font=("Segoe UI", 9)).pack(side="left")

        # Treeview
        tf = tk.Frame(frame, bg=COLORS["bg"])
        tf.pack(fill="both", expand=True)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("T.Treeview", background=COLORS["card"], foreground=COLORS["text"],
                        fieldbackground=COLORS["card"], rowheight=28, font=("Segoe UI", 10))
        style.configure("T.Treeview.Heading", background=COLORS["accent"],
                        foreground="#ffffff", font=("Segoe UI", 10, "bold"), relief="flat")
        style.map("T.Treeview", background=[("selected", COLORS["hover"])])

        tree = ttk.Treeview(tf, columns=cols, show="headings",
                            style="T.Treeview", selectmode="browse")
        for col in cols:
            tree.heading(col, text=col.replace("_", " ").title())
            tree.column(col, width=max(110, len(col) * 13), anchor="center")

        vsb = ttk.Scrollbar(tf, orient="vertical",   command=tree.yview)
        hsb = ttk.Scrollbar(tf, orient="horizontal", command=tree.xview)
        tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")
        tf.grid_rowconfigure(0, weight=1)
        tf.grid_columnconfigure(0, weight=1)

        def filter_rows(*_):
            q = self.search_var.get().lower()
            tree.delete(*tree.get_children())
            for row in self._all_rows:
                if not q or any(q in str(v).lower() for v in row):
                    tree.insert("", "end", values=row)

        self.search_var.trace_add("write", filter_rows)

        self.status_var = tk.StringVar(value="Loading...")
        tk.Label(frame, textvariable=self.status_var, bg=COLORS["bg"],
                 fg=COLORS["subtext"], font=("Segoe UI", 9)).pack(anchor="w", pady=(5, 0))

        self.load_table(table, tree)

    def load_table(self, table, tree):
        if not SUPABASE_URL or not SUPABASE_KEY:
            self.status_var.set("⚠  Configure Supabase credentials in Settings.")
            return
        try:
            data = db.get_all(table)
            cols = TABLE_COLUMNS[table]
            tree.delete(*tree.get_children())
            self._all_rows = []
            for record in data:
                row = tuple(record.get(c, "") for c in cols)
                self._all_rows.append(row)
                tree.insert("", "end", values=row)
            self.status_var.set(
                f"✓  {len(data)} record(s) in {TABLE_DISPLAY[table]}  •  {datetime.now().strftime('%H:%M:%S')}")
        except Exception as ex:
            self.status_var.set(f"✗  {ex}")
            messagebox.showerror("Error", str(ex))

    def insert_record(self, table, cols, pk, tree):
        form = RecordForm(self, table, cols)
        if form.result:
            # Exclude PK — it's SERIAL/auto-generated in Supabase
            data = {k: v for k, v in form.result.items() if k != pk and v is not None}
            data = coerce_types(table, data)
            try:
                db.insert(table, data)
                self.load_table(table, tree)
                self.status_var.set(f"✓  Record inserted into {TABLE_DISPLAY[table]}")
            except requests.exceptions.HTTPError as ex:
                # Show full Supabase error details
                try:
                    detail = ex.response.json()
                    msg = detail.get("message", detail.get("hint", str(detail)))
                except:
                    msg = str(ex)
                messagebox.showerror("Insert Error", f"Supabase error:\n\n{msg}\n\nData sent:\n{data}")
            except Exception as ex:
                messagebox.showerror("Insert Error", str(ex))

    def edit_record(self, table, cols, pk, tree):
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a record to edit.")
            return
        values   = tree.item(selected[0])["values"]
        existing = dict(zip(cols, values))
        pk_val   = existing[pk]

        form = RecordForm(self, table, cols, existing=existing)
        if form.result:
            data = {k: v for k, v in form.result.items() if k != pk}
            data = coerce_types(table, data)
            try:
                db.update(table, pk, pk_val, data)
                self.load_table(table, tree)
                self.status_var.set(f"✓  Record {pk_val} updated in {TABLE_DISPLAY[table]}")
            except Exception as ex:
                messagebox.showerror("Update Error", str(ex))

    def delete_record(self, table, pk, tree):
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a record to delete.")
            return
        values = tree.item(selected[0])["values"]
        pk_val = dict(zip(TABLE_COLUMNS[table], values))[pk]

        if messagebox.askyesno("Confirm Delete",
                               f"Delete record where {pk} = {pk_val}?\nThis cannot be undone."):
            try:
                db.delete(table, pk, pk_val)
                self.load_table(table, tree)
                self.status_var.set(f"✓  Record {pk_val} deleted from {TABLE_DISPLAY[table]}")
            except Exception as ex:
                messagebox.showerror("Delete Error", str(ex))


    #  FUNCTIONS VIEW
    def _build_functions_view(self):
        frame = tk.Frame(self.content, bg=COLORS["bg"])
        frame.pack(fill="both", expand=True, padx=24, pady=24)

        tk.Label(frame, text="⚙  Database Functions & Procedures",
                 bg=COLORS["bg"], fg=COLORS["accent"],
                 font=("Segoe UI", 18, "bold")).pack(anchor="w")
        tk.Label(frame, text="Call stored functions and procedures from your Supabase database",
                 bg=COLORS["bg"], fg=COLORS["subtext"], font=("Segoe UI", 10)).pack(anchor="w", pady=(2, 16))

        result_var   = tk.StringVar(value="")
        result_label = tk.Label(frame, textvariable=result_var, bg=COLORS["bg"],
                                fg=COLORS["success"], font=("Segoe UI", 10, "bold"))

        def show_result(text, color=COLORS["success"]):
            result_var.set(text)
            result_label.config(fg=color)

        def func_card(title, description, color):
            card = tk.Frame(frame, bg=COLORS["card"], padx=16, pady=14)
            card.pack(fill="x", pady=6)
            tk.Label(card, text=title, bg=COLORS["card"], fg=color,
                     font=("Segoe UI", 12, "bold")).grid(row=0, column=0, columnspan=6, sticky="w", pady=(0, 4))
            tk.Label(card, text=description, bg=COLORS["card"], fg=COLORS["subtext"],
                     font=("Segoe UI", 9)).grid(row=1, column=0, columnspan=6, sticky="w", pady=(0, 10))
            return card

        def field(card, row, col, label, default, width=14):
            tk.Label(card, text=label + ":", bg=COLORS["card"], fg=COLORS["subtext"],
                     font=("Segoe UI", 10)).grid(row=row, column=col*2, padx=(0, 4), sticky="w")
            e = tk.Entry(card, bg=COLORS["bg"], fg=COLORS["text"],
                         insertbackground=COLORS["text"], font=("Segoe UI", 10),
                         relief="flat", width=width)
            e.insert(0, default)
            e.grid(row=row, column=col*2+1, padx=(0, 12), pady=2)
            return e

        def run_btn(card, row, color, cmd):
            tk.Button(card, text="▶  Run", bg=color, fg=COLORS["bg"],
                      font=("Segoe UI", 10, "bold"), relief="flat", padx=14, pady=4,
                      command=cmd).grid(row=row, column=0, pady=(10, 0), sticky="w")

        # ── 1. CalculateRentalDays
        c1 = func_card("📅  CalculateRentalDays", "Returns the number of days between two dates.", COLORS["accent2"])
        e_start = field(c1, 2, 0, "Start Date (YYYY-MM-DD)", "2025-05-05", 16)
        e_end   = field(c1, 2, 1, "End Date (YYYY-MM-DD)",   "2025-05-10", 16)
        def call_rental_days():
            try:
                res = db.call_function("calculaterentaldays",
                                       {"start_date": e_start.get(), "end_date": e_end.get()})
                show_result(f"✓  CalculateRentalDays  →  {res} day(s)")
            except Exception as ex:
                show_result(f"✗  {ex}", COLORS["error"])
        run_btn(c1, 3, COLORS["accent2"], call_rental_days)

        # ── 2. GetCustomerFullName
        c2 = func_card("👤  GetCustomerFullName", "Returns the full name of a customer by their ID.", COLORS["accent2"])
        e_cid = field(c2, 2, 0, "Customer ID", "7542")
        def call_fullname():
            try:
                res = db.call_function("getcustomerfullname", {"p_customer_id": int(e_cid.get())})
                show_result(f"✓  GetCustomerFullName  →  {res}")
            except Exception as ex:
                show_result(f"✗  {ex}", COLORS["error"])
        run_btn(c2, 3, COLORS["accent2"], call_fullname)

        # ── 3. UpdateCarStatus
        c3 = func_card("🚘  UpdateCarStatus", "Updates the status of a car by its ID.", COLORS["warning"])
        e_carid = field(c3, 2, 0, "Car ID", "3921")
        tk.Label(c3, text="New Status:", bg=COLORS["card"], fg=COLORS["subtext"],
                 font=("Segoe UI", 10)).grid(row=2, column=2, padx=(0, 4), sticky="w")
        status_var2 = tk.StringVar(value="Maintenance")
        ttk.Combobox(c3, textvariable=status_var2,
                     values=["Available", "Rented", "Maintenance"],
                     state="readonly", width=16,
                     font=("Segoe UI", 10)).grid(row=2, column=3, padx=(0, 12))
        def call_update_status():
            try:
                db.call_function("updatecarstatus",
                                 {"p_car_id": int(e_carid.get()), "p_status": status_var2.get()})
                show_result(f"✓  UpdateCarStatus  →  Car {e_carid.get()} set to '{status_var2.get()}'")
            except Exception as ex:
                show_result(f"✗  {ex}", COLORS["error"])
        run_btn(c3, 3, COLORS["warning"], call_update_status)

        # ── 4. CreateBookingFast
        c4 = func_card("📋  CreateBookingFast", "Quickly insert a new booking via stored procedure.", COLORS["success"])
        fields_data = [("Customer ID", "1"), ("Car ID", "5"), ("Staff ID", "2"),
                       ("Start Date",  "2025-05-05"), ("End Date", "2025-05-10"), ("Total Amount", "800")]
        cbf_entries = []
        for i, (lbl, default) in enumerate(fields_data):
            e = field(c4, 2 + (i // 3), i % 3, lbl, default)
            cbf_entries.append(e)
        def call_create_booking():
            try:
                v = [e.get() for e in cbf_entries]
                db.call_function("createbookingfast", {
                    "p_customer_id":  int(v[0]), "p_car_id":       int(v[1]),
                    "p_staff_id":     int(v[2]), "p_start_date":   v[3],
                    "p_end_date":     v[4],      "p_total_amount": int(v[5]),
                })
                show_result("✓  CreateBookingFast  →  Booking created successfully")
            except Exception as ex:
                show_result(f"✗  {ex}", COLORS["error"])
        run_btn(c4, 4, COLORS["success"], call_create_booking)

        result_label.pack(anchor="w", pady=(10, 0))


    #  ROLES & PERMISSIONS VIEW
    def _build_roles_view(self):
        frame = tk.Frame(self.content, bg=COLORS["bg"])
        frame.pack(fill="both", expand=True, padx=24, pady=24)

        tk.Label(frame, text="🔐  Roles & Permissions", bg=COLORS["bg"], fg=COLORS["accent"],
                 font=("Segoe UI", 18, "bold")).pack(anchor="w")
        tk.Label(frame, text="Defined roles and their granted permissions per table",
                 bg=COLORS["bg"], fg=COLORS["subtext"], font=("Segoe UI", 10)).pack(anchor="w", pady=(2, 16))

        role_colors = {
            "administrator":   COLORS["error"],
            "employee":        COLORS["accent2"],
            "customer":        COLORS["success"],
            "technical_staff": COLORS["warning"],
        }
        perm_colors = {
            "SELECT": "#89dceb", "INSERT": "#a6e3a1",
            "UPDATE": "#f9e2af", "DELETE": "#f38ba8",
        }

        canvas      = tk.Canvas(frame, bg=COLORS["bg"], highlightthickness=0)
        scrollbar   = ttk.Scrollbar(frame, orient="vertical", command=canvas.yview)
        scroll_frame = tk.Frame(canvas, bg=COLORS["bg"])
        scroll_frame.bind("<Configure>",
                          lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        for role in ROLES:
            perms = ROLE_PERMISSIONS.get(role, {})
            color = role_colors.get(role, COLORS["accent"])
            card  = tk.Frame(scroll_frame, bg=COLORS["card"], padx=16, pady=14)
            card.pack(fill="x", pady=8, padx=4)

            hdr = tk.Frame(card, bg=COLORS["card"])
            hdr.pack(fill="x", pady=(0, 10))
            tk.Label(hdr, text=f"● {role.replace('_', ' ').title()}",
                     bg=COLORS["card"], fg=color,
                     font=("Segoe UI", 13, "bold")).pack(side="left")
            tk.Label(hdr, text=f"{len(perms)} table(s) accessible",
                     bg=COLORS["card"], fg=COLORS["subtext"],
                     font=("Segoe UI", 9)).pack(side="right")
            ttk.Separator(card).pack(fill="x", pady=(0, 10))

            if not perms:
                tk.Label(card, text="No permissions defined.", bg=COLORS["card"],
                         fg=COLORS["subtext"], font=("Segoe UI", 10, "italic")).pack(anchor="w")
                continue

            grid = tk.Frame(card, bg=COLORS["card"])
            grid.pack(fill="x")
            tk.Label(grid, text="Table", bg=COLORS["card"], fg=COLORS["subtext"],
                     font=("Segoe UI", 9, "bold"), width=16,
                     anchor="w").grid(row=0, column=0, padx=4, pady=2)
            for ci, p in enumerate(["SELECT", "INSERT", "UPDATE", "DELETE"]):
                tk.Label(grid, text=p, bg=COLORS["card"], fg=perm_colors[p],
                         font=("Segoe UI", 9, "bold"), width=8,
                         anchor="center").grid(row=0, column=ci+1, padx=4, pady=2)
            for ri, (tbl, grants) in enumerate(perms.items(), start=1):
                bg_row = COLORS["card"] if ri % 2 == 0 else COLORS["hover"]
                tk.Label(grid, text=tbl, bg=bg_row, fg=COLORS["text"],
                         font=("Segoe UI", 10), width=16, anchor="w",
                         padx=6).grid(row=ri, column=0, padx=4, pady=1, sticky="ew")
                for ci, p in enumerate(["SELECT", "INSERT", "UPDATE", "DELETE"]):
                    has = p in grants
                    tk.Label(grid, text="✓" if has else "—", bg=bg_row,
                             fg=perm_colors[p] if has else COLORS["border"],
                             font=("Segoe UI", 11, "bold" if has else "normal"),
                             width=8, anchor="center").grid(row=ri, column=ci+1, padx=4, pady=1)

        legend = tk.Frame(scroll_frame, bg=COLORS["bg"])
        legend.pack(fill="x", pady=(12, 0), padx=4)
        tk.Label(legend, text="Legend:", bg=COLORS["bg"], fg=COLORS["subtext"],
                 font=("Segoe UI", 9, "bold")).pack(side="left", padx=(0, 12))
        for p, col in perm_colors.items():
            tk.Label(legend, text=f"✓ {p}", bg=COLORS["bg"],
                     fg=col, font=("Segoe UI", 9)).pack(side="left", padx=8)



#  ENTRY POINT
def main():
    # Show login window first
    login = LoginWindow()
    login.mainloop()

    # Only launch main app if login was successful
    if login.logged_in and CURRENT_USER["group_id"] is not None:
        app = CarRentalApp()
        app.mainloop()

if __name__ == "__main__":
    main()

