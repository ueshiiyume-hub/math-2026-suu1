"""目を 閉じる 時間の 声（mp3）を 作る。 要るもの: pip install pyopenjtalk、ffmpeg
   python make_voice.py   → audio/<名前>.mp3（index.html の VOICE と 名前を そろえる）"""
import os, re, subprocess
import numpy as np
import pyopenjtalk

LINES = {
    'close':          '全員、目を閉じて、顔をふせてください。',
    'sab_open':       '工作員は、目を開けて、仲間の工作員を、確認してください。',
    'sab_open_boss':  '工作員と、工作員長は、目を開けて、仲間を、確認してください。',
    'sab_close':      '工作員は、目を閉じてください。',
    'sab_close_boss': '工作員と、工作員長は、目を閉じてください。',
    'analyst_open':   '解析官だけ、目を開けて、画面を見てください。',
    'analyst_close':  '解析官は、目を閉じてください。',
    'radio_open':     '通信士だけ、目を開けて、画面を見てください。',
    'radio_close':    '通信士は、目を閉じてください。',
    'all_open':       '全員、目を開けてください。',
}
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audio')

for k, t in LINES.items():
    x, sr = pyopenjtalk.tts(t, speed=0.92)
    x = np.concatenate([np.zeros(int(sr * 0.25)), x, np.zeros(int(sr * 0.3))])
    pcm = np.clip(x, -32768, 32767).astype('<i2').tobytes()
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 's16le', '-ar', str(sr), '-ac', '1', '-i', '-',
                    '-ar', '24000', '-b:a', '48k', os.path.join(D, k + '.mp3')], input=pcm, check=True)
    print(k, pyopenjtalk.g2p(t, kana=True))
