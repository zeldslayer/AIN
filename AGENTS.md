# AIN — reglas de trabajo

- **Puerta documental**: antes de iniciar, reanudar, modificar o cerrar cualquier fase, leer [PROTOCOLO_CONTINUIDAD.md](PROTOCOLO_CONTINUIDAD.md) y aplicar [CONTROL_CALIDAD.md](CONTROL_CALIDAD.md). Un fallo, control omitido o evidencia ausente bloquea el avance; conservar checkpoint parcial.
- **Alcance**: leer [INICIO_SIGUIENTE_CHAT.md](INICIO_SIGUIENTE_CHAT.md) para el estado y autorización vigentes. Las fuentes originales y ratificaciones prevalecen sobre resúmenes, candidatos e índices. Mantener historia sin reactivarla.
- **Regresión**: ante un defecto, reproducirlo con señal roja y seguir el ciclo de diagnóstico/TDD de CONTROL_CALIDAD. Conservar la prueba en la frontera pública acordada y verificar el conjunto completo.
- **Revisión**: antes de sellar un checkpoint, contrastar el diff con la base fijada en dos ejes separados (estándares e intención/especificación); exigir revisión de fuentes y registro de excepciones. No confundir integridad documental con aceptación funcional.
