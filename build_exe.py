# -*- coding: utf-8 -*-
"""
بناء نسخة exe من «الباحث في القرآن الكريم» بالنقر على build_exe.bat.

لا يغيّر app.py: ينسخه إلى ملف مؤقت (_app_exe.py) بإعدادات نسخة المستخدمين
(IS_LOCAL = True لإظهار زر الإيقاف، SHOW_ADMIN_TAB = False لإخفاء أدوات الفحص)،
ثم يبني منه بـ PyInstaller، ويحذف الملف المؤقت.
الناتج: dist\\Quran_Search\\Quran_Search.exe (مع مجلد _internal بجانبه).
الاستعمال اليدوي: venv\\Scripts\\python.exe build_exe.py   (أو --dry لتوليد الملف المؤقت فقط)
"""
import os
import re
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)

NAME = 'Quran_Search'
ENTRY = '_app_exe.py'
DATA = ['templates', 'static', 'quran.db', 'MASAQ.db', 'balagha.db', 'quran_awzan.db']
SEP = ';' if os.name == 'nt' else ':'


def make_entry():
    src = open('app.py', encoding='utf-8').read()
    for var, val in (('IS_LOCAL', 'True'), ('SHOW_ADMIN_TAB', 'False')):
        src, n = re.subn(r'^%s\s*=\s*\w+' % var, '%s = %s' % (var, val), src, count=1, flags=re.M)
        if n != 1:
            sys.exit('خطأ: لم أجد السطر %s في app.py' % var)
    open(ENTRY, 'w', encoding='utf-8', newline='').write(src)


def main():
    missing = [d for d in DATA if not os.path.exists(d)]
    if missing:
        sys.exit('خطأ: ملفات ناقصة في مجلد المشروع: ' + '، '.join(missing))
    make_entry()
    if '--dry' in sys.argv:
        print('ولّدت', ENTRY, '(دون بناء)')
        return
    args = ['--name', NAME, '--noconsole', '--noconfirm', '--clean']
    if os.path.exists('icon.ico'):
        args += ['--icon', 'icon.ico']
    for d in DATA:
        args += ['--add-data', '%s%s%s' % (d, SEP, d if os.path.isdir(d) else '.')]
    args.append(ENTRY)
    print('بدء البناء... (قد يستغرق بضع دقائق)\n')
    try:
        import PyInstaller.__main__
        PyInstaller.__main__.run(args)
    finally:
        for f in (ENTRY, NAME + '.spec'):
            if os.path.exists(f):
                os.remove(f)
    exe = os.path.join(BASE, 'dist', NAME, NAME + '.exe')
    if os.path.exists(exe):
        print('\n✔ تم البناء:', exe)
        print('  (التبويب الإداري مخفي في هذه النسخة، وapp.py لم يتغيّر)')
        if os.name == 'nt':
            os.startfile(os.path.dirname(exe))
    else:
        sys.exit('\n✘ لم يُنشأ الملف التنفيذي. راجع الرسائل أعلاه.')


if __name__ == '__main__':
    main()
