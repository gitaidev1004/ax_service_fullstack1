import sys
import platform

print("파이썬 버전:", sys.version.split()[0])
print("실행 파일 위치:", sys.executable)
print("운영체제:", platform.system(), platform.release())
print("설치 비트:", platform.architecture()[0])
