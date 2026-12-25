import glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.path.join(ROOT, 'work')
def zip_path():
    z = glob.glob(os.path.join(ROOT, 'Uchuu Kaizoku Captain Harlock*.zip')); assert len(z) == 1, z
    return z[0]
