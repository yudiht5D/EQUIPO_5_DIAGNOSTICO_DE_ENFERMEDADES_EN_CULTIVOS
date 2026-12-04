# ============================================================
# SISTEMA EXPERTO AGRICOLA
# Diagnostico orientativo de enfermedades de tomate, trigo y maiz
# Basado en "Reglas SI-ENTONCES: enfermedades de tomate, trigo y maiz"
# ============================================================

from dataclasses import dataclass
from typing import List, Dict, Optional

@dataclass
class Regla:
    codigo: str
    cultivo: str
    enfermedad: str
    condiciones: List[str]
    confianza: str = "Media"
    recomendacion: str = "Solicitar confirmacion tecnica o de laboratorio."

# Cada clave representa un hecho que el usuario puede confirmar (SI/NO).
PREGUNTAS: Dict[str, str] = {
    # TOMATE
    "chancros_tallo": "¿Observas chancros (heridas hundidas y secas) en el tallo?",
    "pudricion_flores_frutos_jovenes": "¿Hay pudricion en hojas, flores o frutos recien formados?",
    "heridas_humedad_frio": "¿Hay heridas en la planta y humedad alta o temperaturas bajas?",
    "manchas_anillos_hojas_viejas": "¿Las hojas viejas tienen manchas cafes oscuras con anillos concentricos negros?",
    "halo_amarillo_hojas": "¿Las manchas de las hojas tienen un halo amarillo alrededor?",
    "lesion_hundida_caliz": "¿El fruto tiene una lesion oscura, hundida o correosa cerca del caliz?",
    "signos_hongo_follaje_pedunculo": "¿Ves signos de hongo en hojas o cerca del pedunculo del fruto?",
    "manchas_amarillas_arriba_polvo_blanco": "¿La parte superior de las hojas tiene manchas amarillas y la inferior polvo blanco?",
    "humedad_70_80": "¿La humedad ambiental aproximada esta entre 70 y 80 por ciento?",
    "lesiones_agua_micelio_blanco": "¿Hay lesiones acuosas en tallos u hojas con micelio blanquecino?",
    "frutos_arrugados_no_maduran": "¿Los frutos se ponen cafes, se arrugan y no maduran?",
    "plantulas_lesion_acuosa_base": "¿Las plantulas tienen una lesion oscura y acuosa en la base del tallo?",
    "plantulas_caen": "¿Las plantulas se doblan, caen o mueren?",
    "suelo_mal_drenaje_nitrogeno": "¿El suelo tiene mal drenaje, encharcamiento o exceso de nitrogeno?",
    "amarillas_un_lado": "¿Las hojas viejas amarillean primero y de un solo lado de la planta?",
    "vasos_tallo_oscuros": "¿Al cortar el tallo transversalmente se observan vasos internos oscuros?",
    "base_tallo_raiz_blando": "¿La base del tallo y la raiz presentan pudricion blanda?",
    "invernadero": "¿El cultivo esta en invernadero?",
    "manchas_amarillas_moho_oliva": "¿Las hojas adultas tienen manchas amarillas arriba y moho verde oliva debajo?",
    "manchas_hundidas_fruto": "¿El fruto presenta manchas hundidas?",
    "pecas_negras_envés_fruto_sano": "¿Hay pecas negras agrupadas en la parte inferior de las hojas y el fruto parece sano?",
    "laboratorio_monilia": "¿Un laboratorio identifico Monilia brunnea?",
    "fruto_pudricion_completa_blando": "¿El fruto esta blando y podrido casi por completo?",
    "micelio_grueso_olor_fermentacion": "¿La pudricion tiene micelio grueso y olor a fermentacion?",
    "lesiones_aceitosas_micelio_cremoso": "¿El fruto tiene lesiones aceitosas y micelio cremoso?",
    "marchitez_rayasy_ojo_pajaro": "¿Hay marchitez, rayas en tallo y manchas tipo ojo de pajaro con halo blanco en frutos?",
    "manchas_negras_diminutas": "¿Hay manchas negras muy pequeñas en hojas o frutos?",
    "sin_lesiones_v": "¿No observas lesiones amarillas en forma de V en las hojas?",
    "lesiones_v_venas_oscuras": "¿Hay lesiones amarillas en forma de V y venas oscuras?",
    "manchas_aceitosas_sin_anillos": "¿Hay manchas oscuras aceitosas sin anillos concentricos?",
    "laboratorio_pseudomonas_corrugata": "¿El laboratorio confirmo Pseudomonas corrugata?",
    "mosaico_deformacion_hojas": "¿Las hojas tienen mosaico y deformacion?",
    "frutos_marrones_arrugados_irregulares": "¿Los frutos tienen manchas marrones, arrugas o maduracion irregular?",
    "enanismo_necrosis_brotes": "¿La planta joven esta enana y tiene necrosis en brotes o en la punta?",
    "anillos_necroticos_fruto": "¿El fruto tiene anillos concentricos necroticos?",
    "hojas_enrolladas_amarillas": "¿Las hojas estan amarillas y enrolladas hacia arriba?",
    "entrenudos_cortos_caida_flores": "¿Tiene entrenudos cortos y se caen flores o frutos?",
    "mosaico_ampollas_angulares": "¿Hay mosaico, manchas amarillas angulares o ampollas en las hojas?",
    "frutos_moteados": "¿Los frutos tienen color irregular o moteado?",
    "necrosis_punta_marchitez_descendente": "¿Hay necrosis en el punto de crecimiento y marchitez que baja desde arriba?",
    "frutos_necroticos_corchosos": "¿Los frutos tienen manchas necroticas y corchosas?",
    "laboratorio_cdtv": "¿Un laboratorio confirmo el virus CdTV?",
    "laboratorio_pepgmv": "¿Un laboratorio confirmo el virus PepGMV?",
    "laboratorio_phyvv": "¿Un laboratorio confirmo el virus PHYVV?",
    "laboratorio_tocv": "¿Un laboratorio confirmo el virus ToCV?",
    "laboratorio_ticv": "¿Un laboratorio confirmo el virus TICV?",
    "laboratorio_tomv": "¿Un laboratorio confirmo el virus ToMV?",
    "laboratorio_cmv": "¿Un laboratorio confirmo el virus CMV en tomate?",

    # TRIGO
    "pustulas_naranjas_ovaladas_hojas": "¿Las hojas tienen pustulas pequeñas, ovaladas y anaranjadas?",
    "pustulas_amarillas_en_lineas": "¿Hay pustulas amarillas alineadas en forma de lineas en las hojas?",
    "pustulas_rojas_alargadas_tallo": "¿Hay pustulas alargadas rojizas en tallos o vainas?",
    "clima_calido": "¿El cultivo esta en clima calido?",
    "manchas_puntos_negros_lineas": "¿Hay manchas en hojas con puntos negros en lineas paralelas?",
    "zona_lluviosa": "¿El trigo esta en una zona lluviosa de temporal?",
    "manchas_glumas_nudos_puntos": "¿Hay manchas en glumas, nudos y hojas con puntos negros o rosados dispersos?",
    "anio_seco": "¿Ha sido un año relativamente seco?",
    "halo_amarillo_punto_oscuro": "¿Hay manchas necroticas con halo amarillo y punto oscuro en el centro?",
    "rastrojo_trigo": "¿Quedaron residuos o rastrojo de trigo en el campo?",
    "manchas_multiples_partes_planta": "¿Ademas de las hojas hay daño en corona, raices o espigas?",
    "calor_humedad": "¿Hay condiciones de calor y humedad?",
    "trigo_riego_bajio": "¿Es trigo de riego en la region de El Bajio?",
    "lab_fusarium_proliferatum": "¿El laboratorio aislo Fusarium proliferatum?",
    "lab_fusarium_moniliforme": "¿El laboratorio aislo Fusarium moniliforme?",
    "lab_curvularia": "¿El laboratorio aislo Curvularia?",
    "espigas_blancas_rosadas": "¿Las espigas se ven blancas, rosadas o anaranjadas despues de la floracion?",
    "residuos_cosecha": "¿Hay residuos de cosecha o labranza minima?",
    "extremo_grano_negro": "¿Un extremo del grano esta ennegrecido?",
    "parte_grano_esporas_negras": "¿Solo una parte del grano tiene esporas negras?",
    "trigo_harinero_noroeste": "¿Es trigo harinero sembrado en el noroeste?",
    "espiga_masa_esporas_oscuras": "¿La espiga entera se convirtio en una masa de esporas oscuras?",

    # MAIZ
    "manchas_cloroticas_cafes": "¿Hay manchas amarillentas (cloroticas) y cafes en hojas, vainas o tallos?",
    "clorosis_raya_enanismo_mazorca": "¿Hay clorosis, rayado, enanismo y espigas o mazorcas deformes?",
    "pustulas_naranjas_cafes": "¿Hay pustulas anaranjadas o cafes en las hojas?",
    "lesiones_borde_hoja": "¿Hay lesiones alargadas en los bordes de las hojas?",
    "puntos_negros_elevados": "¿Hay puntos negros elevados con tejido muerto alrededor?",
    "lesiones_largas_elipticas": "¿Hay lesiones largas y elipticas en las hojas?",
    "lesiones_rectangulares_alargadas": "¿Hay lesiones rectangulares o alargadas en las hojas?",
    "lesiones_pardas_ovaladas": "¿Hay lesiones pardas u ovaladas y a veces la mazorca tambien esta afectada?",
    "manchas_ovales_borde_color": "¿Hay manchas ovaladas con borde amarillo o rojizo?",
    "lesiones_paralelas_nervaduras": "¿Hay lesiones largas paralelas a las nervaduras y necrosis extensa?",
    "lesiones_concentricas_hojas_vainas": "¿Hay lesiones concentricas en hojas y vainas?",
    "manchas_no_clasificadas": "¿Hay manchas, necrosis o rayados que no coinciden con los sintomas anteriores?",
    "pudricion_acuosa_entrenudos": "¿Hay pudricion acuosa en los entrenudos inferiores?",
    "marchitez_medula_acame": "¿Hay marchitez, medula destruida y plantas caidas (acame)?",
    "espigas_mazorcas_masas_negras": "¿Las espigas o mazorcas son masas negras de esporas?",
    "flores_masculinas_afectadas": "¿Solamente algunas flores masculinas estan afectadas?",
    "haces_vasculares_oscuros": "¿Los haces vasculares se oscurecen y la planta muere antes de tiempo?",
    "lesiones_negras_tallo_marchitez": "¿Hay lesiones negras alargadas en el tallo y marchitez prematura?",
    "tallo_negro_esclerocios": "¿El tallo esta negro y presenta esclerocios?",
    "medula_desgarrada_oscura": "¿La medula del tallo esta desgarrada y oscura?",
    "tallo_debil_quebrado": "¿El tallo esta debilitado y se quiebra?",
    "moho_azul_verdoso_granos": "¿Hay moho azul verdoso entre los granos y daño de insectos?",
    "moho_verde_amarillo_negro_mazorca": "¿Hay moho verde, amarillo o negro en la mazorca?",
    "moho_rosa_blanco_mazorca": "¿Hay moho rosado o blanco en la mazorca?",
    "granos_esclerocios_duros": "¿Hay granos reemplazados por esclerocios duros?",
    "granos_secos_puntos_negros": "¿Hay granos flojos y secos con puntos negros?",
    "mazorca_momificada_ligera": "¿La mazorca esta ligera y momificada y los granos se sueltan?",
    "moho_gris_oscuro_mazorca_negra": "¿Hay moho gris oscuro y la mazorca se ennegrece?",
    "agallas_esporas_negras": "¿Hay agallas grandes que liberan esporas negras?",
    "granos_negros_brillantes": "¿Los granos estan negros y brillantes?",
    "rayas_blancas_pericarpio": "¿Hay rayas blancas en el pericarpio del grano?",
    "mazorca_oscura_ligera": "¿La mazorca esta oscura y ligera?",
    "mazorca_blanca_mucho_moho": "¿La mazorca esta blanquecina y tiene abundante moho?",
    "tallo_oscuro_olor_mal": "¿El tallo esta acuoso, oscuro y tiene mal olor?",
    "lesiones_amarillas_marchitez_enanismo": "¿Hay lesiones amarillas, marchitez y enanismo?",
    "insectos_vectores": "¿Se observan insectos que podrian actuar como vectores?",
    "rayas_largas_hojas": "¿Hay rayas largas en las hojas?",
    "clorosis_general_poco_crecimiento": "¿Hay clorosis general y poco crecimiento?",
    "bandas_cloroticas_amplias": "¿Hay bandas cloroticas amplias en las hojas?",
    "mosaicos_verdes_amarillos_esterilidad": "¿Hay mosaicos verdes y amarillos, enanismo y esterilidad parcial?",
    "muerte_cerca_floracion": "¿Las plantas mueren cerca de la floracion?",
    "rayado_intenso_enanismo": "¿Hay rayado intenso y enanismo?",
    "bandas_cloroticas_bajo_rendimiento": "¿Hay bandas cloroticas y menor rendimiento?",
    "rayas_amarillas_discontinuas": "¿Hay rayas amarillas discontinuas y muerte prematura?",
    "achaparramiento_mazorcas_pequenas": "¿Hay achaparramiento, deformaciones y mazorcas pequeñas?",
    "rayas_finas_cloroticas": "¿Hay rayas finas cloroticas y baja de rendimiento?",
    "muchos_macollos_plantas_rojizas": "¿Hay exceso de macollos y plantas rojizas de baja produccion?",
    "hojas_rojizas_entrenudos_cortos": "¿Hay hojas rojizas o amarillentas, entrenudos cortos y mazorcas mal formadas?",
    "exceso_humedad": "¿Hay exceso de humedad en el cultivo?",
    "sequía_calor": "¿Hay sequia y calor?",
}

