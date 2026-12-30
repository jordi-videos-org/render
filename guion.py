"""tiempos en pulsos (130,096 ppm) de los 3 vídeos; sin Blender"""
BE=60/130.096;T=lambda q:q*BE;FIN=50;N=round(T(FIN)*30)
V={
 'liberia':dict(A='us',B='so',R='lr',G=['gb','ca'],Q=['my','cl'],t='USA + SOMALIA = ?',pared='#bfe8df',maq='#7a4be0',maq2='#4e2aa6',
   col=['#bd3d44','#ffffff','#24407f','#40a6ff','#ffffff','#bd3d44','#40a6ff'],
   c=[(0,'If you put *USA*'),(3,'and *SOMALIA*'),(6,'in a blender…'),(7.5,'which flag comes out?'),(10,'UK says: *Malaysia!*'),(13,'Canada says: *Chile!*'),(15,'What do *YOU* say? Pause!'),(22.5,'*11 stripes* from the USA'),(26.5,'its *blue* square'),(28.5,'and *1 star* from Somalia'),(31,'Is it the *USA*?'),(33.5,'Nope! Only *1 star*'),(36,"It's *LIBERIA*!"),(38.5,'Founded by *free*|*Black Americans*'),(42,'Its capital is *MONRO*VIA|after President *MONROE*'),(47,'What do we *mix* next?')]),
 'palau':dict(A='jp',B='se',R='pw',G=['de','kr'],Q=['ua','kz'],t='JAPAN + SWEDEN = ?',pared='#ffd9c7',maq='#17a398',maq2='#0c6f68',
   col=['#ffffff','#d30000','#ffffff','#1f6fb5','#fecc00','#1f6fb5','#ffffff'],
   c=[(0,'If you put *JAPAN*'),(3,'and *SWEDEN*'),(6,'in a blender…'),(7.5,'which flag comes out?'),(10,'Germany says: *Ukraine!*'),(13,'Korea: *Kazakhstan!*'),(15,'What do *YOU* say? Pause!'),(22.5,"Sweden's *blue*"),(25,"+ Japan's white = *light blue*"),(28.5,"Japan's *circle*"),(31,"in Sweden's *yellow*"),(33.5,'and a bit to the *left*…'),(36,"It's *PALAU*!"),(38.5,"That circle isn't the Sun:|it's the *FULL MOON*!"),(42,'And Japan ruled it for|*30 years* (1914-1944)'),(47,'What do we *mix* next?')]),
 'ivory':dict(A='it',B='in',R='ci',G=['es','pk'],Q=['hu','ne'],t='ITALY + INDIA = ?',pared='#cfe3ff',maq='#ff8a1f',maq2='#c65a06',
   col=['#0f9a50','#ffffff','#ce2b37','#ff9933','#ffffff','#128807','#ff9933'],
   c=[(0,'If you put *ITALY*'),(3,'and *INDIA*'),(6,'in a blender…'),(7.5,'which flag comes out?'),(10,'Spain says: *Hungary!*'),(13,'Pakistan says: *Niger!*'),(15,'What do *YOU* say? Pause!'),(22.5,"Italy's *green*"),(26,'*white* from both'),(28.5,"and India's *orange*"),(31,'Is it *IRELAND*?'),(33.5,'Wait… it *flipped*!'),(36,"It's *IVORY COAST*!"),(38.5,'2018: an Ivorian wins gold…|*but has no flag!*'),(42,'She borrows an *Irish* one…|its back is *hers*!'),(47,'What do we *mix* next?')])}
C1,C2=22.5,38.5
