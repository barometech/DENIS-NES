"""Location 1, shooter: the battle track, note for note."""
import song as A
from ost import Song
S=Song('s01_shooter',[(l,li,('ECHO',3) if h=='ECHO' else h,hi,b,d) for l,li,h,hi,b,d in A.S],title='Локация 1, шутер'); S.parts=A.PARTS