REGLAS: List[Regla] = []

def agregar(codigo, cultivo, enfermedad, condiciones, confianza="Media", recomendacion=None):
    if recomendacion is None:
        recomendacion = "Aislar o marcar las plantas sospechosas y solicitar confirmacion de un especialista o laboratorio."
    REGLAS.append(Regla(codigo, cultivo, enfermedad, condiciones, confianza, recomendacion))

# ---------------- TOMATE: T01-T30 ----------------
agregar("T01","tomate","Moho gris (Botrytis cinerea)",["chancros_tallo","heridas_humedad_frio"],"Alta","Reducir heridas, mejorar ventilacion y vigilar frutos en poscosecha.")
agregar("T02","tomate","Tizon temprano (Alternaria solani)",["manchas_anillos_hojas_viejas","halo_amarillo_hojas"],"Alta","Retirar tejido afectado y vigilar humedad; confirmar el diagnostico.")
agregar("T03","tomate","Mancha por Alternaria tenuissima",["signos_hongo_follaje_pedunculo"],"Baja","La fuente no describe sintomas especificos; enviar muestra al laboratorio.")
agregar("T04","tomate","Cenicilla (Leveillula taurica)",["manchas_amarillas_arriba_polvo_blanco","humedad_70_80"],"Alta","Vigilar el envés de las hojas y solicitar orientacion fitosanitaria.")
agregar("T05","tomate","Tizon tardio (Phytophthora infestans)",["lesiones_agua_micelio_blanco","frutos_arrugados_no_maduran"],"Alta","Actuar rapidamente y confirmar; puede avanzar con rapidez.")
agregar("T06","tomate","Ahogamiento por Pythium aphanidermatum",["plantulas_lesion_acuosa_base","plantulas_caen","suelo_mal_drenaje_nitrogeno"],"Media","Mejorar drenaje y evitar exceso de nitrogeno.")
agregar("T07","tomate","Marchitez por Fusarium oxysporum",["amarillas_un_lado","vasos_tallo_oscuros"],"Alta","Confirmar la especie/raza y revisar antecedentes del suelo.")
agregar("T08","tomate","Pudricion de cuello y raiz (Rhizoctonia solani)",["plantulas_caen","base_tallo_raiz_blando","invernadero"],"Media","Revisar sustrato, higiene y condiciones del semillero.")
agregar("T09","tomate","Moho de la hoja (Cladosporium/Fulvia fulva)",["manchas_amarillas_moho_oliva"],"Media","Confirmar, ya que la descripcion de sintomas procede de una guia de Puerto Rico.")
agregar("T10","tomate","Antracnosis (Colletotrichum coccodes)",["manchas_hundidas_fruto"],"Baja","Las manchas hundidas tienen varias causas; confirmar en laboratorio.")
agregar("T11","tomate","Mancha por Stemphylium macrosporoideum",["pecas_negras_envés_fruto_sano"],"Baja","Considerar solo como posibilidad y confirmar en laboratorio.")
agregar("T12","tomate","Pudricion por Monilia brunnea",["laboratorio_monilia"],"Baja","No hay sintomas visuales descritos; registrar solo con resultado de laboratorio.")
agregar("T13","tomate","Pudricion blanda por Rhizopus stolonifer",["fruto_pudricion_completa_blando","micelio_grueso_olor_fermentacion"],"Media","Separar frutos podridos y confirmar el agente.")
agregar("T14","tomate","Pudricion agria (Geotrichum candidum)",["fruto_pudricion_completa_blando","lesiones_aceitosas_micelio_cremoso"],"Media","Separar frutos afectados y confirmar el agente.")
agregar("T15","tomate","Cancer bacteriano (Clavibacter michiganensis)",["marchitez_rayasy_ojo_pajaro"],"Media","Evitar manipular plantas sospechosas y confirmar en laboratorio.")
agregar("T16","tomate","Peca bacteriana (Pseudomonas syringae pv. tomato)",["manchas_negras_diminutas","sin_lesiones_v"],"Media","Distinguir de otras manchas bacterianas mediante diagnostico.")
agregar("T17","tomate","Mancha bacteriana (Xanthomonas)",["lesiones_v_venas_oscuras"],"Media","Confirmar en laboratorio; diferenciar de tizones fungicos.")
agregar("T18","tomate","Necrosis medular (Pseudomonas corrugata)",["laboratorio_pseudomonas_corrugata"],"Baja","La fuente no describe sintomas; requiere confirmacion de laboratorio.")
agregar("T19","tomate","Virus rugoso del fruto (ToBRFV)",["mosaico_deformacion_hojas","frutos_marrones_arrugados_irregulares"],"Alta","Aislar sospechosas, desinfectar manos y herramientas y usar semilla sana.")
agregar("T20","tomate","Virus del bronceado (TSWV)",["enanismo_necrosis_brotes","anillos_necroticos_fruto"],"Alta","Vigilar y controlar trips y malezas hospederas.")
agregar("T21","tomate","Rizado amarillo (TYLCV)",["hojas_enrolladas_amarillas","entrenudos_cortos_caida_flores"],"Alta","Vigilar mosca blanca y malezas; confirmar el virus.")
agregar("T22","tomate","Mosaico del pepino dulce (PepMV)",["mosaico_ampollas_angulares","frutos_moteados"],"Media","Extremar higiene de manos, ropa, herramientas y maquinaria.")
agregar("T23","tomate","Virus de la marchitez (ToMarV)",["necrosis_punta_marchitez_descendente","frutos_necroticos_corchosos"],"Alta","Vigilar mosca blanca y confirmar mediante diagnostico.")
agregar("T24","tomate","Chino del tomate (CdTV)",["laboratorio_cdtv"],"Baja","Sin sintomas descritos; confirmado el virus, manejar mosca blanca y malezas.")
agregar("T25","tomate","Mosaico dorado del chile (PepGMV)",["laboratorio_pepgmv"],"Baja","Sin sintomas descritos; confirmar por laboratorio y vigilar mosca blanca.")
agregar("T26","tomate","Vena amarilla huasteco del chile (PHYVV)",["laboratorio_phyvv"],"Baja","Sin sintomas descritos; requiere confirmacion de laboratorio.")
agregar("T27","tomate","Clorosis del tomate (ToCV)",["laboratorio_tocv"],"Baja","Registrar solo con confirmacion de laboratorio.")
agregar("T28","tomate","Clorosis infecciosa del tomate (TICV)",["laboratorio_ticv"],"Baja","Registrar solo con confirmacion de laboratorio.")
agregar("T29","tomate","Mosaico del tomate (ToMV)",["laboratorio_tomv"],"Baja","Confirmar por laboratorio; desinfectar manos y herramientas por transmision por contacto.")
agregar("T30","tomate","Mosaico del pepino (CMV)",["laboratorio_cmv"],"Baja","Registrar solo con confirmacion de laboratorio.")

