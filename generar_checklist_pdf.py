import os
import sys
from fpdf import FPDF
from fpdf.enums import XPos, YPos

class ChecklistPDF(FPDF):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Cargar fuentes del sistema para soporte Unicode nativo (tildes, eñes)
        font_dir = "C:/Windows/Fonts"
        self.add_font("Arial", "", os.path.join(font_dir, "arial.ttf"))
        self.add_font("Arial", "B", os.path.join(font_dir, "arialbd.ttf"))
        self.add_font("Arial", "I", os.path.join(font_dir, "ariali.ttf"))

    def header(self):
        # Header banner
        self.set_fill_color(30, 41, 59) # Slate 800
        self.rect(0, 0, 210, 24, 'F')
        
        self.set_text_color(255, 255, 255)
        self.set_font("Arial", "B", 13)
        self.set_xy(10, 5)
        self.cell(190, 7, "SISTEMA DE PRODUCCIÓN INTEGRAL (SPI) — SECTOR COMERCIAL / VENTAS", 
                  new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="L")
        
        self.set_font("Arial", "", 8.5)
        self.set_xy(10, 12)
        self.set_text_color(203, 213, 225)
        self.cell(190, 6, "PLANILLA DE RELEVAMIENTO: MATRIZ DE SUSTITUCIÓN Y PERSONALIZACIÓN DE COMBOS", 
                  new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="L")
        self.ln(7)

    def footer(self):
        self.set_y(-14)
        self.set_font("Arial", "I", 8)
        self.set_text_color(120, 120, 120)
        self.cell(0, 10, f"Página {self.page_no()} de {{nb}}  |  SPI Frigorífico — Documento de Consulta Interna", 
                  align="C")

