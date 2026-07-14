class verticalpage:
    def __init__(self, page):
        self.page = page
#trading
        self.verticals = page.locator('(//a[text()="Verticals"])[1]')
        self.trading = page.locator('//li[@data-id="trading"]')
        self.tr_b = page.locator('(//a[text()="Stock Trading"])[1]')
        self.tr_c = page.locator('(//a[text()="Paper Trading"])[1]')
        self.tr_d = page.locator('(//a[text()="CFD Trading"])[1]')
        self.tr_e = page.locator('(//a[text()="Algo Trading"])[1]')
        self.tr_f = page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-development-in-massachusetts"])[1]')
        self.tr_g = page.locator('(//a[@href="https://www.tranktechnologies.com/custom-trading-software-development-company"])[1]')
        self.tr_h = page.locator('(//a[text()="Web Portal Trading"])[1]')
        self.trading_list = [self.tr_b, self.tr_c, self.tr_d, self.tr_e, self.tr_f, self.tr_g, self.tr_h]
#retail
        self.ecom = page.locator('//strong[text()="Retail and Ecommerce"]')
        self.ecom_a = page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[2]')
        self.ecom_b = page.locator('//a[text()="eCommerce App Development"]')
        self.ecom_list = [self.ecom_a, self.ecom_b]
#health
        self.health=page.locator('//strong[text()="Healthcare"]')
        self.health_a=page.locator('(//a[@href="https://www.tranktechnologies.com/diet-and-nutrition-app-developement"])[1]')
        self.health_b=page.locator('(//a[text()="Health tracking App"])[1]')
        self.health_list=[self.health_a,self.health_b]
#fintech
        self.Fintech=page.locator('//strong[text()="Fintech"]')
        self.fint_a=page.locator('(//a[@href="https://www.tranktechnologies.com/pos-software-development-company"])[1]')
        self.fint_b=page.locator('(//a[text()="Crypto"])[1]')
        self.Fintech_list=[self.fint_a,self.fint_b]
#custom
        self.custom=page.locator('//strong[text()="Custom App"]')
        self.custom_b=page.locator('(//a[@href="https://www.tranktechnologies.com/desktop-application-development-company"])[1]')
        self.custom_c=page.locator('(//a[text()="HRM Development"])[1]')
        self.custom_d=page.locator('(//a[text()="Travel"])[1]')
        self.custom_e=page.locator('(//a[text()="Dating App Development"])[1]')
        self.custom_f=page.locator('(//a[text()="CRM Development USA"])[1]')
        self.custom_g=page.locator('(//a[text()="CRM Development"])[1]')
        self.custom_h=page.locator('(//a[text()="ERP App Development"])[1]')
        self.custom_i=page.locator('(//a[text()="E-Learning"])[1]')
        self.custom_j=page.locator('(//a[text()="Real Estate"])[1]')
        self.custom_list=[self.custom_b,self.custom_c,self.custom_d,self.custom_e,self.custom_f,self.custom_g,self.custom_h,self.custom_i,self.custom_j]  
    
    def trading_submenu_clicking(self):
        for i in self.trading_list:
            self.verticals.hover()
            self.trading.hover()
            i.click()
            self.page.wait_for_timeout(2000)
            self.page.go_back()
    
    def retail_submenu_clicking(self):
        self.page.wait_for_timeout(3000)
        for i in self.ecom_list:
            self.verticals.hover()
            self.ecom.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()
    
    def health_submenu_clicking(self):
        self.page.wait_for_timeout(3000)
        for i in self.health_list:
            self.verticals.hover()
            self.health.hover()
            i.click()
            self.page.wait_for_timeout(2000)
            self.page.go_back()

    def fintech_submenu_clicking(self):
        self.page.wait_for_timeout(3000)
        for i in self.Fintech_list:
            self.verticals.hover()
            self.Fintech.hover()
            i.click()
            self.page.wait_for_timeout(2000)
            self.page.go_back()

    def custom_submenu_clicking(self):
        self.page.wait_for_timeout(3000)
        for i in self.custom_list:
            self.verticals.hover()
            self.custom.hover()
            i.click()
            self.page.wait_for_timeout(2000)
            self.page.go_back()