# ---------------- TRIGO: W01-W15 ----------------
# NOTA: el PDF anuncia 30 reglas de trigo, pero el archivo visible contiene W01-W15.
agregar("W01","trigo","Roya de la hoja (Puccinia triticina)",["pustulas_naranjas_ovaladas_hojas"],"Alta","Vigilar avance de pustulas y confirmar la roya.")
agregar("W02","trigo","Roya lineal o amarilla (Puccinia striiformis)",["pustulas_amarillas_en_lineas"],"Alta","Atender con urgencia y confirmar la identificacion.")
agregar("W03","trigo","Roya del tallo (Puccinia graminis)",["pustulas_rojas_alargadas_tallo","clima_calido"],"Media","Revisar tallos y vainas; confirmar la roya.")
agregar("W04","trigo","Septoria de la hoja (Septoria tritici)",["manchas_puntos_negros_lineas","zona_lluviosa"],"Media","Revisar manchas y puntos negros; considerar el ambiente lluvioso.")
agregar("W05","trigo","Septoria de la gluma (Septoria nodorum)",["manchas_glumas_nudos_puntos","anio_seco"],"Media","Revisar glumas, nudos y hojas; confirmar el agente.")
agregar("W06","trigo","Mancha amarilla (Pyrenophora tritici-repentis)",["halo_amarillo_punto_oscuro","rastrojo_trigo"],"Media","Manejar residuos de cosecha y confirmar el hongo.")
agregar("W07","trigo","Mancha borrosa (Bipolaris sorokiniana)",["manchas_multiples_partes_planta","calor_humedad"],"Media","Inspeccionar hojas, corona, raices y espigas.")
agregar("W08","trigo","Tizon foliar por Alternaria alternata",["trigo_riego_bajio"],"Baja","La fuente no describe sintomas propios; incluir en analisis de laboratorio.")
agregar("W09","trigo","Mancha foliar por Fusarium proliferatum",["lab_fusarium_proliferatum"],"Baja","Requiere aislamiento e identificacion de laboratorio.")
agregar("W10","trigo","Mancha foliar por Fusarium moniliforme",["lab_fusarium_moniliforme"],"Baja","Requiere aislamiento e identificacion de laboratorio.")
agregar("W11","trigo","Mancha foliar por Curvularia",["lab_curvularia"],"Baja","Requiere aislamiento e identificacion de laboratorio.")
agregar("W12","trigo","Fusariosis o roña de la espiga (Fusarium spp.)",["espigas_blancas_rosadas","residuos_cosecha"],"Alta","Solicitar analisis de micotoxinas en el grano; el aspecto visual no basta.")
agregar("W13","trigo","Punta negra",["extremo_grano_negro"],"Media","Inspeccionar el grano y confirmar el agente si se requiere.")
agregar("W14","trigo","Carbon parcial (Tilletia indica)",["parte_grano_esporas_negras"],"Media","Revisar el grano y considerar el tipo de trigo y la region.")
agregar("W15","trigo","Carbon volador (Ustilago tritici)",["espiga_masa_esporas_oscuras"],"Alta","Retirar y evaluar espigas afectadas siguiendo orientacion fitosanitaria.")