def generar_pdf():
    pdf = ChecklistPDF(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(auto=True, margin=16)
    pdf.alias_nb_pages()
    pdf.add_page()
    
    # Metadatos del relevamiento
    pdf.set_fill_color(241, 245, 249) # Slate 100
    pdf.rect(10, 26, 190, 18, 'F')
    pdf.set_draw_color(203, 213, 225)
    pdf.rect(10, 26, 190, 18, 'D')
    
    pdf.set_xy(14, 28)
    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(15, 23, 42)
    pdf.cell(38, 5, "FECHA:", new_x=XPos.RIGHT, new_y=YPos.TOP)
    pdf.set_font("Arial", "", 9)
    pdf.cell(57, 5, "____ / ____ / 2026", new_x=XPos.RIGHT, new_y=YPos.TOP)
    
    pdf.set_font("Arial", "B", 9)
    pdf.cell(45, 5, "RESPONSABLE VENTAS:", new_x=XPos.RIGHT, new_y=YPos.TOP)
    pdf.set_font("Arial", "", 9)
    pdf.cell(50, 5, "_______________________", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    
    pdf.set_xy(14, 35)
    pdf.set_font("Arial", "B", 9)
    pdf.cell(38, 5, "OBJETIVO:", new_x=XPos.RIGHT, new_y=YPos.TOP)
    pdf.set_font("Arial", "", 8.5)
    pdf.cell(152, 5, "Definir cortes sustitutos autorizados para armar combos ante faltante de materia prima en planta.", 
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    
    pdf.ln(5)
    
    # Introducción explicativa
    pdf.set_fill_color(236, 253, 245) # Emerald 50
    pdf.set_draw_color(167, 243, 208)
    pdf.rect(10, pdf.get_y(), 190, 18, 'DF')
    pdf.set_xy(14, pdf.get_y() + 2)
    pdf.set_font("Arial", "B", 8.5)
    pdf.set_text_color(6, 95, 70)
    pdf.cell(182, 4, "INSTRUCCIONES PARA EL EQUIPO DE VENTAS / COMERCIAL:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font("Arial", "", 8)
    pdf.set_text_color(4, 120, 87)
    pdf.multi_cell(182, 3.8, "1. Las bandejas se facturan al PESO REAL (sincero con el cliente; el cliente abona los kg exactos que lleva).\n"
                             "2. Marque con una tilde [X] el estado comercial: [AP] Aprobado Libre, [AUT] Solo con Autorización de Encargado, o [NO] Prohibido.\n"
                             "3. Indique en 'Observaciones' cualquier condición comercial (ej: impacto en margen, preferencia del cliente).")
    pdf.ln(6)
    
    combos_data = [
        {
            "combo": "1. COMBO ASADO (3 KG) — Código Oficial 01030002",
            "items": [
                {
                    "original": "Tapa de asado (1.10 kg)",
                    "tipo": "Pulpa Parrillera",
                    "sustitutos": [
                        ("Vacío de cerdo", "Corte parrillero clásico, excelente recepción cliente."),
                        ("Matambre de cerdo", "Mayor jerarquía; muy aceptado ante faltante."),
                        ("Bifes de cerdo / Blanda", "Opción magra sin hueso rendidora."),
                        ("Punta de matambre", "Similar al matambre, excelente terneza.")
                    ]
                },
                {
                    "original": "Costilla - Pechito (0.89 kg)",
                    "tipo": "Corte con Hueso",
                    "sustitutos": [
                        ("Pechito con manta", "Mismo perfil parrillero con excelente rinde."),
                        ("Ribs de cerdo", "Corte parrillero gourmet, alta demanda."),
                        ("Costeleta al través", "Hueso parrillero equivalente.")
                    ]
                },
                {
                    "original": "Costeleta al través (0.50 kg)",
                    "tipo": "Corte con Hueso",
                    "sustitutos": [
                        ("Costeleta común", "Corte homólogo directo de misma sección."),
                        ("Chuleta de paleta", "Alternativa con hueso parrillero."),
                        ("Chuleta de jamón", "Corte con hueso amplio y sabroso.")
                    ]
                },
                {
                    "original": "Chorizo de cerdo (0.29 kg)",
                    "tipo": "Embutido",
                    "sustitutos": [
                        ("Chorizo bombón", "Mismo embutido en formato individual."),
                        ("Chorizo criollo", "Variante tradicional parrillera."),
                        ("Salchicha parrillera", "Formato en rosca parrillera rápida.")
                    ]
                },
                {
                    "original": "Morcilla bombón (0.23 kg)",
                    "tipo": "Chacinado",
                    "sustitutos": [
                        ("Morcilla tradicional", "Misma receta en formato alargado."),
                        ("Reemplazar x Chorizo bombón", "Alternativa para clientes que no consumen morcilla.")
                    ]
                }
            ]
        },
        {
            "combo": "2. COMBO ASADO PREMIUM (4 KG) — Código Oficial 01030003",
            "items": [
                {
                    "original": "Matambre de cerdo (0.90 kg)",
                    "tipo": "Corte Premium",
                    "sustitutos": [
                        ("Vacío de cerdo", "Mismo nivel de terneza y perfil gourmet."),
                        ("Punta de matambre", "Fracción homóloga con idéntica cocción."),
                        ("Tapa de asado extra", "Compensar peso con pulpa parrillera de calidad.")
                    ]
                },
                {
                    "original": "Tapa de asado (1.10 kg)",
                    "tipo": "Pulpa Parrillera",
                    "sustitutos": [
                        ("Vacío de cerdo", "Equivalente directo parrillero."),
                        ("Matambre de cerdo", "Mantiene la categoría premium."),
                        ("Bife de lomo", "Alternativa magra sin hueso.")
                    ]
                },
                {
                    "original": "Costilla - Pechito (1.00 kg)",
                    "tipo": "Corte con Hueso",
                    "sustitutos": [
                        ("Ribs de cerdo", "Perfil parrillero muy valorado."),
                        ("Pechito con manta", "Misma calidad y tiempo de asador.")
                    ]
                },
                {
                    "original": "Costeleta al través (0.45 kg)",
                    "tipo": "Corte con Hueso",
                    "sustitutos": [
                        ("Costeleta común", "Homólogo directo con hueso."),
                        ("Chuleta de jamón", "Corte amplio para complementar.")
                    ]
                },
                {
                    "original": "Chorizo (0.35 kg) / Morcilla (0.20 kg)",
                    "tipo": "Embutidos",
                    "sustitutos": [
                        ("Chorizo bombón", "Formato premium individual."),
                        ("Salchicha parrillera", "Reemplazo de embutido parrillero."),
                        ("Doble Chorizo (sin morcilla)", "Opción para venta a clientes sin morcilla.")
                    ]
                }
            ]
        },
        {
            "combo": "3. OFERTAS ASADO 2 Y 2.5 KG — Códigos Oficiales 01030038 / 01030039",
            "items": [
                {
                    "original": "Chuleta de paleta (2.00 kg)",
                    "tipo": "Corte con Hueso",
                    "sustitutos": [
                        ("Chuleta de jamón", "Corte homólogo directo de cerdo."),
                        ("Costeleta común", "Misma categoría de corte con hueso.")
                    ]
                },
                {
                    "original": "Costilla - Pechito (1.50 kg)",
                    "tipo": "Corte con Hueso",
                    "sustitutos": [
                        ("Costeleta al través", "Hueso parrillero equivalente."),
                        ("Pechito con manta", "Misma textura y sabor.")
                    ]
                },
                {
                    "original": "Chorizo de cerdo (0.50 kg)",
                    "tipo": "Embutido",
                    "sustitutos": [
                        ("Chorizo bombón", "Equivalente directo individual."),
                        ("Chorizo criollo", "Equivalente tradicional parrillero.")
                    ]
                }
            ]
        },
        {
            "combo": "4. COMBO SEMANAL (4 KG) — Código Oficial 01030021",
            "items": [
                {
                    "original": "Milanesa de cerdo (0.70 kg)",
                    "tipo": "Preparado / Pulpa",
                    "sustitutos": [
                        ("Pulpa de jamón p/milanesas", "Misma base magra para empanar."),
                        ("Bifes de cerdo", "Misma cocción rápida de semana."),
                        ("Bife de lomo", "Corte magro extra tierno.")
                    ]
                },
                {
                    "original": "Picada especial (1.00 kg)",
                    "tipo": "Carne Molida",
                    "sustitutos": [
                        ("Pulpa paleta para picada", "Misma base magra para procesar."),
                        ("Pulpa jamón para picada", "Excelente calidad magra sin grasa."),
                        ("Recorte de cerdo 80/20", "Estándar industrial balanceado.")
                    ]
                },
                {
                    "original": "Costeleta / Chuleta c/cuero (2.30 kg)",
                    "tipo": "Cocina Diaria",
                    "sustitutos": [
                        ("Chuleta de paleta", "Homólogo directo para sartén/plancha."),
                        ("Costeleta al través", "Corte sabroso con hueso."),
                        ("Blanda de cerdo", "Pulpa rendidora sin hueso.")
                    ]
                }
            ]
        },
        {
            "combo": "5. COMBOS LOCRO TRADICIONAL Y PREMIUM (3 y 3.5 KG) — Códigos 01030020 / 01030086",
            "items": [
                {
                    "original": "Caracú (1.00 kg)",
                    "tipo": "Corte de Olla / Guisado",
                    "sustitutos": [
                        ("Osobuco del rey", "Corte con tuétano y carne ideal para hervido."),
                        ("Pata - Mano", "Aporta el colágeno y espesor clásico de locro."),
                        ("Huesos con carne", "Alternativa rendidora para caldo.")
                    ]
                },
                {
                    "original": "Panceta de cerdo (0.50 kg)",
                    "tipo": "Sabor / Grasa",
                    "sustitutos": [
                        ("Tocino de cerdo", "Aporte graso y crocantez tradicional."),
                        ("Pechito con manta", "Aporta grasa y carne para guisado."),
                        ("Recorte de cerdo 70/30", "Grasa y magro balanceado para cocción.")
                    ]
                },
                {
                    "original": "Chuleta de paleta (1.00 / 1.50 kg)",
                    "tipo": "Carne de Hervido",
                    "sustitutos": [
                        ("Chuleta de jamón", "Equivalente con hueso para olla."),
                        ("Pulpa paleta / Blanda", "Carne magra en cubos para locro.")
                    ]
                }
            ]
        }
    ]
    
    for combo in combos_data:
        # Check space for combo title
        if pdf.get_y() > 235:
            pdf.add_page()
            
        pdf.set_fill_color(51, 65, 85) # Slate 700
        pdf.set_text_color(255, 255, 255)
        pdf.set_font("Arial", "B", 10)
        pdf.cell(190, 6.5, f"  {combo['combo']}", new_x=XPos.LMARGIN, new_y=YPos.NEXT, fill=True)
        pdf.ln(1.5)
        
        # Table Header
        pdf.set_fill_color(226, 232, 240) # Slate 200
        pdf.set_text_color(30, 41, 59)
        pdf.set_font("Arial", "B", 7.5)
        pdf.cell(48, 5, "Corte Original de Receta", 1, new_x=XPos.RIGHT, new_y=YPos.TOP, fill=True)
        pdf.cell(62, 5, "Sustitutos Propuestos (Similares)", 1, new_x=XPos.RIGHT, new_y=YPos.TOP, fill=True)
        pdf.cell(10, 5, "AP", 1, new_x=XPos.RIGHT, new_y=YPos.TOP, align='C', fill=True)
        pdf.cell(10, 5, "AUT", 1, new_x=XPos.RIGHT, new_y=YPos.TOP, align='C', fill=True)
        pdf.cell(10, 5, "NO", 1, new_x=XPos.RIGHT, new_y=YPos.TOP, align='C', fill=True)
        pdf.cell(50, 5, "Observaciones / Criterio de Ventas", 1, new_x=XPos.LMARGIN, new_y=YPos.NEXT, fill=True)
        
        for item in combo["items"]:
            n_sustitutos = len(item["sustitutos"])
            row_h = 5.2
            total_h = n_sustitutos * row_h
            
            # Check page break
            if pdf.get_y() + total_h > 275:
                pdf.add_page()
                pdf.set_fill_color(51, 65, 85)
                pdf.set_text_color(255, 255, 255)
                pdf.set_font("Arial", "B", 10)
                pdf.cell(190, 6.5, f"  {combo['combo']} (Continuación)", new_x=XPos.LMARGIN, new_y=YPos.NEXT, fill=True)
                pdf.ln(1.5)
                pdf.set_fill_color(226, 232, 240)
                pdf.set_text_color(30, 41, 59)
                pdf.set_font("Arial", "B", 7.5)
                pdf.cell(48, 5, "Corte Original de Receta", 1, new_x=XPos.RIGHT, new_y=YPos.TOP, fill=True)
                pdf.cell(62, 5, "Sustitutos Propuestos (Similares)", 1, new_x=XPos.RIGHT, new_y=YPos.TOP, fill=True)
                pdf.cell(10, 5, "AP", 1, new_x=XPos.RIGHT, new_y=YPos.TOP, align='C', fill=True)
                pdf.cell(10, 5, "AUT", 1, new_x=XPos.RIGHT, new_y=YPos.TOP, align='C', fill=True)
                pdf.cell(10, 5, "NO", 1, new_x=XPos.RIGHT, new_y=YPos.TOP, align='C', fill=True)
                pdf.cell(50, 5, "Observaciones / Criterio de Ventas", 1, new_x=XPos.LMARGIN, new_y=YPos.NEXT, fill=True)
            
            start_y = pdf.get_y()
            start_x = pdf.get_x()
            
            # Left box: Corte original
            pdf.set_font("Arial", "B", 8)
            pdf.set_text_color(15, 23, 42)
            pdf.set_fill_color(248, 250, 252)
            pdf.rect(start_x, start_y, 48, total_h, 'DF')
            pdf.set_xy(start_x + 2, start_y + 2)
            pdf.multi_cell(44, 4, f"{item['original']}\n[{item['tipo']}]")
            
            # Right rows: Sustitutos
            for i, (sustituto, desc) in enumerate(item["sustitutos"]):
                curr_y = start_y + (i * row_h)
                pdf.set_xy(start_x + 48, curr_y)
                
                # Nombre sustituto
                pdf.set_font("Arial", "B", 7.5)
                pdf.set_text_color(30, 41, 59)
                pdf.set_fill_color(255, 255, 255)
                pdf.cell(62, row_h, f" {sustituto}", 1, new_x=XPos.RIGHT, new_y=YPos.TOP)
                
                # Checkboxes
                pdf.set_font("Arial", "", 7.5)
                pdf.cell(10, row_h, "[   ]", 1, new_x=XPos.RIGHT, new_y=YPos.TOP, align='C') # Aprobado Libre
                pdf.cell(10, row_h, "[   ]", 1, new_x=XPos.RIGHT, new_y=YPos.TOP, align='C') # Con Autorización
                pdf.cell(10, row_h, "[   ]", 1, new_x=XPos.RIGHT, new_y=YPos.TOP, align='C') # Prohibido
                
                # Observaciones
                pdf.set_font("Arial", "I", 7)
                pdf.set_text_color(100, 116, 139)
                pdf.cell(50, row_h, " _________________________", 1, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            
            pdf.set_xy(start_x, start_y + total_h)
        
        pdf.ln(3.5)
        
    # Criterios Generales de Validación para Ventas
    if pdf.get_y() > 215:
        pdf.add_page()
        
    pdf.set_fill_color(30, 41, 59)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Arial", "B", 9.5)
    pdf.cell(190, 6, "  PREGUNTAS ESTRATÉGICAS DE POLÍTICA COMERCIAL PARA VENTAS", new_x=XPos.LMARGIN, new_y=YPos.NEXT, fill=True)
    pdf.ln(1.5)
    
    preguntas = [
        ("1. ¿El precio al público del combo se mantiene idéntico si se reemplaza un corte por otro?", 
         "[  ] Sí, se cobra el mismo precio/kg del combo anunciado.\n[  ] No, si el corte sustituto tiene mayor costo, debe facturarse con suplemento."),
        ("2. ¿Quién tiene la potestad de autorizar el cambio de corte en la pantalla de planta?", 
         "[  ] El operario libremente (siempre que el corte esté en la lista aprobada).\n[  ] Requiere PIN de Supervisor / Encargado de Salón."),
        ("3. ¿Debe figurar en el sticker / etiqueta de la bandeja el nombre del corte sustituto?", 
         "[  ] Sí, detallar ej: 'Asado 3kg (con Vacío de cerdo)' para total transparencia.\n[  ] No, únicamente la denominación comercial general ('Asado 3kg')."),
        ("4. ¿Existen cortes de cerdo terminantemente PROHIBIDOS para usar en combos?", 
         "[  ] Sí, prohibido usar: Solomillo, Lomo entero, Pernil entero, etc.\n[  ] Indicar otros cortes restringidos: ____________________________________________________")
    ]
    
    for titulo, opciones in preguntas:
        if pdf.get_y() > 255:
            pdf.add_page()
        pdf.set_font("Arial", "B", 8)
        pdf.set_text_color(15, 23, 42)
        pdf.cell(190, 4.5, f" {titulo}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.set_font("Arial", "", 7.5)
        pdf.set_text_color(71, 85, 105)
        pdf.multi_cell(190, 3.8, f"    {opciones}")
        pdf.ln(1.5)
        
    # Sección de Firmas y Validación
    if pdf.get_y() > 240:
        pdf.add_page()
    pdf.ln(3)
    pdf.set_fill_color(241, 245, 249)
    pdf.set_draw_color(203, 213, 225)
    pdf.rect(10, pdf.get_y(), 190, 22, 'DF')
    y_firmas = pdf.get_y() + 3
    pdf.set_xy(15, y_firmas)
    pdf.set_font("Arial", "B", 8)
    pdf.set_text_color(15, 23, 42)
    pdf.cell(85, 4, "REVISADO Y VALIDADO POR VENTAS:", new_x=XPos.RIGHT, new_y=YPos.TOP)
    pdf.cell(85, 4, "CONFORMIDAD GERENCIA / PRODUCCIÓN:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    
    pdf.set_xy(15, y_firmas + 10)
    pdf.set_font("Arial", "", 8)
    pdf.set_text_color(100, 116, 139)
    pdf.cell(85, 4, "Firma: _________________________________", new_x=XPos.RIGHT, new_y=YPos.TOP)
    pdf.cell(85, 4, "Firma: _________________________________", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    
    pdf.set_xy(15, y_firmas + 14)
    pdf.cell(85, 4, "Aclaración: ___________________________", new_x=XPos.RIGHT, new_y=YPos.TOP)
    pdf.cell(85, 4, "Aclaración: ___________________________", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    output_path = os.path.join(os.getcwd(), "Checklist_Sustitucion_Cortes_Combos_SPI.pdf")
    pdf.output(output_path)
    print(f"PDF generado con éxito en: {output_path}")

if __name__ == "__main__":
    generar_pdf()
