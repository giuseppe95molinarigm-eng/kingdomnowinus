KW = {
 'en': [
  ("identity in christ who i am in christ new creation","Main theme of the book (ch. 3)"),
  ("walking in the power of the holy spirit daily","Walking in God's power"),
  ("spiritual warfare freedom from fear condemnation","Ch. 5 to 7"),
  ("renewing the mind christian spiritual growth","Ch. 4"),
  ("spiritual gifts prophecy and words of knowledge","Ch. 8 and 9"),
  ("divine healing kingdom of god supernatural power","Ch. 10"),
  ("discipleship book for new believers bible study","Who the book is for"),
 ],
 'es': [
  ("identidad en cristo quien soy nueva criatura","Main theme of the book (ch. 3)"),
  ("caminar en el poder del espiritu santo","Walking in God's power"),
  ("guerra espiritual libertad del miedo y condenacion","Ch. 5 to 7"),
  ("renovar la mente de cristo vida cristiana","Ch. 4"),
  ("dones espirituales profecia palabra de ciencia","Ch. 8 and 9"),
  ("sanidad divina reino de dios poder sobrenatural","Ch. 10"),
  ("libro cristiano en español crecimiento espiritual","Spanish-speaking readers"),
 ],
}
CATS = {
 'en': [
  ("Christian Books &amp; Bibles › Christian Living › Spiritual Growth","The closest match to what the book is about. This is where most readers of books like yours browse."),
  ("Christian Books &amp; Bibles › Christian Living › Spiritual Warfare","Fits chapters 5 to 7, on spiritual attacks and the flesh."),
  ("Christian Books &amp; Bibles › Theology › Pneumatology","This is the Holy Spirit category. It suits chapters 8 to 10 on gifts, prophecy and healing."),
 ],
 'alt_en': ["Christian Living › Personal Growth","Christian Living › Discipleship","Christian Living › Inspirational"],
}
CATS['es']=CATS['en']; CATS['alt_es']=CATS['alt_en']

DESC = {
'en': """<b>You were taken out of Adam and placed into Christ. Do you know what that means for your everyday life?</b>
<p>Many Christians love God but still feel stuck, dealing with the same fears, the same habits and the same unanswered questions year after year. In <i>The Kingdom Perspective</i>, Cameron Garner explains what really happened when you were born again, and what changes when you start looking at your life, your problems and the enemy from God's point of view.</p>
<p>The book is short, practical and full of Scripture. In it you will learn:</p>
<ul>
<li>who you are in Christ, and how to stop living under guilt, fear and condemnation</li>
<li>the difference between the carnal mind and the mind of Christ</li>
<li>how to deal with direct spiritual attacks and with the pull of the flesh</li>
<li>what the Bible says about what God is controlling, and the authority He has given you</li>
<li>how spiritual gifts work, including prophecy and words of knowledge</li>
<li>where healing fits in the Kingdom, and how to pray for the sick</li>
<li>simple ways to live out the Kingdom day to day</li>
</ul>
<p>It's written for new believers as well as for people who have been in church for years, and it works well for small groups and Bible studies.</p>
<p>If you want to see God's power at work in your life, and not just read about it, this book is a good place to start.</p>
<p><i>Also available in Spanish: La Perspectiva del Reino: Fuera de Adán y dentro de Cristo.</i></p>""",
'es': """<b>Fuiste sacado de Adán y puesto en Cristo. ¿Sabes lo que eso significa para tu vida diaria?</b>
<p>Muchos cristianos aman a Dios pero se sienten estancados, luchando con los mismos miedos, los mismos hábitos y las mismas preguntas año tras año. En <i>La Perspectiva del Reino</i>, Cameron Garner explica lo que realmente ocurrió cuando naciste de nuevo y lo que cambia cuando empiezas a ver tu vida, tus problemas y al enemigo desde el punto de vista de Dios.</p>
<p>Es un libro breve, práctico y lleno de la Palabra. En él aprenderás:</p>
<ul>
<li>quién eres en Cristo y cómo dejar de vivir bajo la culpa, el miedo y la condenación</li>
<li>la diferencia entre la mente carnal y la mente de Cristo</li>
<li>cómo enfrentar los ataques espirituales directos y el dominio de la carne</li>
<li>lo que dice la Biblia sobre qué está controlando Dios y la autoridad que te ha dado</li>
<li>cómo funcionan los dones espirituales, incluyendo la profecía y las palabras de ciencia</li>
<li>qué lugar tiene la sanidad en el Reino y cómo orar por los enfermos</li>
<li>maneras sencillas de vivir el Reino en el día a día</li>
</ul>
<p>Está escrito tanto para nuevos creyentes como para quienes llevan años en la iglesia, y funciona muy bien en grupos pequeños y estudios bíblicos.</p>
<p>Si quieres ver el poder de Dios obrar en tu vida, y no solo leer sobre él, este libro es un buen punto de partida.</p>
<p><i>También disponible en inglés: The Kingdom Perspective: Out of Adam and into Christ.</i></p>""",
}
if __name__=='__main__':
    for l in KW:
        for k,_ in KW[l]: print(len(k),k)
    for l in DESC: print(l,'desc chars',len(DESC[l]))
