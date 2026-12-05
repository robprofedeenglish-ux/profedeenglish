// Preguntas frecuentes: se muestran en /preguntas-frecuentes (con su schema FAQPage).
// Desde diciembre de 2026 ya no están en la portada, para que la portada sea más corta.

export const faq = [
  {
    q: '¿Qué diferencia hay entre Standard y Premium?',
    a: 'Con Standard tienes intercambios con nativos, 5 clases en directo a la semana, el reto de 90 días y todo el material. Premium incluye todo eso y además coaching 1 a 1 conmigo durante un año, con un plan hecho para tu meta, ya sea el trabajo, una entrevista, un viaje o un examen.',
  },
  {
    q: '¿Cómo cancelo?',
    a: 'Desde los ajustes de tu cuenta en Skool, en un par de clics, sin tener que escribirme ni dar explicaciones.',
  },
  {
    q: '¿Qué nivel necesito?',
    a: 'Hay cursos desde cero hasta C1, así que puedes entrar con cualquier nivel, aunque las clases de conversación se aprovechan más a partir de un nivel intermedio bajo, más o menos un A2 alto o un B1.',
  },
  {
    q: '¿Enseñas inglés británico o americano?',
    a: 'Soy británico y es el acento que vas a oír en mis clases, pero lo que buscamos es que entiendas y te entiendan igual en Londres que en Nueva York.',
  },
  {
    q: '¿Y si me da mucha vergüenza hablar?',
    a: 'Es lo más normal del mundo y es justo para lo que está pensada la comunidad. En las clases en directo puedes empezar solo escuchando, y das el salto a hablar cuando te sientas preparado, rodeado de gente que está en tu misma situación.',
  },
  {
    q: '¿La comunidad está en inglés o en español?',
    a: 'Dentro todo está en inglés, para que te acostumbres desde el primer día, y si te pierdes con algo me lo puedes preguntar.',
  },
];

export const faqSchema = {
  '@context': 'https://schema.org',
  '@type': 'FAQPage',
  mainEntity: faq.map((f) => ({ '@type': 'Question', name: f.q, acceptedAnswer: { '@type': 'Answer', text: f.a } })),
};
