class technologypage:

    def __init__(self, page):
        self.page = page
        self.technology = page.locator('(//a[text()="Technologies"])[1]')
        self.ecomdev = page.locator('(//strong[text()="eCommerce Development"])[1]')
        self.ecomdev_b = page.locator('(//a[text()="Magento Development"])[1]')
        self.ecomdev_c = page.locator('(//a[text()="Codeigniter Development"])[1]')
        self.ecomdev_d = page.locator('(//a[text()="Big Commerce"])[1]')
        self.ecomdev_e = page.locator('(//a[text()="CS-Cart Development"])[1]')
        self.ecomdev_f = page.locator('(//a[@href="https://www.tranktechnologies.com/nopcommerce-design-and-development-company"])[1]')
        self.ecomdev_g = page.locator('(//a[text()="Laravel Development"])[1]')
        self.ecomdev_h = page.locator('(//a[text()="Drupal Development"])[1]')
        self.ecomdev_i = page.locator('(//a[text()="Joomla Development"])[1]')
        self.ecomdev_j = page.locator('(//a[text()="Express JS Development"])[1]')
        self.ecomdev_k = page.locator('(//a[text()="Opencart Development"])[1]')
        self.ecomdev_l = page.locator('(//a[text()="WordPress Development"])[1]')
        self.ecomdev_m = page.locator('(//a[text()="Shopify Development"])[1]')
        self.ecomdev_n = page.locator('(//a[text()="Node JS Development"])[1]')
        self.ecomdev_o = page.locator('(//a[text()="Woo Commerce"])[1]')
        self.ecomdev_p = page.locator('(//a[text()="Prestashop Development"])[1]')
        self.ecomdev_q = page.locator('(//a[text()="Wix Development"])[1]')
        self.ecomdev_r = page.locator('(//a[text()="React JS Development"])[1]')
        self.ecomdev_list = [self.ecomdev_b, self.ecomdev_c, self.ecomdev_d, self.ecomdev_e, self.ecomdev_f, self.ecomdev_g, 
                          self.ecomdev_h, self.ecomdev_i, self.ecomdev_j, self.ecomdev_k, self.ecomdev_l, self.ecomdev_m, 
                          self.ecomdev_n, self.ecomdev_o, self.ecomdev_p, self.ecomdev_q, self.ecomdev_r]

        self.mob = page.locator('//strong[text()="Mobile App Development"]')
        self.mob_b=page.locator('(//a[@href="https://www.tranktechnologies.com/react-native-mobile-app-development"])[1]')
        self.mob_c=page.locator('(//a[@href="https://www.tranktechnologies.com/xamarin-mobile-app-development"])[1]')
        self.mob_d=page.locator('(//a[@href="https://www.tranktechnologies.com/flutter-mobile-app-development"])[1]')
        self.mob_e=page.locator('(//a[@href="https://www.tranktechnologies.com/swift-mobile-app-development"])[1]')
        self.mob_f=page.locator('(//a[@href="https://www.tranktechnologies.com/enterprise-mobile-app-development"])[1]')
        self.mob_g=page.locator('(//a[@href="https://www.tranktechnologies.com/kotlin-mobile-app-development"])[1]')
        self.mob_h=page.locator('(//a[@href="https://www.tranktechnologies.com/ionic-mobile-app-development"])[1]')
        self.mob_i=page.locator('(//a[@href="https://www.tranktechnologies.com/appointment-booking-development"])[1]')
        self.AI=page.locator('//strong[text()="Artificial Intelligence"]')
        self.mob_list=[self.mob_b,self.mob_c,self.mob_d,self.mob_e,self.mob_f,self.mob_g,self.mob_h,self.mob_i,self.AI]
    
    def ecomdev_clicking(self):   
        for i in self.ecomdev_list:
            self.technology.hover()
            self.ecomdev.hover()
            i.click()
            self.page.wait_for_timeout(2000)
            self.page.go_back()
    
    def mobile_clicking(self):
        self.page.wait_for_timeout(3000)
        for i in self.mob_list:
            self.technology.hover()
            self.mob.hover()
            i.click()
            self.page.wait_for_timeout(2000)
            self.page.go_back()
        