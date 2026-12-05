import json, subprocess

def run(*args):
    return subprocess.run(['findmnt',*args],capture_output=True,text=True)

assert run('--target','/proc','--noheadings','--output','TARGET,SOURCE,FSTYPE').stdout.split()==['/proc','proc','proc']
r=run('--target','/proc/self/status','--output','TARGET,FSTYPE','--json')
assert r.returncode==0 and json.loads(r.stdout)['filesystems']==[{'target':'/proc','fstype':'proc'}]
r=run('--mountpoint','/proc','--noheadings','--output','FSTYPE')
assert r.returncode==0 and r.stdout.strip()=='proc'
r=run('--mountpoint','/proc/self/status','--noheadings','--output','FSTYPE')
assert r.returncode==1 and not r.stdout.strip()
r=run('--types','proc','--list','--noheadings','--output','FSTYPE')
assert r.returncode==0 and set(r.stdout.split())=={'proc'}
print('5/5 native assertions passed')
