"""
MÓDULO DE COMBOS - SISTEMA DE PRODUCCIÓN INTEGRAL (SPI DESPIECE)
Contiene la definición del catálogo de combos, gramajes nominales por corte,
matriz oficial de sustituciones (Lista Blanca de Ventas), cálculo de bandejas estimativas,
control de tolerancias dinámicas (10% en <10 bandejas, 5% en >=10 bandejas),
soporte de desarme/desconversión de bandejas sobrantes y normalización de nombres según CODIGOS.csv.
"""

from typing import Dict, List, Any, Optional, Tuple

# Constantes de Tolerancia Dinámica según Escala de Lote
TOLERANCIA_ESTANDAR_PCT = 5.0       # Para 10 o más bandejas (+/- 5.0%)
TOLERANCIA_BAJO_VOLUMEN_PCT = 10.0  # Para menos de 10 bandejas (+/- 10.0%)
UMBRAL_BANDEJAS_TOLERANCIA = 10
TOLERANCIA_DEFECTO_PCT = TOLERANCIA_ESTANDAR_PCT  # Compatibilidad hacia atrás

# Diccionario de Normalización Táctil (Solo cortes de 18+ caracteres derivados de CODIGOS.csv)
NOMBRES_TACTILES: Dict[str, str] = {
    "Chuleta de cerdo con cuero": "Chuleta c/cuero",
    "Churrascos de bondiola": "Churr. bondiola",
    "Costeleta al traves": "Cost. al traves",
    "Costeleta al través": "Cost. al traves",
    "Bondiola sin hueso": "Bondiola s/hueso",
    "Pechito con manta": "Pechito c/manta",
}

def obtener_nombre_tactil(nombre_oficial: str) -> str:
    """Devuelve la denominación táctil compacta para botones si tiene 18+ caracteres; caso contrario la oficial intacta."""
    return NOMBRES_TACTILES.get(nombre_oficial, nombre_oficial)


