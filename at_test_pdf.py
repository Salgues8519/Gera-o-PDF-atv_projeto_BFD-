from students_db import students
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib.pagesizes import A4

L, A = A4
inicio_x = 1 * inch
inicio_y = A - 1* inch
espaçamento = 0.3 * inch


def estudantes_lista():
    c = canvas.Canvas("Relatorio_estudantes.pdf", pagesize= A4)
    posicao_y = inicio_y
    c.setFont("Helvetica-Bold", 14)
    c.drawString(inicio_x, posicao_y, "Relatorio")
    posicao_y -= espaçamento

    c.setFont("Helvetica", 10)



    for estudante in students:
        if posicao_y < (1 * inch):
            c.showPage()
            posicao_y = inicio_y
            c.setFont("Helvetica", 10)
        c.drawString(inicio_x, posicao_y, f"ID: {estudante['student_id']} | Nome: {estudante['name']}")
        posicao_y -=0.15 *inch

        c.drawString(inicio_x + 0.5 * inch, posicao_y, f"Local: {estudante['place']} | Prof.: {estudante['professor']}")
        posicao_y -= espaçamento

        c.drawString(inicio_x + 0.5 * inch, posicao_y, f"Carga Horária: {estudante['workload']} | Conclusão: {estudante['conclusion']} | responsável técnico: {estudante['responsible technician']}")
        posicao_y -= espaçamento

        c.line(inicio_x, posicao_y, L - inicio_x, posicao_y)
        posicao_y -= espaçamento *0.5
    c.save()
    print('\n PDF Gerado')


estudantes_lista()