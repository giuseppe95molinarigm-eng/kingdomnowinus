KW = {
 'en': [
  ("identity in christ who i am in christ new creation","Identity in Christ (core theme, Ch. 3)"),
  ("walking in the power of the holy spirit daily","Power of God / Spirit-filled living"),
  ("spiritual warfare freedom from fear condemnation","Freedom chapters (Ch. 5–7)"),
  ("renewing the mind christian spiritual growth","Carnal mind vs. mind of Christ (Ch. 4)"),
  ("spiritual gifts prophecy and words of knowledge","Spiritual gifts (Ch. 8–9)"),
  ("divine healing kingdom of god supernatural power","Healing and the Kingdom (Ch. 10)"),
  ("discipleship book for new believers bible study","Audience: new believers, small groups"),
 ],
 'es': [
  ("identidad en cristo quien soy nueva criatura","Identidad en Cristo (tema central, cap. 3)"),
  ("caminar en el poder del espiritu santo","Poder de Dios / vida llena del Espíritu"),
  ("guerra espiritual libertad del miedo y condenacion","Capítulos de libertad (cap. 5–7)"),
  ("renovar la mente de cristo vida cristiana","Mente carnal vs. mente de Cristo (cap. 4)"),
  ("dones espirituales profecia palabra de ciencia","Dones espirituales (cap. 8–9)"),
  ("sanidad divina reino de dios poder sobrenatural","La sanidad y el Reino (cap. 10)"),
  ("libro cristiano en español crecimiento espiritual","Audiencia hispana / crecimiento espiritual"),
 ],
}
CATS = {
 'en': [
  ("Christian Books &amp; Bibles › Christian Living › Spiritual Growth","Primary match for readers looking to grow, break through and live in victory, the core promise of the book."),
  ("Christian Books &amp; Bibles › Christian Living › Spiritual Warfare","Matches the freedom chapters (spiritual attacks, the flesh) and a highly engaged reader base."),
  ("Christian Books &amp; Bibles › Theology › Pneumatology","The Holy Spirit category: spiritual gifts, prophecy, words of knowledge and healing (Ch. 8–10)."),
 ],
 'alt_en': ["Christian Living › Personal Growth","Christian Living › Discipleship","Christian Living › Inspirational"],
}
CATS['es']=CATS['en']; CATS['alt_es']=CATS['alt_en']

DESC = {
'en': """<b>Stop living from Adam’s limits. Start living from Christ’s victory.</b>
<p>Do you know Jesus, yet your Christian life still feels stuck: the same fears, the same struggles, the same prayers that seem to go nowhere? You are not alone, and you were not made to live this way.</p>
<p>In <i>The Kingdom Perspective</i>, Cameron Garner shows you what really changed the moment you were born again: you were taken <b>out of Adam and placed into Christ</b>. When you learn to see yourself, your circumstances and your enemy from the Kingdom’s point of view, everything changes: how you think, how you pray and how you live.</p>
<p>Written in a simple, practical, Scripture-centered style, this book will help you:</p>
<ul>
<li><b>Discover your true identity in Christ</b> and stop living from guilt, fear and condemnation</li>
<li><b>Renew your mind</b>, moving from the carnal mind to the mind of Christ</li>
<li><b>Walk free from spiritual attacks</b> and from the pull of the flesh</li>
<li><b>Find a clear answer to “What is God controlling?”</b> and understand the authority He has given you</li>
<li><b>Grow in spiritual gifts</b>, including prophecy and words of knowledge</li>
<li><b>Pray for the sick with confidence</b> and see healing as part of the Kingdom</li>
<li><b>Walk out the Kingdom every day</b> through practical, step-by-step application</li>
</ul>
<p>Whether you are a new believer, have walked with God for years, or lead a small group or ministry, <i>The Kingdom Perspective</i> will help you move from knowing about God’s power to walking in it.</p>
<p><b>Your identity is settled. Your freedom is purchased. The Kingdom is now.</b></p>
<p>Get your copy today and start living from the Kingdom perspective.</p>
<p><i>Also available in Spanish: La Perspectiva del Reino: Fuera de Adán y dentro de Cristo.</i></p>""",
'es': """<b>Deja de vivir desde las limitaciones de Adán. Comienza a vivir desde la victoria de Cristo.</b>
<p>¿Conoces a Jesús, pero tu vida cristiana se siente estancada: los mismos miedos, las mismas luchas, las mismas oraciones que parecen no llegar a ninguna parte? No estás solo, y no fuiste creado para vivir así.</p>
<p>En <i>La Perspectiva del Reino</i>, Cameron Garner te muestra lo que realmente cambió el día en que naciste de nuevo: fuiste sacado <b>de Adán y puesto en Cristo</b>. Cuando aprendes a verte a ti mismo, tus circunstancias y al enemigo desde la perspectiva del Reino, todo cambia: tu manera de pensar, de orar y de vivir.</p>
<p>Con un estilo sencillo, práctico y centrado en la Palabra, este libro te ayudará a:</p>
<ul>
<li><b>Descubrir tu verdadera identidad en Cristo</b> y dejar de vivir en culpa, miedo y condenación</li>
<li><b>Renovar tu mente</b>, pasando de la mente carnal a la mente de Cristo</li>
<li><b>Caminar libre de los ataques espirituales</b> y del dominio de la carne</li>
<li><b>Responder a la pregunta “¿Qué está controlando Dios?”</b> y entender la autoridad que Él te ha dado</li>
<li><b>Crecer en los dones espirituales</b>, incluyendo la profecía y las palabras de ciencia</li>
<li><b>Orar por los enfermos con confianza</b> y entender la sanidad como parte del Reino</li>
<li><b>Vivir el Reino cada día</b> con pasos prácticos y fáciles de aplicar</li>
</ul>
<p>Ya seas un creyente nuevo, lleves años caminando con Dios o dirijas un grupo pequeño o un ministerio, <i>La Perspectiva del Reino</i> te ayudará a pasar de saber acerca del poder de Dios a caminar en él.</p>
<p><b>Tu identidad está establecida. Tu libertad ya fue comprada. El Reino es ahora.</b></p>
<p>Consigue tu ejemplar hoy y comienza a vivir desde la perspectiva del Reino.</p>
<p><i>También disponible en inglés: The Kingdom Perspective: Out of Adam and into Christ.</i></p>""",
}
if __name__=='__main__':
    for l in KW:
        for k,_ in KW[l]: print(len(k),k)
    for l in DESC: print(l,'desc chars',len(DESC[l]))
