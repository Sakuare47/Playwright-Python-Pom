from playwright.sync_api import Page, expect
import time

def test_003_contrat_emprest_2000(page, common_page, login_page, home_page, emprestimo_page) -> None:
    login_page.login("user1", "pass1") 
    home_page.acessar_menu("Empréstimos")
    emprestimo_page.selecionar_valor_emprestimo("2.000,00")
    emprestimo_page.clicar_contratar_emprestimo()
    common_page.assert_text("A transação foi concluída com sucesso. Você pode voltar para a página principal e continuar suas operações.")
    common_page.voltar_home()
    common_page.assert_text("R$ 7.000,00")
    home_page.acessar_menu("Ver Extrato")
    common_page.assert_text("Empréstimo contratado - R$ 2000,00")