# ---------------- MAIZ: M01-M47 ----------------
agregar("M01","maiz","Mancha cafe",["manchas_cloroticas_cafes","calor_humedad"],"Media")
agregar("M02","maiz","Mildiu velloso (cenicilla)",["clorosis_raya_enanismo_mazorca"],"Media")
agregar("M03","maiz","Roya (comun, polysora o tropical)",["pustulas_naranjas_cafes"],"Media")
agregar("M04","maiz","Borde blanco",["lesiones_borde_hoja"],"Baja")
agregar("M05","maiz","Complejo mancha de asfalto",["puntos_negros_elevados"],"Media")
agregar("M06","maiz","Tizon foliar por turcicum",["lesiones_largas_elipticas","exceso_humedad"],"Media")
agregar("M07","maiz","Tizon foliar por maydis",["lesiones_rectangulares_alargadas","calor_humedad"],"Media")
agregar("M08","maiz","Mancha foliar por carbonum",["lesiones_pardas_ovaladas"],"Media")
agregar("M09","maiz","Antracnosis foliar",["manchas_ovales_borde_color"],"Media","Vigilar tambien el tallo.")
agregar("M10","maiz","Tizon amarillo",["lesiones_paralelas_nervaduras"],"Media")
agregar("M11","maiz","Mancha bandeada",["lesiones_concentricas_hojas_vainas"],"Media","Vigilar posible pudricion de mazorca.")
agregar("M12","maiz","Otras manchas foliares",["manchas_no_clasificadas"],"Baja")
agregar("M13","maiz","Pudricion de tallo por Pythium",["pudricion_acuosa_entrenudos","exceso_humedad"],"Media")
agregar("M14","maiz","Pudricion por Gibberella o Fusarium",["marchitez_medula_acame"],"Media")
agregar("M15","maiz","Carbon de la espiga",["espigas_mazorcas_masas_negras"],"Media")
agregar("M16","maiz","Falso carbon de la espiga",["flores_masculinas_afectadas"],"Media")
agregar("M17","maiz","Necrosis vascular y marchitez tardia",["haces_vasculares_oscuros"],"Media")
agregar("M18","maiz","Pudricion de tallo por antracnosis",["lesiones_negras_tallo_marchitez"],"Media")
agregar("M19","maiz","Pudricion carbonosa del tallo",["tallo_negro_esclerocios","sequía_calor"],"Media")
agregar("M20","maiz","Pudricion por Botryodiplodia",["medula_desgarrada_oscura","calor_humedad"],"Media")
agregar("M21","maiz","Pudricion por Stenocarpella",["tallo_debil_quebrado","exceso_humedad"],"Media")
agregar("M22","maiz","Penicillium",["moho_azul_verdoso_granos"],"Media")
agregar("M23","maiz","Aspergillus",["moho_verde_amarillo_negro_mazorca"],"Media","Evitar consumo sin evaluacion; existe riesgo de aflatoxinas.")
agregar("M24","maiz","Fusarium o Gibberella",["moho_rosa_blanco_mazorca"],"Media","Existe riesgo de micotoxinas; solicitar analisis del grano.")
agregar("M25","maiz","Cornezuelo o diente de caballo",["granos_esclerocios_duros"],"Media","Los alcaloides pueden ser toxicos; no destinar a consumo sin evaluacion.")
agregar("M26","maiz","Pudricion carbonosa de mazorca",["granos_secos_puntos_negros"],"Media")
agregar("M27","maiz","Nigrospora",["mazorca_momificada_ligera"],"Media")
agregar("M28","maiz","Pudricion gris de mazorca",["moho_gris_oscuro_mazorca_negra"],"Media")
agregar("M29","maiz","Carbon comun",["agallas_esporas_negras"],"Media")
agregar("M30","maiz","Pudricion negra del grano (Botryodiplodia)",["granos_negros_brillantes"],"Media")
agregar("M31","maiz","Cephalosporium",["rayas_blancas_pericarpio"],"Media")
agregar("M32","maiz","Hormodendrum",["mazorca_oscura_ligera"],"Baja")
agregar("M33","maiz","Stenocarpella",["mazorca_blanca_mucho_moho"],"Media","Considerar posible presencia de micotoxinas.")
agregar("M34","maiz","Pudricion bacteriana del tallo",["tallo_oscuro_olor_mal"],"Media")
agregar("M35","maiz","Marchitez de Stewart",["lesiones_amarillas_marchitez_enanismo","insectos_vectores"],"Media")
agregar("M36","maiz","Rayado foliar bacteriano",["rayas_largas_hojas","calor_humedad"],"Media")
agregar("M37","maiz","Enanismo clorotico (MCDV)",["clorosis_general_poco_crecimiento"],"Media")
agregar("M38","maiz","Moteado clorotico (MCMV)",["bandas_cloroticas_amplias"],"Media")
agregar("M39","maiz","Mosaico MDMV o SCMV",["mosaicos_verdes_amarillos_esterilidad"],"Media")
agregar("M40","maiz","Necrosis letal del maiz (MLN)",["muerte_cerca_floracion"],"Media")
agregar("M41","maiz","Mosaico I del maiz (MMV)",["rayado_intenso_enanismo"],"Media")
agregar("M42","maiz","Virus bandeado del maiz",["bandas_cloroticas_bajo_rendimiento"],"Media")
agregar("M43","maiz","Virus del rayado del maiz",["rayas_amarillas_discontinuas"],"Media")
agregar("M44","maiz","Enanismo rugoso",["achaparramiento_mazorcas_pequenas"],"Media")
agregar("M45","maiz","Virus del rayado fino",["rayas_finas_cloroticas"],"Media")
agregar("M46","maiz","Enanismo arbustivo",["muchos_macollos_plantas_rojizas"],"Media")
agregar("M47","maiz","Achaparramiento del maiz",["hojas_rojizas_entrenudos_cortos"],"Media")

# ---------------- MOTOR DE INFERENCIA ----------------
class MotorInferencia:
    def __init__(self, reglas):
        self.reglas = reglas
        self.memoria_trabajo: Dict[str, Optional[bool]] = {}
        self.traza = []

    def preguntar_hecho(self, hecho):
        """Obtiene un hecho y lo almacena en memoria de trabajo."""
        if hecho in self.memoria_trabajo:
            return self.memoria_trabajo[hecho]

        pregunta = PREGUNTAS.get(hecho, f"¿Se cumple la condicion: {hecho}?")
        while True:
            respuesta = input(pregunta + " (s/n/no se): ").strip().lower()
            if respuesta in ("s", "si", "sí", "1", "verdadero"):
                valor = True
                break
            elif respuesta in ("n", "no", "0", "falso"):
                valor = False
                break
            elif respuesta in ("no se", "nose", "ns", "?"):
                valor = None
                break
            else:
                print("Respuesta no valida. Escribe s, n o 'no se'.")
        self.memoria_trabajo[hecho] = valor
        return valor

    def resolver_hecho(self, hecho):
        """Submeta de la resolucion SLD: intenta demostrar un hecho."""
        valor = self.preguntar_hecho(hecho)
        self.traza.append(f"Hecho consultado: {hecho} = {valor}")
        return valor is True

    def resolver_meta(self, regla):
        """
        Encadenamiento hacia atras:
        la meta es demostrar una enfermedad.
        Cada condicion de la regla se convierte en una submeta.
        La regla se satisface si todas sus submetas son verdaderas.
        """
        self.traza.append(f"Meta: demostrar {regla.enfermedad} mediante {regla.codigo}")
        resultados = []
        for condicion in regla.condiciones:
            resultados.append(self.resolver_hecho(condicion))
            if not resultados[-1]:
                self.traza.append(f"Regla {regla.codigo} no demostrada.")
                return False
        self.traza.append(f"Regla {regla.codigo} demostrada.")
        return all(resultados)

    def consultar(self, cultivo):
        """Consulta principal: busca todas las enfermedades del cultivo."""
        resultados = []
        reglas_cultivo = [r for r in self.reglas if r.cultivo == cultivo]
        print(f"\nSe evaluaran {len(reglas_cultivo)} reglas para {cultivo.upper()}.")
        for regla in reglas_cultivo:
            print(f"\n--- Consulta {regla.codigo}: {regla.enfermedad} ---")
            if self.resolver_meta(regla):
                resultados.append(regla)
        return resultados

# ---------------- CLAUSULAS DE HORN Y METARREGLAS ----------------
# Forma logica: condicion1 AND condicion2 -> enfermedad.
# En Prolog seria: enfermedad :- condicion1, condicion2.
METARREGLAS = [
    ("G1 Infeccion mixta", "Si se observan lesiones de formas distintas en una hoja, considerar mas de un hongo."),
    ("G2 Los virus no se curan", "Si se sospecha un virus, manejar vectores, higiene, plantas infectadas y variedades resistentes; no existe cura antiviral indicada en el documento."),
    ("G3 Virus por contacto", "Si se trata de ToBRFV o PepMV, desinfectar manos, herramientas y ropa y usar semilla sana."),
    ("G4 Virus transmitidos por insectos", "Si se trata de TYLCV o ToMarV, vigilar mosca blanca; si es TSWV, vigilar trips; controlar tambien malezas hospederas."),
    ("G5 Riesgo en trigo", "Si hay labranza minima, monocultivo o residuos de cosecha, aumenta el riesgo de manchas foliares, fusariosis y pudriciones de raiz."),
    ("G6 Riesgo en maiz", "Si el clima es calido y humedo, aumenta el riesgo de manchas foliares, mildius y pudriciones de tallo."),
]

