import subprocess, sys
from pathlib import Path

def render_intro(output):
    filters = [
        'drawbox=x=0:y=0:w=iw:h=20:color=0xF2C34E:t=fill',
        'drawbox=x=0:y=ih-20:w=iw:h=20:color=0xE55868:t=fill',
        'drawbox=x=110:y=140:w=1700:h=800:color=0x20203D:t=fill',
        'drawbox=x=110:y=140:w=1700:h=800:color=0x7566A8:t=3',
    ]
    def line(text,y,size,color,bold=False):
        font='DejaVu Sans:style=Bold' if bold else 'DejaVu Sans'
        filters.append("drawtext=font='"+font.replace(':',r'\:')+"':text='"+text+"':fontsize="+str(size)+":fontcolor="+color+":x=(w-tw)/2:y="+str(y))
    line('DIGITAL CIRCUS  /  SIDESHOW',200,37,'0xF2C34E',True)
    line('REACTION MASHUP',280,96,'white',True)
    line('EPISODE 01  |  THE TRAIN ONE',400,46,'0xC9BDF0',True)
    line('COPYRIGHT NOTICE',558,36,'0xF2C34E',True)
    line('Original footage and reactions belong to their respective creators.',620,36,'white')
    line('This compilation is intended for commentary and entertainment.',680,36,'white')
    line('Support the original creators. Credits are in the description.',740,36,'0xC9BDF0')
    filters.extend(['fade=t=in:st=0:d=0.25','fade=t=out:st=4.65:d=0.35'])
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','lavfi','-i','color=c=0x111126:s=1920x1080:r=30:d=5','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-vf',','.join(filters),'-t','5','-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',str(output)],check=True)

if __name__=='__main__':
    render_intro(Path(sys.argv[1] if len(sys.argv)>1 else 'sideshow-ep1-intro.mp4'))
