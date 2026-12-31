"""Steps to bring a page into the wanted state before the screenshot is taken"""

from model import T

ADD_BUTTON = 'button.btn-primary:visible:has(line[x1="12"][y1="5"])'


def click(selector):
    return lambda p: p.scope().locator(selector).first.click()


def click_add(p):
    p.scope().locator('table:visible').locator(ADD_BUTTON).last.click()


def click_add_in(label):
    return lambda p: p.field(label).locator(ADD_BUTTON).last.click()


def edit_row(row):
    return lambda p: p.page.locator('.tab-pane.active table:visible tbody button.btn-primary:has(+ button.btn-danger)').nth(row).click()


def fill(label, value):
    return lambda p: p.field(label).locator('input, textarea').first.fill(value[p.language] if isinstance(value, T) else value)


def select(label, value, index=0):
    return lambda p: p.field(label).locator('select').nth(index).select_option(value)


def mark(find):
    """Draws a frame around an element. find: Function that gets the page and returns the element"""
    return lambda p: find(p).evaluate('e => e.style.cssText += "; outline: 4px solid #fd9a00; outline-offset: 3px; border-radius: 6px"')


def push(topic, payload):
    return lambda p: p.push(topic, payload)


def wait(milliseconds):
    return lambda p: p.page.wait_for_timeout(milliseconds)