def mostrar_resultados(resultados, motor):
    print("\n" + "=" * 62)
    print("RESULTADOS DEL MOTOR DE INFERENCIA")
    print("=" * 62)
    if not resultados:
        print("No se pudo demostrar ninguna regla con las respuestas proporcionadas.")
        print("Esto no significa que la planta este sana: puede haber sintomas no contemplados.")
    else:
        for r in resultados:
            print(f"\n[{r.codigo}] {r.enfermedad}")
            print(f"Confianza documental: {r.confianza}")
            print(f"Condiciones que coincidieron: {', '.join(r.condiciones)}")
            print(f"Orientacion: {r.recomendacion}")
    print("\nNOTA: resultado orientativo; no sustituye un diagnostico de laboratorio.")
    print("\nMEMORIA DE TRABAJO:")
    for hecho, valor in motor.memoria_trabajo.items():
        etiqueta = "VERDADERO" if valor is True else "FALSO" if valor is False else "DESCONOCIDO"
        print(f" - {hecho}: {etiqueta}")

def main():
    print("=" * 62)
    print("SISTEMA EXPERTO: ENFERMEDADES DE TOMATE, TRIGO Y MAIZ")
    print("=" * 62)
    print("Selecciona el cultivo que deseas evaluar:")
    print("1. Tomate")
    print("2. Trigo")
    print("3. Maiz")
    opcion = input("Escribe 1, 2 o 3: ").strip()
    cultivos = {"1": "tomate", "2": "trigo", "3": "maiz"}
    if opcion not in cultivos:
        print("Opcion no valida.")
        return

    cultivo = cultivos[opcion]
    motor = MotorInferencia(REGLAS)
    resultados = motor.consultar(cultivo)
    mostrar_resultados(resultados, motor)

    print("\nMETARREGLAS GENERALES DEL SISTEMA:")
    for nombre, explicacion in METARREGLAS:
        print(f"{nombre}: {explicacion}")

    print("\nTRAZA DE INFERENCIA (resumen):")
    for paso in motor.traza:
        print(" - " + paso)




# ============================================================
# VERSION MEJORADA: LOGICA Y/O + RESOLUCION SLD REAL
# ============================================================
# Cada alternativa representa una clausula de Horn independiente.
# Dentro de una alternativa, todas las condiciones se unen con AND.
# Entre alternativas se aplica OR (el motor prueba una y, si falla,
# retrocede y prueba la siguiente).

# Preguntas adicionales y precisiones para reflejar las reglas del PDF.
PREGUNTAS.update({
    "pudricion_hojas_flores_frutos": "¿Hay pudricion en hojas, flores o frutos recien cuajados?",
    "heridas_planta": "¿La planta presenta heridas?",
    "humedad_alta": "¿La humedad relativa del cultivo es alta?",
    "temperaturas_bajas": "¿Se presentan temperaturas bajas o ambiente fresco?",
    "hojas_viejas_anillos_y_halo": "¿Las hojas viejas tienen manchas cafe oscuras con anillos negros concentricos y halo amarillo?",
    "fruto_lesion_hundida_caliz": "¿El fruto tiene una lesion oscura, correosa y hundida cerca del caliz?",
    "hoja_halo_amarillo": "¿Las hojas presentan lesiones con halo amarillo?",
    "manchas_envés_pecas_negras_fruto_sano": "¿Hay pecas negras agrupadas en el enves de las hojas y el fruto permanece sano?",
    "manchas_v_venas_oscuras": "¿Hay lesiones amarillas en forma de V y venas oscuras?",
    "manchas_aceitosas_oscuras_sin_anillos": "¿Hay manchas oscuras aceitosas sin anillos concentricos?",
    "fruto_pudricion_blanda_casi_completa": "¿El fruto esta blando y podrido casi por completo, no solo cerca del pedunculo?",
    "micelio_grueso_olor_fermentacion": "¿La pudricion presenta micelio grueso y olor leve a fermentacion?",
    "lesiones_aceitosas_micelio_cremoso": "¿Hay lesiones aceitosas y acuosas con micelio cremoso en las heridas del fruto?",
    "manchas_o_tizones_trigo_riego_bajio": "¿El trigo de riego de El Bajio presenta manchas o tizones foliares?",
    "lab_fusarium_proliferatum_trigo": "¿El laboratorio aislo Fusarium proliferatum de manchas foliares de trigo de riego?",
    "lab_fusarium_moniliforme_trigo": "¿El laboratorio aislo Fusarium moniliforme de manchas foliares de trigo de riego?",
    "tizon_foliar_trigo_riego": "¿Hay tizones foliares en trigo de riego?",
    "lab_curvularia_trigo": "¿El laboratorio aislo Curvularia de las manchas o tizones foliares?",
    "pustulas_amarillas_lineales": "¿Hay pustulas amarillas alineadas en filas sobre hojas o glumas?",
    "pustulas_rojizas_tallos_vainas": "¿Hay pustulas alargadas y rojizas en tallos y vainas?",
    "puntos_negros_lineas_paralelas": "¿Las manchas de las hojas contienen puntos negros en lineas paralelas?",
    "manchas_glumas_nudos_hojas_puntos": "¿Hay manchas en glumas, nudos y hojas con puntos negros o rosados dispersos?",
    "halo_amarillo_punto_oscuro_rastrojo": "¿Hay manchas necroticas con halo amarillo y punto oscuro central, y queda rastrojo de trigo?",
    "manchas_foliares_y_dano_otras_partes": "¿Hay manchas foliares y tambien daño en corona, raices o espigas?",
    "espigas_blancas_rosadas_residuos": "¿Las espigas estan blancas o rosadas despues de floracion y hay residuos de cosecha?",
    "grano_extremo_ennegrecido": "¿Un extremo del grano esta ennegrecido?",
    "grano_parcial_esporas_negras": "¿Solo una parte del grano contiene esporas negras?",
    "espiga_masa_esporas_oscuras": "¿La espiga entera se convirtio en una masa de esporas oscuras?",
    "manchas_cloroticas_cafes_calor_humedad": "¿Hay manchas cloroticas y cafes en hojas, vainas y tallos, con clima calido y humedo?",
    "lesiones_largas_elipticas_humedad": "¿Hay lesiones largas y elipticas en un ambiente humedo?",
    "lesiones_rectangulares_calor_humedad": "¿Hay lesiones rectangulares o alargadas con clima calido y humedo?",
    "tallo_negro_esclerocios_sequia_calor": "¿Hay tallo negro con esclerocios durante sequia y calor?",
    "medula_desgarrada_oscura_calor_humedad": "¿La medula esta desgarrada y oscura en clima calido y humedo?",
    "tallo_debil_quebradizo_humedad": "¿El tallo esta debilitado y se quiebra en ambiente humedo?",
    "rayas_largas_hojas_calor_humedad": "¿Hay rayas largas en las hojas con clima calido y humedo?",
})

