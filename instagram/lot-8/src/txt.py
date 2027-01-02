CAS='Gardien de la paix : cas pratique, 2 heures'
COP='Inspecteur des douanes : note de synthèse, 4 heures'
NC='Question de niveau concours'
q=lambda h,im=None,s='':('q '+s,h,im)
r=lambda big,h,s='':('r '+s,f'<b class=big>{big}</b><p>{h}</p>',None)
s=lambda n,h:('s',f'<i class=n>{n}</i><p>{h}</p>',None)
d=lambda h,a='nb':('j',f'<p>{h}</p>',a)
f=lambda h,im=None:('f',f'<p>{h}</p><em>Inscription gratuite</em>',im)
VID={
'tun':('q',NC,[q('Un train de 200&nbsp;m roule à 72&nbsp;km/h.<br><b>Combien de temps pour traverser un tunnel de 400&nbsp;m&nbsp;?</b>','tun','m'),r('30&nbsp;s','Trente secondes&nbsp;! Il parcourt 600&nbsp;m, à 20&nbsp;m par seconde.'),d('Sauf s’il attend sa correspondance.','na')]),
'moi':('q',NC,[q('<b>Combien de temps le Conseil constitutionnel a-t-il pour se prononcer sur une loi&nbsp;?</b>','moi','m'),r('Un mois','Ou huit jours, si le Gouvernement demande l’urgence. C’est l’article&nbsp;61.','m'),d('Pour ma demande de chaise, j’en suis à trois ans.','nc')]),
'rdu':('q',NC,[q('Elles se sont<br><b>rendu(es) compte</b><small>«&nbsp;Rendu&nbsp;» : avec ou sans accord&nbsp;?</small>',None,'xl'),r('rendu','Sans accord&nbsp;! Dans «&nbsp;se rendre compte&nbsp;», «&nbsp;rendu&nbsp;» ne change jamais.'),d('Je m’en suis rendu compte après la pause.','na')]),
'poi':('q',NC,[q('Huit agents se serrent tous la main, une seule fois.<br><b>Combien de poignées de main&nbsp;?</b>','poi','m'),r('28','Huit fois sept, divisé par deux : chaque poignée compte pour deux personnes.'),d('Et vingt-neuf, avec la machine à café.','nc')]),
'vac':('q',NC,[q('Le président de la République démissionne.<br><b>Qui assure l’intérim&nbsp;?</b>','vac','m'),r('Le président<br>du Sénat','C’est l’article&nbsp;7 de la Constitution.','w'),d('Moi, quand je pars en pause, c’est la plante verte.','na')]),
'cas':('c',CAS,[q('<b>Faut-il un plan en deux parties&nbsp;?</b><small>Gardien de la paix, cas pratique, 2&nbsp;heures.</small>','pol'),s('Non','Ce n’est pas demandé. On répond à chaque question, avec des arguments.'),s('15 pages','au maximum : appuyez-vous sur les documents du dossier.'),s('Concret','Proposez : qui fait quoi, et dans quel ordre.'),d('Mon plan à moi : arriver, café, repartir.'),f('Enregistrez cette vidéo pour le 9&nbsp;mars.')]),
'cop':('c',COP,[q('<b>Comment prendre des notes sans recopier&nbsp;?</b><small>Inspecteur des douanes, note de synthèse, 4&nbsp;heures.</small>','per'),s('L’idée','En cinq à dix mots, avec vos mots à vous.'),s('Le chiffre','Le chiffre exact, puis le numéro du document.'),s('Même ligne','La même idée revient ailleurs&nbsp;? Ajoutez juste l’autre numéro.'),d('Moi, je répète tout. Je suis un tampon.'),f('Envoyez cette vidéo à quelqu’un qui passe les écrits lundi.')]),
}
