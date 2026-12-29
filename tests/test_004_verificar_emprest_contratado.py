from playwright.sync_api import Page, expect
import time

def test_004_verificar_emprest_contratado(page, common_page, login_page, home_page, emprestimo_page) -> None:
    login_page.login("user1", "pass1") 
    home_page.acessar_menu("Empréstimos")
    emprestimo_page.selecionar_valor_emprestimo("5.000,00")
    emprestimo_page.clicar_contratar_emprestimo()
    common_page.assert_text("A transação foi concluída com sucesso. Você pode voltar para a página principal e continuar suas operações.")
    common_page.voltar_home()
    common_page.assert_text("R$ 10.000,00")
    home_page.acessar_menu("Empréstimos")
    common_page.assert_text("Você já tem um empréstimo contratado em andamento. Novos empréstimos não estão disponíveis.")
    time.sleep(2)
    page.get_by_role("link", name="Voltar para Home").click()
    time.sleep(3)