# Se agregan las alternativas logicas respetando las expresiones del documento.
# Formato: codigo: [ [hecho1, hecho2], [hecho3] ]
# AND = elementos de una misma lista; OR = listas alternativas.
ALTERNATIVAS_REGLAS = {
    # T01: (chancros OR pudricion) AND (heridas OR humedad alta OR frio)
    "T01": [
        ["chancros_tallo", "heridas_planta"],
        ["chancros_tallo", "humedad_alta"],
        ["chancros_tallo", "temperaturas_bajas"],
        ["pudricion_hojas_flores_frutos", "heridas_planta"],
        ["pudricion_hojas_flores_frutos", "humedad_alta"],
        ["pudricion_hojas_flores_frutos", "temperaturas_bajas"],
    ],
    # T02: (anillos AND halo) OR lesion hundida en fruto junto al caliz.
    "T02": [["manchas_anillos_hojas_viejas", "halo_amarillo_hojas"], ["fruto_lesion_hundida_caliz"]],
    # T10: lesion hundida en fruto OR lesion foliar con halo amarillo.
    "T10": [["manchas_hundidas_fruto"], ["hoja_halo_amarillo"]],
    # T13: pudricion casi completa + rasgo que orienta a Rhizopus.
    "T13": [["fruto_pudricion_blanda_casi_completa", "micelio_grueso_olor_fermentacion"]],
    # T14: pudricion casi completa + lesiones aceitosas y micelio cremoso.
    "T14": [["fruto_pudricion_blanda_casi_completa", "lesiones_aceitosas_micelio_cremoso"]],
    # T17: lesion en V con venas oscuras OR manchas aceitosas sin anillos.
    "T17": [["manchas_v_venas_oscuras"], ["manchas_aceitosas_oscuras_sin_anillos"]],
    # W08: la fuente no aporta sintomas propios; contexto geografico y tipo de cultivo.
    "W08": [["manchas_o_tizones_trigo_riego_bajio"]],
    "W09": [["lab_fusarium_proliferatum_trigo"]],
    "W10": [["lab_fusarium_moniliforme_trigo"]],
    "W11": [["tizon_foliar_trigo_riego", "lab_curvularia_trigo"]],
    "W12": [["espigas_blancas_rosadas_residuos"]],
    "W13": [["grano_extremo_ennegrecido"]],
    "W14": [["grano_parcial_esporas_negras"]],
    "W15": [["espiga_masa_esporas_oscuras"]],
    # M01, M06, M07, M19-M21 y M36 requieren tambien el contexto ambiental indicado.
    "M01": [["manchas_cloroticas_cafes_calor_humedad"]],
    "M06": [["lesiones_largas_elipticas_humedad"]],
    "M07": [["lesiones_rectangulares_calor_humedad"]],
    "M19": [["tallo_negro_esclerocios_sequia_calor"]],
    "M20": [["medula_desgarrada_oscura_calor_humedad"]],
    "M21": [["tallo_debil_quebradizo_humedad"]],
    "M36": [["rayas_largas_hojas_calor_humedad"]],
}

# Preguntas nuevas que sustituyen claves demasiado generales de reglas concretas.
# Se conservan las preguntas antiguas para no romper el resto del programa.

@dataclass
class ClausulaHorn:
    cabeza: tuple
    cuerpo: list
    codigo_regla: str


def es_variable(x):
    return isinstance(x, str) and x.startswith("?")


def aplicar_sustitucion(termino, sustitucion):
    while es_variable(termino) and termino in sustitucion:
        nuevo = sustitucion[termino]
        if nuevo == termino:
            break
        termino = nuevo
    if isinstance(termino, tuple):
        return tuple(aplicar_sustitucion(x, sustitucion) for x in termino)
    return termino


def unificar(a, b, sustitucion=None):
    """Unificacion de terminos para la resolucion SLD."""
    if sustitucion is None:
        sustitucion = {}
    a = aplicar_sustitucion(a, sustitucion)
    b = aplicar_sustitucion(b, sustitucion)
    if a == b:
        return sustitucion
    if es_variable(a):
        nueva = dict(sustitucion)
        nueva[a] = b
        return nueva
    if es_variable(b):
        nueva = dict(sustitucion)
        nueva[b] = a
        return nueva
    if isinstance(a, tuple) and isinstance(b, tuple) and len(a) == len(b):
        actual = dict(sustitucion)
        for x, y in zip(a, b):
            actual = unificar(x, y, actual)
            if actual is None:
                return None
        return actual
    return None


class MotorInferencia:
    """Motor con memoria de trabajo y resolucion SLD con retroceso."""
    def __init__(self, reglas):
        self.reglas = reglas
        self.memoria_trabajo = {}
        self.traza = []
        self.clausulas = []
        for regla in reglas:
            alternativas = ALTERNATIVAS_REGLAS.get(regla.codigo, [regla.condiciones])
            # Cada alternativa se convierte en una clausula Horn.
            for numero, alternativa in enumerate(alternativas, start=1):
                cabeza = ("enfermedad", regla.codigo)
                cuerpo = [("hecho", hecho) for hecho in alternativa]
                self.clausulas.append(ClausulaHorn(cabeza, cuerpo, regla.codigo))

    def preguntar_hecho(self, hecho):
        if hecho in self.memoria_trabajo:
            return self.memoria_trabajo[hecho]
        pregunta = PREGUNTAS.get(hecho, f"¿Se cumple esta condicion: {hecho.replace('_', ' ')}?")
        while True:
            respuesta = input(pregunta + " (s/n/no se): ").strip().lower()
            if respuesta in ("s", "si", "sí", "1", "verdadero"):
                valor = True
                break
            if respuesta in ("n", "no", "0", "falso"):
                valor = False
                break
            if respuesta in ("no se", "nose", "ns", "?"):
                valor = None
                break
            print("Respuesta no valida. Escribe s, n o 'no se'.")
        self.memoria_trabajo[hecho] = valor
        return valor

    def resolver_sld(self, metas, sustitucion=None, profundidad=0):
        """Resuelve una lista de metas. Prueba clausulas y retrocede si fallan."""
        if sustitucion is None:
            sustitucion = {}
        if not metas:
            return sustitucion
        if profundidad > 100:
            self.traza.append("Limite de profundidad alcanzado.")
            return None

        meta_actual = aplicar_sustitucion(metas[0], sustitucion)
        metas_restantes = metas[1:]

        # Los hechos se consultan al usuario y se convierten en hechos base.
        if meta_actual[0] == "hecho":
            clave = meta_actual[1]
            valor = self.preguntar_hecho(clave)
            self.traza.append(f"SLD: se consulta {clave} -> {valor}")
            if valor is True:
                return self.resolver_sld(metas_restantes, sustitucion, profundidad + 1)
            self.traza.append(f"SLD: falla la submeta {clave}; se activa el retroceso.")
            return None

        # Resolucion de una meta derivada: intenta cada clausula compatible.
        candidatas = [c for c in self.clausulas if c.cabeza[0] == meta_actual[0]]
        for clausula in candidatas:
            nueva_sustitucion = unificar(meta_actual, clausula.cabeza, dict(sustitucion))
            if nueva_sustitucion is None:
                continue
            self.traza.append(f"SLD: unificacion con clausula {clausula.codigo_regla}.")
            nuevas_metas = [aplicar_sustitucion(m, nueva_sustitucion) for m in clausula.cuerpo] + metas_restantes
            resultado = self.resolver_sld(nuevas_metas, nueva_sustitucion, profundidad + 1)
            if resultado is not None:
                return resultado
            self.traza.append(f"SLD: retroceso; se prueba otra alternativa para {meta_actual}.")
        return None

    def resolver_meta(self, regla):
        meta = ("enfermedad", regla.codigo)
        self.traza.append(f"META: demostrar {regla.enfermedad} ({regla.codigo}).")
        resultado = self.resolver_sld([meta])
        if resultado is not None:
            self.traza.append(f"META DEMOSTRADA: {regla.codigo}.")
            return True
        self.traza.append(f"META NO DEMOSTRADA: {regla.codigo}.")
        return False

    def consultar(self, cultivo):
        resultados = []
        reglas_cultivo = [r for r in self.reglas if r.cultivo == cultivo]
        print(f"\nSe evaluaran {len(reglas_cultivo)} reglas para {cultivo.upper()}.")
        for regla in reglas_cultivo:
            print(f"\n--- Consulta {regla.codigo}: {regla.enfermedad} ---")
            if self.resolver_meta(regla):
                resultados.append(regla)
        return resultados