CATALOGO_COMBOS: Dict[str, Dict[str, Any]] = {
    "ASADO_3KG": {
        "id": "ASADO_3KG",
        "nombre": "1. Asado (3 kg)",
        "nombre_corto": "Asado (3 kg)",
        "codigo_producto": "01030002",
        "descripcion_csv": "Asado",
        "peso_nominal": 3.00,
        "cortes": {
            "Tapa de asado": {"peso_unitario": 1.10, "codigo": "01030055"},
            "Costeleta al traves": {"peso_unitario": 0.50, "codigo": "01030024"},
            "Costilla - Pechito": {"peso_unitario": 0.89, "codigo": "01030025"},
            "Chorizo de cerdo": {"peso_unitario": 0.29, "codigo": "01040006"},
            "Morcilla bombon": {"peso_unitario": 0.23, "codigo": "01050005"},
        }
    },
    "ASADO_PREMIUM_4KG": {
        "id": "ASADO_PREMIUM_4KG",
        "nombre": "2. Asado premium (4 Kg.)",
        "nombre_corto": "Asado premium (4 Kg.)",
        "codigo_producto": "01030003",
        "descripcion_csv": "Asado premium",
        "peso_nominal": 4.00,
        "cortes": {
            "Matambre de cerdo": {"peso_unitario": 0.90, "codigo": "01030035"},
            "Tapa de asado": {"peso_unitario": 1.10, "codigo": "01030055"},
            "Costilla - Pechito": {"peso_unitario": 1.00, "codigo": "01030025"},
            "Costeleta al traves": {"peso_unitario": 0.45, "codigo": "01030024"},
            "Chorizo de cerdo": {"peso_unitario": 0.35, "codigo": "01040006"},
            "Morcilla bombon": {"peso_unitario": 0.20, "codigo": "01050005"},
        }
    },
    "OFERTA_ASADO_2_5KG": {
        "id": "OFERTA_ASADO_2_5KG",
        "nombre": "3. Oferta asado 2 (2.5 kg)",
        "nombre_corto": "Oferta asado 2 (2.5 kg)",
        "codigo_producto": "01030039",
        "descripcion_csv": "Oferta asado 2",
        "peso_nominal": 2.50,
        "cortes": {
            "Chuleta de paleta": {"peso_unitario": 2.00, "codigo": "01030018"},
            "Chorizo de cerdo": {"peso_unitario": 0.50, "codigo": "01040006"},
        }
    },
    "OFERTA_ASADO_2KG": {
        "id": "OFERTA_ASADO_2KG",
        "nombre": "4. Oferta asado 2Kg. (2 kg)",
        "nombre_corto": "Oferta asado 2Kg. (2 kg)",
        "codigo_producto": "01030038",
        "descripcion_csv": "Oferta asado 2Kg.",
        "peso_nominal": 2.00,
        "cortes": {
            "Costilla - Pechito": {"peso_unitario": 1.50, "codigo": "01030025"},
            "Chorizo de cerdo": {"peso_unitario": 0.50, "codigo": "01040006"},
        }
    },
    "COMBO_SEMANAL_4KG": {
        "id": "COMBO_SEMANAL_4KG",
        "nombre": "5. Combo semanal (4 Kg.)",
        "nombre_corto": "Combo semanal (4 Kg.)",
        "codigo_producto": "01030021",
        "descripcion_csv": "Combo semanal",
        "peso_nominal": 4.005,
        "cortes": {
            "Milanesa de cerdo": {"peso_unitario": 0.700, "codigo": "01040012"},
            "Costeleta": {"peso_unitario": 0.700, "codigo": "01030023"},
            "Picada especial": {"peso_unitario": 1.000, "codigo": "01030047"},
            "Chuleta de cerdo con cuero": {"peso_unitario": 1.605, "codigo": "01030016"},
        }
    },
    "COMBO_LOCRO_3KG": {
        "id": "COMBO_LOCRO_3KG",
        "nombre": "6. Combo locro (3 kg)",
        "nombre_corto": "Combo locro (3 kg)",
        "codigo_producto": "01030020",
        "descripcion_csv": "Combo locro ",
        "peso_nominal": 3.000,
        "cortes": {
            "Chuleta de paleta": {"peso_unitario": 1.000, "codigo": "01030018"},
            "Caracu": {"peso_unitario": 1.000, "codigo": "01030013"},
            "Chorizo de cerdo": {"peso_unitario": 1.000, "codigo": "01040006"},
        }
    },
    "COMBO_LOCRO_PREMIUM_3_5KG": {
        "id": "COMBO_LOCRO_PREMIUM_3_5KG",
        "nombre": "7. Locro Premium (3.5 kg)",
        "nombre_corto": "Locro Premium (3.5 kg)",
        "codigo_producto": "01030086",
        "descripcion_csv": "Combo locro Premium",
        "peso_nominal": 3.500,
        "cortes": {
            "Chuleta de paleta": {"peso_unitario": 1.500, "codigo": "01030018"},
            "Caracu": {"peso_unitario": 1.000, "codigo": "01030013"},
            "Chorizo de cerdo": {"peso_unitario": 0.500, "codigo": "01040006"},
            "Panceta": {"peso_unitario": 0.500, "codigo": "01030043"},
        }
    }
}

