import streamlit as st
from PIL import Image # Importe a biblioteca Pillow para manipular imagens

# --- FUNÇÕES DE CÁLCULO ---

def calcular_nota_tecnologo(prova, pim, ava):
    """
    Calcula a nota para cursos Tecnólogos.
    Fórmula: (7 * Prova + 2 * PIM + 1 * AVA) / 10
    """
    return (7 * prova + 2 * pim + 1 * ava) / 10

def calcular_nota_bacharelado(prova, ava):
    """
    Calcula a nota para cursos de Bacharelado e Licenciatura.
    Fórmula: (9 * Prova + 1 * AVA) / 10
    """
    return (9 * prova + 1 * ava) / 10

# --- FUNÇÕES AUXILIARES ---

def validar_nota(nota, nome_avaliacao):
    """
    Valida se a nota está no intervalo correto (0-10).
    Retorna True se válida, False caso contrário.
    """
    if not 0 <= nota <= 10:
        st.error(f"❌ Erro: A nota de '{nome_avaliacao}' deve estar entre 0 e 10!")
        return False
    return True

# --- INTERFACE PRINCIPAL ---

def main():
    # Tente carregar sua imagem para usar como ícone
    try:
        # Substitua "seu_icone.png" pelo nome do seu arquivo de imagem
        # Certifique-se que o arquivo de imagem está na mesma pasta do script
        icone_pagina = Image.open("unip.jpeg")
    except FileNotFoundError:
        # Se não encontrar a imagem, usa o emoji como padrão
        icone_pagina = "🎓"

    # Configuração da página com o novo ícone
    st.set_page_config(
        page_title="Calculadora de Notas da Faculdade",
        page_icon=icone_pagina, # Usando a imagem carregada como ícone
        layout="centered"
    )

    # Título principal (removi o emoji daqui)
    st.title("Calculadora UNIP polo PIÚMA")
    st.markdown("Calcule sua média final para cursos **Tecnólogos**, **Bacharelado** e **Licenciatura**.")
    st.divider()

    # --- SELEÇÃO INICIAL ---
    st.header("1. Selecione seu curso e período")

    col_curso, col_periodo = st.columns(2)
    with col_curso:
        tipo_curso = st.selectbox(
            "**Qual o tipo do seu curso?**",
            ('Tecnólogo', 'Bacharelado / Licenciatura')
        )
    with col_periodo:
        periodo_ingresso = st.radio(
            "**Quando você ingressou na faculdade?**",
            ('Até 2022', 'A partir de 2023'),
            horizontal=True
        )
    st.divider()

    # --- ENTRADA DE NOTAS (DINÂMICA) ---
    st.header("2. Insira suas notas")

    nota_prova = nota_pim = nota_ava = None

    if tipo_curso == 'Tecnólogo':
        st.subheader("Notas para Tecnólogo")
        col1, col2, col3 = st.columns(3)
        with col1:
            nota_prova = st.number_input("Prova (0-10)", min_value=0.0, max_value=10.0, step=0.1, format="%.1f", key="prova_tec")
        with col2:
            nota_pim = st.number_input("PIM (0-10)", min_value=0.0, max_value=10.0, step=0.1, format="%.1f", key="pim_tec")
        with col3:
            nota_ava = st.number_input("AVA (0-10)", min_value=0.0, max_value=10.0, step=0.1, format="%.1f", key="ava_tec")

    else: # Bacharelado / Licenciatura
        st.subheader("Notas para Bacharelado / Licenciatura")
        col1, col2 = st.columns(2)
        with col1:
            nota_prova = st.number_input("Prova Presencial (0-10)", min_value=0.0, max_value=10.0, step=0.1, format="%.1f", key="prova_bac")
        with col2:
            nota_ava = st.number_input("Questionários AVA (0-10)", min_value=0.0, max_value=10.0, step=0.1, format="%.1f", key="ava_bac")

    st.divider()

    # --- BOTÃO E CÁLCULO ---
    col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
    with col_btn2:
        calcular = st.button("🧮 Calcular Média Final", type="primary", use_container_width=True)

    if calcular:
        notas_validas = True
        nota_final = 0

        # Validação das notas e cálculo da média
        if tipo_curso == 'Tecnólogo':
            if not (validar_nota(nota_prova, "Prova") and validar_nota(nota_pim, "PIM") and validar_nota(nota_ava, "AVA")):
                notas_validas = False
            else:
                nota_final = calcular_nota_tecnologo(nota_prova, nota_pim, nota_ava)
        else: # Bacharelado
            if not (validar_nota(nota_prova, "Prova Presencial") and validar_nota(nota_ava, "Questionários AVA")):
                notas_validas = False
            else:
                nota_final = calcular_nota_bacharelado(nota_prova, nota_ava)

        # Exibição do resultado se as notas forem válidas
        if notas_validas:
            st.divider()
            st.header(f"📋 Resultado ({tipo_curso})")

            # --- LÓGICA DE APROVAÇÃO ---
            if tipo_curso == 'Tecnólogo':
                if periodo_ingresso == 'Até 2022':
                    media_aprovacao = 5.7
                    if nota_final >= media_aprovacao:
                        st.success(f"## 🎉 Nota Final: {nota_final:.2f}")
                        st.success("## ✅ APROVADO!")
                        st.balloons()
                        st.markdown(f"**Parabéns! Você atingiu ou superou a média de aprovação ({media_aprovacao:.1f}).**")
                    else:
                        st.error(f"## 📉 Nota Final: {nota_final:.2f}")
                        st.error("## ❌ REPROVADO, VAI TER QUE FAZER EXAME!")
                        st.markdown(f"**Infelizmente você não atingiu a nota mínima para aprovação ({media_aprovacao:.1f}).**")

                else: # A partir de 2023
                    if nota_final >= 6.7:
                        st.success(f"## 🎉 Nota Final: {nota_final:.2f}")
                        st.success("## ✅ APROVADO!")
                        st.markdown(f"**Parabéns! Você atingiu ou superou a média de aprovação (6.7).**")
                    elif nota_final >= 5.0:
                        st.warning(f"## ⚠️ Nota Final: {nota_final:.2f}")
                        st.warning("## 📝 REPROVADO, VAI TER QUE FAZER O EXAME!")
                        st.markdown(f"**Sua nota foi inferior a 6.7, mas superior a 5.0. Você precisará fazer o exame final.**")
                    else:
                        st.error(f"## 📉 Nota Final: {nota_final:.2f}")
                        st.error("## ❌ REPROVADO, VAI TER QUE FAZER EXAME!")
                        st.markdown(f"**Infelizmente você não atingiu a nota mínima para ir para o exame (5.0).**")

            else: # Bacharelado / Licenciatura
                if periodo_ingresso == 'Até 2022':
                    media_aprovacao = 5.7
                    if nota_final >= media_aprovacao:
                        st.success(f"## 🎉 Nota Final: {nota_final:.2f}")
                        st.success("## ✅ APROVADO!")
                        st.balloons()
                        st.markdown(f"**Parabéns! Você atingiu ou superou a média de aprovação ({media_aprovacao:.1f}).**")
                    else:
                        st.warning(f"## ⚠️ Nota Final: {nota_final:.2f}")
                        st.warning("## 📝 REPROVADO, VAI TER QUE FAZER O EXAME!")
                        st.markdown(f"**Sua nota foi inferior a {media_aprovacao:.1f}. Você precisará fazer o exame final.**")
                else: # A partir de 2023
                    # REGRA ALTERADA: Aprovado >= 6.7
                    media_aprovacao = 6.7
                    if nota_final >= media_aprovacao:
                        st.success(f"## 🎉 Nota Final: {nota_final:.2f}")
                        st.success("## ✅ APROVADO!")
                        st.balloons()
                        st.markdown(f"**Parabéns! Você atingiu ou superou a média de aprovação ({media_aprovacao:.2f}).**")
                    else:
                        st.error(f"## 📉 Nota Final: {nota_final:.2f}")
                        st.error("## ❌ REPROVADO, VAI TER QUE FAZER O EXAME")
                        st.markdown(f"**Infelizmente você não atingiu a nota mínima para aprovação ({media_aprovacao:.2f}).**")
        else:
            st.warning("Por favor, corrija os erros nas notas para poder calcular.")

if __name__ == "__main__":
    main()