def mostrar_resultados(resultados, motor):
    print("\n" + "=" * 66)
    print("RESULTADOS DEL MOTOR DE INFERENCIA SLD")
    print("=" * 66)
    if not resultados:
        print("No se demostro ninguna regla con las respuestas proporcionadas.")
        print("Esto no significa que la planta este sana; pueden existir sintomas no contemplados.")
    else:
        for regla in resultados:
            print(f"\n[{regla.codigo}] {regla.enfermedad}")
            print(f"Confianza documental: {regla.confianza}")
            alternativas = ALTERNATIVAS_REGLAS.get(regla.codigo, [regla.condiciones])
            print("Condiciones logicas (OR entre alternativas; AND dentro de cada alternativa):")
            for i, alternativa in enumerate(alternativas, start=1):
                nombres = [PREGUNTAS.get(x, x.replace('_', ' ')) for x in alternativa]
                print(f"  Alternativa {i}: " + " Y ".join(nombres))
            print(f"Orientacion: {regla.recomendacion}")
    print("\nAVISO: resultado orientativo; no sustituye un diagnostico de laboratorio.")
    print("\nMEMORIA DE TRABAJO:")
    for hecho, valor in motor.memoria_trabajo.items():
        etiqueta = "VERDADERO" if valor is True else "FALSO" if valor is False else "DESCONOCIDO"
        print(f" - {hecho}: {etiqueta}")


def main():
    print("=" * 66)
    print("SISTEMA EXPERTO AGRICOLA: TOMATE, TRIGO Y MAIZ")
    print("Motor de inferencia con clausulas de Horn y resolucion SLD")
    print("=" * 66)
    print("1. Tomate\n2. Trigo\n3. Maiz")
    opcion = input("Selecciona el cultivo (1, 2 o 3): ").strip()
    cultivos = {"1": "tomate", "2": "trigo", "3": "maiz"}
    if opcion not in cultivos:
        print("Opcion no valida.")
        return
    motor = MotorInferencia(REGLAS)
    resultados = motor.consultar(cultivos[opcion])
    mostrar_resultados(resultados, motor)
    print("\nMETARREGLAS GENERALES:")
    for nombre, explicacion in METARREGLAS:
        print(f"{nombre}: {explicacion}")
    print("\nTRAZA DE RESOLUCION SLD:")
    for paso in motor.traza:
        print(" - " + paso)



# ============================================================
# MODO RAPIDO: SOLO CINCO PREGUNTAS POR CULTIVO
# Se conservan todas las reglas originales como base de conocimiento.
# Las cinco preguntas sirven para filtrar familias de enfermedades.
# El resultado es una lista de posibilidades, no un diagnostico confirmado.
# ============================================================

PREGUNTAS_RAPIDAS = {
    "tomate": [
        ("hojas", "¿Observas manchas, polvillo, moho, mosaicos o deformaciones en las hojas?"),
        ("tallo_raiz", "¿El tallo o la raiz presentan heridas, manchas oscuras, pudricion o marchitez?"),
        ("fruto_mazorca", "¿Los frutos presentan manchas, arrugas, pudricion o maduracion irregular?"),
        ("virus", "¿La planta presenta amarillamiento, hojas enrolladas, enanismo o crecimiento deformado?"),
        ("esporas", "¿Observas polvo, moho, micelio o pequeñas estructuras de hongos?"),
    ],
    "trigo": [
        ("hojas", "¿Las hojas presentan manchas, rayas, puntos negros o lesiones?"),
        ("tallo_raiz", "¿Los tallos, nudos o raices presentan manchas, pudricion o debilitamiento?"),
        ("fruto_mazorca", "¿Las espigas o los granos presentan manchas, ennegrecimiento o deformaciones?"),
        ("virus", "¿El cultivo presenta amarillamiento general, enanismo o crecimiento anormal?"),
        ("esporas", "¿Observas pustulas anaranjadas, amarillas, rojizas o masas de esporas oscuras?"),
    ],
    "maiz": [
        ("hojas", "¿Las hojas presentan manchas, rayas, lesiones o puntos negros?"),
        ("tallo_raiz", "¿El tallo o la raiz presentan pudricion, manchas oscuras, marchitez o quiebre?"),
        ("fruto_mazorca", "¿La mazorca o los granos presentan moho, pudricion, manchas o deformaciones?"),
        ("virus", "¿La planta presenta mosaicos, rayas amarillas, clorosis, enanismo o deformaciones?"),
        ("esporas", "¿Observas pustulas, agallas, polvo o masas negras de esporas?"),
    ],
}


def categoria_de_hecho(hecho):
    """Asigna cada condicion a la familia de sintomas mas relevante."""
    k = hecho.lower()
    # Primero sintomas sistemicos/virales para evitar clasificar "mazorca deformada" como fruto.
    if any(x in k for x in ("virus", "mosaico", "clorosis", "enanismo", "rayado", "hojas_enrolladas", "necrosis_punta", "marchitez_descendente")):
        return "virus"
    if any(x in k for x in ("laboratorio", "lab_")):
        return "laboratorio"
    if any(x in k for x in ("pustula", "esporas", "agallas", "micelio", "moho", "polvo_blanco", "carbon")):
        return "esporas"
    if any(x in k for x in ("tallo", "raiz", "medula", "entrenudo", "vasos", "acame", "cuello")):
        return "tallo_raiz"
    if any(x in k for x in ("espiga", "grano", "mazorca", "fruto", "caliz", "semilla", "pericarpio")):
        return "fruto_mazorca"
    if any(x in k for x in ("hoja", "mancha", "lesion", "pecas", "halo", "rayas")):
        return "hojas"
    return "hojas"



def preguntar_cinco(cultivo, motor):
    """Hace exactamente cinco preguntas generales y guarda las respuestas."""
    respuestas = {}
    print("\nRESPONDE LAS SIGUIENTES CINCO PREGUNTAS.")
    print("Usa s = si, n = no, ns = no se.\n")
    for categoria, pregunta in PREGUNTAS_RAPIDAS[cultivo]:
        while True:
            r = input(pregunta + " (s/n/ns): ").strip().lower()
            if r in ("s", "si", "sí", "1"):
                respuestas[categoria] = True
                break
            elif r in ("n", "no", "0"):
                respuestas[categoria] = False
                break
            elif r in ("ns", "no se", "nose", "?"):
                respuestas[categoria] = None
                break
            else:
                print("Respuesta no valida. Escribe s, n o ns.")
        motor.memoria_trabajo["filtro_" + categoria] = respuestas[categoria]
    return respuestas


def consultar_rapido(self, cultivo):
    """Filtra las reglas usando cinco respuestas y calcula coincidencias generales."""
    respuestas = preguntar_cinco(cultivo, self)
    categorias_positivas = {c for c, valor in respuestas.items() if valor is True}
    resultados = []
    reglas_cultivo = [r for r in self.reglas if r.cultivo == cultivo]

    for regla in reglas_cultivo:
        alternativas = ALTERNATIVAS_REGLAS.get(regla.codigo, [regla.condiciones])
        hechos = [h for alternativa in alternativas for h in alternativa]
        categorias = {categoria_de_hecho(h) for h in hechos}
        coincidencias = categorias & categorias_positivas
        if coincidencias:
            # Puntuacion de filtro, no probabilidad clinica/agronomica.
            puntuacion = len(coincidencias) / max(1, len(categorias))
            resultados.append((regla, puntuacion, sorted(coincidencias)))
            self.traza.append(
                f"Filtro rapido: {regla.codigo}; categorias coincidentes: {', '.join(sorted(coincidencias))}."
            )

    resultados.sort(key=lambda x: (x[1], len(x[2])), reverse=True)
    return resultados


MotorInferencia.consultar = consultar_rapido