# Matriz Oficial de Sustituciones Aprobada por el Sector Comercial / Ventas
MATRIZ_SUSTITUCIONES: Dict[str, Dict[str, List[Dict[str, str]]]] = {
    "ASADO_3KG": {
        "Tapa de asado": [
            {"nombre": "Vacio de cerdo", "codigo": "01030062"}
        ],
        "Costilla - Pechito": [
            {"nombre": "Costeleta al traves", "codigo": "01030024"}
        ],
        "Chorizo de cerdo": [
            {"nombre": "Chorizo bombon", "codigo": "01040002"},
            {"nombre": "Chorizo criollo", "codigo": "01040005"},
            {"nombre": "Chorizo especial", "codigo": "01040008"}
        ],
        "Morcilla bombon": [
            {"nombre": "Morcilla", "codigo": "01050004"},
            {"nombre": "Morcilla picante", "codigo": "01050007"}
        ]
    },
    "ASADO_PREMIUM_4KG": {
        "Matambre de cerdo": [
            {"nombre": "Vacio de cerdo", "codigo": "01030062"}
        ],
        "Tapa de asado": [
            {"nombre": "Vacio de cerdo", "codigo": "01030062"}
        ],
        "Costilla - Pechito": [
            {"nombre": "Costeleta al traves", "codigo": "01030024"}
        ],
        "Chorizo de cerdo": [
            {"nombre": "Chorizo bombon", "codigo": "01040002"},
            {"nombre": "Chorizo criollo", "codigo": "01040005"},
            {"nombre": "Chorizo especial", "codigo": "01040008"}
        ],
        "Morcilla bombon": [
            {"nombre": "Morcilla", "codigo": "01050004"},
            {"nombre": "Morcilla picante", "codigo": "01050007"}
        ]
    },
    "OFERTA_ASADO_2_5KG": {
        "Chuleta de paleta": [
            {"nombre": "Chuleta de cerdo con cuero", "codigo": "01030016"}
        ],
        "Chorizo de cerdo": [
            {"nombre": "Chorizo bombon", "codigo": "01040002"},
            {"nombre": "Chorizo criollo", "codigo": "01040005"},
            {"nombre": "Chorizo especial", "codigo": "01040008"}
        ]
    },
    "OFERTA_ASADO_2KG": {
        "Costilla - Pechito": [
            {"nombre": "Costeleta al traves", "codigo": "01030024"}
        ],
        "Chorizo de cerdo": [
            {"nombre": "Chorizo bombon", "codigo": "01040002"},
            {"nombre": "Chorizo criollo", "codigo": "01040005"},
            {"nombre": "Chorizo especial", "codigo": "01040008"}
        ]
    },
    "COMBO_SEMANAL_4KG": {
        "Milanesa de cerdo": [
            {"nombre": "Bifes de cerdo", "codigo": "01030007"}
        ],
        "Costeleta": [
            {"nombre": "Bifes de cerdo", "codigo": "01030007"}
        ],
        "Chuleta de cerdo con cuero": [
            {"nombre": "Chuleta de paleta", "codigo": "01030018"}
        ]
    },
    "COMBO_LOCRO_3KG": {
        "Caracu": [
            {"nombre": "Huesos", "codigo": "01030030"}
        ],
        "Chuleta de paleta": [
            {"nombre": "Chuleta de cerdo con cuero", "codigo": "01030016"}
        ]
    },
    "COMBO_LOCRO_PREMIUM_3_5KG": {
        "Caracu": [
            {"nombre": "Huesos", "codigo": "01030030"}
        ],
        "Chuleta de paleta": [
            {"nombre": "Chuleta de cerdo con cuero", "codigo": "01030016"}
        ]
    }
}


