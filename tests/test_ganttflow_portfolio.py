"""Browser regression for the public standalone GanttFlow lab."""
import os
from urllib.parse import urljoin
from playwright.sync_api import expect, sync_playwright

URL = os.environ.get("GANTTFLOW_URL", "http://127.0.0.1:8765/ganttflow/")


def open_advanced(page):
    panel = page.locator("#lab-advanced")
    if not panel.evaluate("(el) => el.open"):
        panel.locator("summary").click()
    expect(page.locator("#lab-theme")).to_be_visible(timeout=5000)
    expect(page.locator("#lab-collapse")).to_be_visible(timeout=5000)


def assert_no_overflow(page, width):
    details = page.evaluate("""() => ({
        width: document.documentElement.scrollWidth,
        viewport: innerWidth,
        offenders: Array.from(document.querySelectorAll('body *')).filter(el => {
            const r = el.getBoundingClientRect();
            return r.width && r.right > innerWidth + 1 && !el.closest('.lab-scroll, .gf-scroll, .data-table');
        }).slice(0, 12).map(el => [el.tagName, el.id, String(el.className), Math.round(el.getBoundingClientRect().right)])
    })""")
    assert details["width"] <= width + 1, f"page overflow {width}: {details}"


def validate_portfolio(browser, width):
    page = browser.new_page(viewport={"width": width, "height": 900})
    errors = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.goto(urljoin(URL, "../"), wait_until="networkidle")
    featured = page.locator("#destaque")
    assert featured.locator(".gf-skill-grid article").count() == 3
    assert featured.locator(".gf-professional-metrics strong").all_inner_texts() == ["22", "5.000/5.000", "6", "3"]
    assert featured.locator('a[href="ganttflow/"]').count() == 1
    assert featured.locator('a[href="ganttflow/#demonstracao"]').count() == 1
    assert featured.locator('a[href="ganttflow/#evidencias"]').count() == 1
    assert page.locator(".hero-visual img").evaluate("(img) => img.complete && img.naturalWidth > 0")
    assert page.locator("#cases .case").count() == 6
    assert page.locator("#software .software-card").count() == 3
    for area, count in [("bi", 4), ("ae", 1), ("de", 1), ("all", 6)]:
        page.locator(f'[data-filter="{area}"]').click()
        assert page.locator("#cases .case:visible").count() == count
    assert_no_overflow(page, width)
    assert not errors, errors
    page.screenshot(path=f"ganttflow-test-output/portfolio-{width}.png", full_page=True)
    print(f"PASS Portfolio {width}px")
    page.close()


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for width in (1440, 768, 390, 320):
            page = browser.new_page(viewport={"width": width, "height": 900})
            errors = []
            page.on("pageerror", lambda exc: errors.append(str(exc)))
            page.goto(URL, wait_until="networkidle")
            hero = page.locator(".gf-commercial-hero")
            assert hero.locator("h1").inner_text() == "GanttFlow."
            assert hero.locator("a.btn.primary").get_attribute("href") == "#demonstracao"
            assert hero.locator("a.btn.secondary").get_attribute("href") == "#evidencias"
            assert hero.locator(".gf-preview-link img").evaluate("(img) => img.complete && img.naturalWidth > 0")
            assert "Comercialização em preparação" in hero.inner_text()
            assert hero.locator(".gf-hero-preview").evaluate("(el) => el.getBoundingClientRect().right <= window.innerWidth + 1")
            caps = page.locator("#produto")
            assert caps.locator(".gf-capability").count() == 6
            assert caps.locator(".gf-cap-outcome").count() == 6
            assert caps.locator(".gf-decision-copy a").get_attribute("href") == "#demonstracao"
            assert "não contém datas Actual" in caps.locator(".gf-cap-disclosure").inner_text()
            assert caps.locator(".gf-decision-metrics strong").all_inner_texts() == ["+10 dias", "47%", "2"]
            assert caps.locator(".gf-capability").evaluate_all("(els) => els.every(el => el.getBoundingClientRect().right <= innerWidth + 1 && el.scrollWidth <= el.clientWidth + 1)")
            assert caps.locator(".gf-decision-metrics").evaluate("(el) => el.scrollWidth <= el.clientWidth + 1")
            contact = page.locator("#contato")
            assert contact.locator(".gf-contact-card").count() == 3
            assert contact.locator(".gf-contact-card").evaluate_all("(els) => els.map(el => el.dataset.audience)") == ["clientes", "parceiros", "recrutadores"]
            assert contact.locator('a[href="https://www.linkedin.com/in/peruzini-rafael/"]').count() == 4
            assert contact.locator('a[href="../#sobre"]').count() == 1
            assert contact.locator("form").count() == 0
            assert page.locator('nav a[href="#contato"]').count() == 1
            assert page.locator('footer a[href="#contato"]').count() == 1
            assert contact.locator(".gf-contact-card").evaluate_all("(els) => els.every(el => el.getBoundingClientRect().right <= innerWidth + 1 && el.scrollWidth <= el.clientWidth + 1)")
            assert contact.locator(".gf-contact-shell").evaluate("(el) => el.scrollWidth <= el.clientWidth + 1")
            assert page.locator("#preco").count() == 1
            assert "R$ 40,00" in page.locator("#preco").inner_text()
            for legal in ("termos.html", "privacidade.html", "reembolso.html"):
                assert page.locator(f'footer a[href="{legal}"]').count() == 1
                assert page.request.get(urljoin(URL, legal)).ok
            advanced = page.locator("#lab-advanced")
            if width <= 720:
                assert not advanced.evaluate("(el) => el.open")
                assert page.locator("#lab-search").is_visible()
                assert page.locator("#lab-scale").is_visible()
                assert not page.locator("#lab-theme").is_visible()
                assert page.locator(".lab-scroll").evaluate("(el) => el.clientWidth - el.querySelector('.lab-left').offsetWidth >= 110")
                assert page.locator(".lab-kpis").evaluate("(el) => getComputedStyle(el).gridTemplateColumns.split(' ').length") == 3
                open_advanced(page)
                advanced.locator("summary").click()
                expect(page.locator("#lab-theme")).not_to_be_visible(timeout=5000)
                assert not advanced.evaluate("(el) => el.open")
            else:
                assert advanced.evaluate("(el) => el.open")
                assert page.locator(".lab-advanced-grid").evaluate("(el) => getComputedStyle(el).display") == "flex"
                assert page.locator(".lab-controls").evaluate("(el) => el.getBoundingClientRect().height < 200"), "desktop controls must remain compact"
            assert page.locator("#lab-count").inner_text() == "27"
            assert page.locator("#lab-leaves").inner_text() == "22"
            assert page.locator("#lab-milestones").inner_text() == "5"
            assert page.locator("#lab-variance").inner_text() == "+10 d"
            assert page.locator("#lab-progress").inner_text() == "47%"
            assert page.locator("#lab-delayed").inner_text() == "2"
            page.locator('[data-view="delayed"]').click()
            assert page.locator("#lab-delayed").inner_text() == "2"
            assert page.locator("#lab-count").inner_text() == "5"
            if width <= 720:
                assert not advanced.evaluate("(el) => el.open"), "closed options must persist through filters"
            page.locator('[data-view="milestones"]').click()
            assert page.locator("#lab-milestones").inner_text() == "5"
            page.locator("#lab-reset").click()
            open_advanced(page)
            page.locator("#lab-collapse").click()
            assert page.locator("#lab-count").inner_text() == "1"
            assert advanced.evaluate("(el) => el.open"), "options must stay open after collapse"
            expect(page.locator("#lab-expand")).to_be_visible(timeout=5000)
            page.locator("#lab-expand").click()
            assert page.locator("#lab-count").inner_text() == "27"
            page.locator("#lab-search").fill("Transformer Manufacturing")
            assert page.locator("#lab-count").inner_text() == "3"
            assert advanced.evaluate("(el) => el.open"), "options must stay open after search"
            page.locator('[data-task="124"] .lab-task').click()
            assert "Não fornecido" in page.locator("#lab-detail").inner_text()
            assert "Transformer Manufacturing" in page.locator("#lab-detail").inner_text()
            page.locator("#lab-reset").click()
            page.locator("#lab-scale").select_option("day")
            assert page.locator("#lab-chart").evaluate("(el) => el.classList.contains('day')")
            page.locator("#lab-focus").click()
            assert page.locator(".lab-scroll").evaluate("(el) => el.scrollLeft") > 0
            open_advanced(page)
            page.locator("#lab-theme").select_option("dark")
            assert page.locator(".lab-shell").get_attribute("data-theme") == "dark"
            page.locator("#lab-links").check()
            assert page.locator(".lab-link-overlay path").count() == 9
            assert advanced.evaluate("(el) => el.open"), "options must stay open after toggling links"
            page.locator("#lab-forecast").uncheck()
            assert page.locator(".lab-forecast").count() == 0
            page.locator("#lab-baseline").uncheck()
            assert page.locator(".lab-base").count() == 0
            page.locator("#lab-reset").click()
            assert page.locator(".lab-shell").get_attribute("data-theme") == "executive"
            assert page.locator("#lab-count").inner_text() == "27"
            assert page.locator(".lab-forecast").count() == 27
            assert page.locator(".lab-link-overlay").count() == 0
            assert_no_overflow(page, width)
            assert not errors, errors
            print(f"PASS GanttFlow {width}px")
            os.makedirs("ganttflow-test-output", exist_ok=True)
            if width <= 720 and advanced.evaluate("(el) => el.open"):
                advanced.locator("summary").click()
                expect(page.locator("#lab-theme")).not_to_be_visible(timeout=5000)
            page.screenshot(path=f"ganttflow-test-output/ganttflow-{width}.png", full_page=True)
            page.close()
            validate_portfolio(browser, width)
        browser.close()


if __name__ == "__main__":
    main()