def obtener_orientacion(regla):
    """Devuelve medidas practicas de manejo sin recomendar quimicos ni dosis."""
    orientaciones_maiz = {
        "M01": "Retira los restos de plantas muy afectados, evita mantener el follaje mojado por periodos largos y mejora la ventilacion entre plantas.",
        "M02": "Retira plantas muy afectadas cuando sea viable, controla malezas hospederas y revisa si hay insectos que puedan transmitir la enfermedad.",
        "M03": "Monitorea la aparicion de pustulas en varias zonas del cultivo y evita mover material vegetal infectado a parcelas sanas.",
        "M04": "Marca las hojas afectadas y vigila si las lesiones aumentan; evita confundir este daño con tizones mas importantes.",
        "M05": "Retira residuos infectados despues de la cosecha, rota cultivos cuando sea posible y evita dejar rastrojo enfermo en la superficie.",
        "M06": "Reduce la humedad prolongada del follaje, favorece la circulacion de aire y maneja los residuos de cosecha infectados.",
        "M07": "Evita el exceso de humedad en el follaje, revisa el avance de las lesiones y maneja los residuos vegetales afectados.",
        "M08": "Retira residuos vegetales muy afectados y revisa tambien las mazorcas para detectar si la enfermedad avanzo.",
        "M09": "Revisa hojas y tallos; elimina residuos infectados y evita causar heridas durante las labores del cultivo.",
        "M10": "Marca las plantas afectadas, revisa si las lesiones avanzan por las nervaduras y retira residuos infectados al terminar el ciclo.",
        "M11": "Inspecciona las mazorcas con frecuencia, retira las partes podridas y evita almacenar granos o mazorcas con moho.",
        "M12": "Registra la forma y ubicacion de las manchas, revisa varias plantas y evita aplicar tratamientos hasta distinguir la causa.",
        "M13": "Mejora el drenaje, evita encharcamientos y reduce el exceso de riego para que la base del tallo no permanezca mojada.",
        "M14": "Retira plantas caidas o muy podridas, mejora el drenaje y evita reutilizar residuos enfermos como material de siembra.",
        "M15": "Retira las espigas o mazorcas con masas de esporas antes de que se dispersen y limpia herramientas despues de usarlas.",
        "M16": "Retira con cuidado las flores afectadas y revisa otras plantas para detectar si el problema se esta extendiendo.",
        "M17": "Marca y retira plantas muy afectadas cuando sea posible; limpia herramientas y evita trasladar suelo o restos contaminados.",
        "M18": "Evita heridas en los tallos, retira plantas con pudricion avanzada y maneja los residuos afectados despues de la cosecha.",
        "M19": "Evita el estres por falta de agua, conserva una humedad adecuada del suelo y retira residuos de tallos enfermos.",
        "M20": "Reduce heridas y estres de las plantas, retira tallos podridos y evita dejar residuos infectados en la parcela.",
        "M21": "Evita daños mecanicos en los tallos, revisa el drenaje y retira plantas quebradas o con pudricion avanzada.",
        "M22": "Separa el grano con moho, controla insectos durante almacenamiento y guarda el grano limpio y seco.",
        "M23": "No consumas ni uses como alimento el grano sospechoso; mantenlo separado y solicita analisis por posible presencia de aflatoxinas.",
        "M24": "Separa las mazorcas afectadas y no destines el grano a consumo o alimento animal sin evaluar el riesgo de micotoxinas.",
        "M25": "Separa los granos con estructuras duras sospechosas y no los uses para consumo ni alimento animal sin evaluacion especializada.",
        "M26": "Retira mazorcas y granos dañados, seca correctamente la cosecha y almacena solo grano limpio y seco.",
        "M27": "Separa las mazorcas momificadas, evita almacenarlas con grano sano y limpia el area de almacenamiento.",
        "M28": "Retira mazorcas podridas y evita que entren en contacto con las sanas durante cosecha y almacenamiento.",
        "M29": "Retira las agallas antes de que se rompan y liberen esporas; limpia herramientas y elimina los residuos afectados.",
        "M30": "Separa los granos ennegrecidos, limpia el equipo de cosecha y almacena el grano sano en condiciones secas.",
        "M31": "Separa los granos sospechosos y revisa el lote antes de almacenarlo o mezclarlo con grano sano.",
        "M32": "Separa las mazorcas oscuras o ligeras y evita mezclarlas con la cosecha sana.",
        "M33": "Separa las mazorcas con abundante moho y solicita analisis del grano por posible presencia de micotoxinas.",
        "M34": "Retira plantas con tallos acuosos y mal olor, evita el exceso de riego y desinfecta herramientas despues de trabajar.",
        "M35": "Monitorea los insectos vectores, controla malezas hospederas y retira plantas muy afectadas para reducir fuentes de infeccion.",
        "M36": "Evita trabajar el cultivo cuando las plantas esten mojadas, limpia herramientas y retira residuos infectados.",
        "M37": "Revisa la presencia de insectos vectores y malezas, retira plantas muy afectadas y utiliza semilla sana en nuevas siembras.",
        "M38": "Vigila insectos vectores, elimina malezas hospederas y evita mover plantas sospechosas entre parcelas.",
        "M39": "Controla malezas e insectos vectores, retira plantas con sintomas severos y utiliza semilla sana.",
        "M40": "Marca las zonas afectadas, retira plantas muertas y revisa la presencia de insectos vectores y malezas hospederas.",
        "M41": "Vigila insectos vectores, controla malezas hospederas y retira plantas muy afectadas.",
        "M42": "Revisa la presencia de insectos vectores, controla malezas y evita trasladar plantas sospechosas a otras parcelas.",
        "M43": "Monitorea los insectos vectores y las malezas cercanas; retira plantas muy afectadas y usa semilla sana.",
        "M44": "Controla malezas e insectos vectores, elimina plantas muy afectadas y revisa el desarrollo de las mazorcas.",
        "M45": "Vigila insectos vectores, controla malezas hospederas y evita usar plantas sospechosas como material de propagacion.",
        "M46": "Retira plantas muy afectadas, controla malezas e insectos vectores y evita conservar residuos infectados.",
        "M47": "Monitorea insectos vectores y malezas hospederas; retira plantas muy afectadas y utiliza semilla sana."
    }
    if regla.codigo in orientaciones_maiz:
        return orientaciones_maiz[regla.codigo]
    return regla.recomendacion


def mostrar_resultados_rapidos(resultados, motor):
    print("\n" + "=" * 68)
    print("RESULTADOS DEL MOTOR DE INFERENCIA")
    print("=" * 68)
    if not resultados:
        print("Con las cinco respuestas no se identifico una familia de sintomas coincidente.")
        print("Revisa nuevamente la planta y compara los sintomas observados.")
    else:
        print("Enfermedades que conviene revisar primero:")
        for i, (regla, puntuacion, coincidencias) in enumerate(resultados[:8], start=1):
            print(f"\n{i}. [{regla.codigo}] {regla.enfermedad}")
            print(f"   Coincidencia del filtro: {puntuacion * 100:.0f}%")
            print(f"   Familias de sintomas: {', '.join(coincidencias)}")
            print(f"   Que puedes hacer: {obtener_orientacion(regla)}")
    print("\nConsejo: las medidas anteriores son preventivas y de manejo general. No apliques fungicidas, insecticidas ni otros productos sin identificar correctamente el problema y consultar la etiqueta o a un tecnico agricola.")


def main():
    """Permite realizar varias consultas seguidas sin reiniciar el programa."""
    cultivos = {"1": "tomate", "2": "trigo", "3": "maiz"}

    print("=" * 68)
    print("SISTEMA EXPERTO AGRICOLA: TOMATE, TRIGO Y MAIZ")
    print("Motor de inferencia con base de reglas SI-ENTONCES")
    print("Modo rapido: cinco preguntas por consulta")
    print("=" * 68)

    while True:
        print("\nSelecciona el cultivo que deseas consultar:")
        print("1. Tomate")
        print("2. Trigo")
        print("3. Maiz")

        while True:
            opcion = input("\nSelecciona el cultivo (1, 2 o 3): ").strip()
            if opcion in cultivos:
                break
            print("Opcion no valida. Elige 1, 2 o 3.")

        cultivo = cultivos[opcion]
        print(f"\nCultivo seleccionado: {cultivo.upper()}")

        # Se crea un motor nuevo en cada consulta para no mezclar respuestas
        # ni memoria de trabajo de un cultivo con el siguiente.
        motor = MotorInferencia(REGLAS)
        resultados = motor.consultar(cultivo)
        mostrar_resultados_rapidos(resultados, motor)

        total_reglas = len([r for r in REGLAS if r.cultivo == cultivo])
        print(f"\nSe conservaron {total_reglas} reglas de {cultivo} en la base de conocimientos.")

        while True:
            otra = input("\n¿Deseas consultar otra planta? (s/n): ").strip().lower()
            if otra in ("s", "si", "sí", "1"):
                continuar = True
                break
            elif otra in ("n", "no", "0"):
                continuar = False
                break
            else:
                print("Respuesta no valida. Escribe s para continuar o n para salir.")

        if not continuar:
            print("\nGracias por utilizar el Sistema Experto Agricola.")
            break


if __name__ == "__main__":
    main()