class ComboManager:
    """Gestiona cálculos de bandejas, tolerancias, recetas, sustituciones y desarme de combos."""

    ALIASES = {
        "ASADO_ECONOMICO_2_5KG": "OFERTA_ASADO_2_5KG",
        "ASADO_2KG": "OFERTA_ASADO_2KG",
    }

    @staticmethod
    def get_combo(combo_id: str) -> Optional[Dict[str, Any]]:
        real_id = ComboManager.ALIASES.get(combo_id, combo_id)
        return CATALOGO_COMBOS.get(real_id)

    @staticmethod
    def get_lista_combos() -> List[Dict[str, Any]]:
        return list(CATALOGO_COMBOS.values())

    @staticmethod
    def obtener_tolerancia_pct(bandejas: float) -> float:
        """
        Determina la tolerancia aplicable según la escala del lote:
        - Si bandejas < 10: 10.0% (lote chico, absorbe granularidad de piezas)
        - Si bandejas >= 10: 5.0% (lote estándar industrial)
        """
        bandejas_enteras = int(round(bandejas))
        if bandejas_enteras >= UMBRAL_BANDEJAS_TOLERANCIA:
            return TOLERANCIA_ESTANDAR_PCT
        return TOLERANCIA_BAJO_VOLUMEN_PCT

    @staticmethod
    def get_sustitutos_permitidos(combo_id: str, corte_nombre: str) -> List[Dict[str, str]]:
        """Devuelve la lista de cortes sustitutos autorizados por Ventas para un corte base."""
        real_id = ComboManager.ALIASES.get(combo_id, combo_id)
        combo_sust = MATRIZ_SUSTITUCIONES.get(real_id, {})
        return combo_sust.get(corte_nombre, [])

    @staticmethod
    def es_sustituto_valido(combo_id: str, corte_base: str, corte_candidato: str) -> bool:
        """Verifica si un corte candidato está autorizado para sustituir a corte_base."""
        if corte_base.lower() == corte_candidato.lower():
            return True
        sustitutos = ComboManager.get_sustitutos_permitidos(combo_id, corte_base)
        return any(s["nombre"].lower() == corte_candidato.lower() for s in sustitutos)

    @staticmethod
    def calcular_bandejas_estimadas(combo_id: str, corte_nombre: str, peso_pesado: float) -> int:
        combo = ComboManager.get_combo(combo_id)
        if not combo:
            return 0

        corte_info = combo["cortes"].get(corte_nombre)
        # Si el corte no está directo en la receta, verificar si es un sustituto válido
        if not corte_info:
            for base_nom, info in combo["cortes"].items():
                if ComboManager.es_sustituto_valido(combo_id, base_nom, corte_nombre):
                    corte_info = info
                    break

        if not corte_info:
            return 0

        peso_unitario = corte_info["peso_unitario"]
        if peso_unitario <= 0 or peso_pesado <= 0:
            return 0

        bandejas_calc = peso_pesado / peso_unitario
        return max(1, int(round(bandejas_calc)))

    @staticmethod
    def calcular_pesos_esperados(
        combo_id: str, 
        bandejas: float, 
        sustituciones: Optional[Dict[str, str]] = None
    ) -> Dict[str, float]:
        """
        Calcula el peso teórico de cada corte según el número de bandejas enteras.
        Si se pasa sustituciones={corte_base: corte_real}, la clave del resultado
        será el corte sustituto real.
        """
        combo = ComboManager.get_combo(combo_id)
        if not combo:
            return {}

        resultado = {}
        bandejas_redondas = int(round(bandejas))
        sust = sustituciones or {}

        for corte_base, info in combo["cortes"].items():
            corte_activo = sust.get(corte_base, corte_base)
            resultado[corte_activo] = round(bandejas_redondas * info["peso_unitario"], 2)
        return resultado

    @staticmethod
    def evaluar_tolerancia(
        peso_real: float,
        peso_esperado: float,
        tolerancia_pct: Optional[float] = None,
        bandejas: Optional[float] = None
    ) -> Dict[str, Any]:
        """
        Evalúa el desvío entre peso real y esperado.
        Si no se pasa tolerancia_pct, se calcula dinámicamente con bandejas (10% si <10, 5% si >=10).
        """
        if tolerancia_pct is None:
            if bandejas is not None:
                tolerancia_pct = ComboManager.obtener_tolerancia_pct(bandejas)
            else:
                tolerancia_pct = TOLERANCIA_ESTANDAR_PCT

        if peso_esperado <= 0:
            return {
                "en_tolerancia": True,
                "desvio_pct": 0.0,
                "diferencia_kg": 0.0,
                "alerta": False,
                "mensaje": "Peso esperado es cero.",
                "tolerancia_aplicada_pct": tolerancia_pct
            }

        diferencia_kg = round(peso_real - peso_esperado, 2)
        desvio_pct = round((diferencia_kg / peso_esperado) * 100.0, 2)
        desvio_abs = abs(desvio_pct)
        en_tolerancia = desvio_abs <= tolerancia_pct

        if en_tolerancia:
            mensaje = f"Dentro de tolerancia ({desvio_pct:+.1f}% | {diferencia_kg:+.2f} kg)"
        else:
            if desvio_pct < 0:
                mensaje = f"⚠️ FALTANTE EXCESIVO ({desvio_pct:.1f}% | Faltan {abs(diferencia_kg):.2f} kg)"
            else:
                mensaje = f"⚠️ EXCESO DE MATERIA ({desvio_pct:+.1f}% | Sobran {diferencia_kg:.2f} kg)"

        return {
            "en_tolerancia": en_tolerancia,
            "desvio_pct": desvio_pct,
            "diferencia_kg": diferencia_kg,
            "alerta": not en_tolerancia,
            "mensaje": mensaje,
            "tolerancia_aplicada_pct": tolerancia_pct
        }

    @staticmethod
    def validar_completitud(
        combo_id: str, 
        cortes_pesados: Dict[str, float],
        sustituciones: Optional[Dict[str, str]] = None
    ) -> Tuple[bool, List[str]]:
        """Verifica que se hayan pesado todos los cortes requeridos (o sus sustitutos autorizados)."""
        combo = ComboManager.get_combo(combo_id)
        if not combo:
            return False, []

        sust = sustituciones or {}
        cortes_requeridos = {sust.get(c, c) for c in combo["cortes"].keys()}
        cortes_registrados = {c for c, p in cortes_pesados.items() if p > 0}
        faltantes = list(cortes_requeridos - cortes_registrados)

        return len(faltantes) == 0, sorted(faltantes)

    @staticmethod
    def validar_finalizacion(
        combo_id: str,
        bandejas_estimadas: float,
        pesajes: Dict[str, float],
        tolerancia_pct: Optional[float] = None,
        sustituciones: Optional[Dict[str, str]] = None
    ) -> Dict[str, Any]:
        """
        Valida que el combo esté completo y que todos los cortes respeten la tolerancia dinámica.
        """
        completo, faltantes = ComboManager.validar_completitud(combo_id, pesajes, sustituciones)
        if not completo:
            return {
                "puede_finalizar": False,
                "motivo": "FALTAN_CORTES",
                "mensaje": f"No se pesó la totalidad de cortes del combo. Faltan: {', '.join(faltantes)}",
                "cortes_faltantes": faltantes,
                "cortes_fuera_tolerancia": [],
                "requiere_supervisor": False,
                "tolerancia_aplicada_pct": tolerancia_pct
            }

        if tolerancia_pct is None:
            tolerancia_pct = ComboManager.obtener_tolerancia_pct(bandejas_estimadas)

        pesos_esperados = ComboManager.calcular_pesos_esperados(combo_id, bandejas_estimadas, sustituciones)
        fuera_tolerancia = []

        for corte, peso_real in pesajes.items():
            peso_esp = pesos_esperados.get(corte, 0.0)
            res_tol = ComboManager.evaluar_tolerancia(peso_real, peso_esp, tolerancia_pct)
            if not res_tol["en_tolerancia"]:
                fuera_tolerancia.append({
                    "corte": corte,
                    "peso_real": peso_real,
                    "peso_esperado": peso_esp,
                    "desvio_pct": res_tol["desvio_pct"],
                    "diferencia_kg": res_tol["diferencia_kg"],
                    "mensaje": res_tol["mensaje"]
                })

        if fuera_tolerancia:
            mensajes_detalles = [f"• {item['corte']}: {item['mensaje']}" for item in fuera_tolerancia]
            return {
                "puede_finalizar": False,
                "motivo": "FUERA_DE_TOLERANCIA",
                "mensaje": f"Diferencia excesiva respecto a la fórmula (Tolerancia ±{tolerancia_pct:.0f}%):\n" + "\n".join(mensajes_detalles),
                "cortes_faltantes": [],
                "cortes_fuera_tolerancia": fuera_tolerancia,
                "requiere_supervisor": True,
                "tolerancia_aplicada_pct": tolerancia_pct
            }

        return {
            "puede_finalizar": True,
            "motivo": "OK",
            "mensaje": f"Combo verificado con éxito. Total bandejas: {int(round(bandejas_estimadas))}",
            "cortes_faltantes": [],
            "cortes_fuera_tolerancia": [],
            "requiere_supervisor": False,
            "tolerancia_aplicada_pct": tolerancia_pct
        }

    @staticmethod
    def validar_desarme(
        combo_id: str,
        peso_bandejas_egreso: float,
        pesajes_recuperados: Dict[str, float],
        sustituciones: Optional[Dict[str, str]] = None,
        tolerancia_pct: Optional[float] = None,
        tolerancia_merma_desarme_kg: float = 0.500
    ) -> Dict[str, Any]:
        """
        Valida la desconversión / desarme de bandejas sobrantes:
        - peso_bandejas_egreso: peso total de las bandejas cerradas en balanza.
        - pesajes_recuperados: {corte_nombre: peso_real_recuperado}
        - sustituciones: mapeo {corte_base: corte_real} si alguna bandeja tenía sustituto.
        - Calcula bandejas y verifica balance de masa permitiendo merma de exudado/film.
        """
        combo = ComboManager.get_combo(combo_id)
        if not combo:
            return {"puede_finalizar": False, "motivo": "COMBO_NO_EXISTE", "mensaje": "Combo inválido."}

        peso_nominal = combo.get("peso_nominal", 1.0)
        bandejas = max(1, int(round(peso_bandejas_egreso / peso_nominal))) if peso_nominal > 0 else 1

        if tolerancia_pct is None:
            tolerancia_pct = ComboManager.obtener_tolerancia_pct(bandejas)

        # Validar que los cortes recuperados pertenezcan a la receta o a la lista de sustitutos
        cortes_invalidos = []
        for c in pesajes_recuperados.keys():
            es_base = c in combo["cortes"]
            es_sust = any(ComboManager.es_sustituto_valido(combo_id, c_base, c) for c_base in combo["cortes"])
            if not (es_base or es_sust):
                cortes_invalidos.append(c)

        if cortes_invalidos:
            return {
                "puede_finalizar": False,
                "motivo": "CORTES_NO_PERMITIDOS",
                "mensaje": f"Se pesaron cortes que no pertenecen al combo ni a su lista blanca: {', '.join(cortes_invalidos)}",
                "bandejas": bandejas,
                "merma_desarme": 0.0,
                "tolerancia_aplicada_pct": tolerancia_pct
            }

        peso_total_recuperado = sum(pesajes_recuperados.values())
        diferencia = round(peso_bandejas_egreso - peso_total_recuperado, 2)

        # Margen de balance de masa
        margen_variacion = (peso_bandejas_egreso * (tolerancia_pct / 100.0)) + tolerancia_merma_desarme_kg
        peso_min_permitido = peso_bandejas_egreso - margen_variacion
        peso_max_permitido = peso_bandejas_egreso + margen_variacion

        en_balance = (peso_total_recuperado >= peso_min_permitido) and (peso_total_recuperado <= peso_max_permitido)

        if not en_balance:
            desvio = round(((peso_total_recuperado - peso_bandejas_egreso) / peso_bandejas_egreso) * 100, 1) if peso_bandejas_egreso > 0 else 0
            return {
                "puede_finalizar": False,
                "motivo": "DESBALANCE_MASA",
                "mensaje": f"El peso total recuperado ({peso_total_recuperado:.2f} kg) difiere excesivamente del peso de bandejas ({peso_bandejas_egreso:.2f} kg) [{desvio:+.1f}%].",
                "bandejas": bandejas,
                "peso_bandejas": peso_bandejas_egreso,
                "peso_recuperado": peso_total_recuperado,
                "merma_desarme": max(0.0, diferencia),
                "tolerancia_aplicada_pct": tolerancia_pct
            }

        return {
            "puede_finalizar": True,
            "motivo": "OK",
            "mensaje": f"Desarme validado con éxito. {bandejas} bandejas desarmadas.",
            "bandejas": bandejas,
            "peso_bandejas": peso_bandejas_egreso,
            "peso_recuperado": peso_total_recuperado,
            "merma_desarme": max(0.0, diferencia),
            "tolerancia_aplicada_pct": tolerancia_pct
        }
