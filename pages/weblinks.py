class weblinkspage:
    def __init__(self,page):
        self.page=page
#Web development
        self.webdev=page.locator('//a[text()="Web Development"]')
        self.cms=page.locator('//a[@href="https://www.tranktechnologies.com/cms-website-development-company"]')
        self.ecom=page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[7]')
        self.website_dev=page.locator('//a[text()="Website Development"]')
        self.custom_webdev=page.locator('//a[text()="Custom Web Portal Development"]')
        
        self.webdev_list=[self.webdev,self.cms,self.ecom,self.custom_webdev]  

#ui_ux_design
        self.ui_ux=page.locator('//a[@href="https://www.tranktechnologies.com/ui-ux-design-company"]')
        self.mobile_app_des=page.locator('//a[text()="Mobile App Design"]')
        self.responsive_web_design=page.locator('//a[@href="https://www.tranktechnologies.com/responsive-web-design-company"]')
        self.brand_identity_design=page.locator('//a[@href="https://www.tranktechnologies.com/brand-identity-design-services-company"]')
        
        self.ui_ux_list=[self.ui_ux,self.mobile_app_des,self.responsive_web_design,self.brand_identity_design]

#app_development
        self.app_dev=page.locator('(//a[@href="https://www.tranktechnologies.com/app-development-company"])[1]')
        self.ios_app_dev=page.locator('//a[@href="https://www.tranktechnologies.com/ios-mobile-app-development-company"]')
        self.android_app_dev=page.locator('//a[@href="https://www.tranktechnologies.com/android-mobile-app-development-company"]')
        self.android_dev_dropdown1=page.locator('//a[@href="https://www.tranktechnologies.com/android-app-development-company"]')
        self.android_dev_dropdown2=page.locator('//a[@href="https://www.tranktechnologies.com/app-development-company"]')
        self.hybrid_app_dev=page.locator('//a[@href="https://www.tranktechnologies.com/hybrid-mobile-app-development-company"]')
        self.cross_platform_app_dev=page.locator('//a[@href="https://www.tranktechnologies.com/cross-platform-mobile-app-development-company"]')
        self.pwa_dev=page.locator('//a[@href="https://www.tranktechnologies.com/progressive-web-app-development-company"]')

        self.app_dev_list=[self.app_dev,self.ios_app_dev,self.android_app_dev,self.hybrid_app_dev,self.cross_platform_app_dev,self.pwa_dev]
        self.android_dev_dropdown_list=[self.android_dev_dropdown1,self.android_dev_dropdown2]

#graphic_design
        self.graphic_design=page.locator('//a[@href="https://www.tranktechnologies.com/graphic-design-company"]')
        self.logo_design=page.locator('//a[@href="https://www.tranktechnologies.com/logo-design-company"]')
        self.banner_design=page.locator('//a[@href="https://www.tranktechnologies.com/banner-design-company"]')
        self.packaging_design=page.locator('//a[@href="https://www.tranktechnologies.com/packaging-design-company"]')
        self.business_cards_design=page.locator('//a[@href="https://www.tranktechnologies.com/business-cards-design-company"]')

        self.graphic_design_list=[self.graphic_design,self.logo_design,self.banner_design,self.packaging_design,self.business_cards_design]

    def webdevelopment_click(self):
        for i in self.webdev_list:
            if i == self.ecom:
                i.click()
                self.page.go_back()
                self.page.locator('(//i[@class="fa fa-chevron-down text-red-2"])[1]').click()
                with self.page.expect_popup() as popup_info:
                    self.website_dev.click()
                    new_page = popup_info.value 
                    new_page.wait_for_load_state("load")
                    print("The title of the page is:", new_page.title())
                    new_page.close()
                    continue
            else:
                i.click()
                self.page.wait_for_timeout(5000)
                self.page.go_back()      

    def app_development_click(self):
        for i in self.app_dev_list:
            if i == self.android_app_dev:
                i.click()
                self.page.go_back()
                self.page.locator('(//i[@class="fa fa-chevron-down text-red-2"])[2]').click()
                with self.page.expect_popup() as popup_info:
                    self.android_dev_dropdown1.click()
                    new_page = popup_info.value 
                    new_page.wait_for_load_state("load")
                    print("The title of the page is:", new_page.title())
                    new_page.close()
                    continue
            else:
                i.click()
                self.page.wait_for_timeout(5000)
                self.page.go_back()


    def graphic_design_click(self):
        for i in self.graphic_design_list:
            i.scroll_into_view_if_needed(timeout=2000)
            i.click()
            self.page.wait_for_timeout(2000)
            self.page.go_back()

    def ui_ux_design_click(self):
        for i in self.ui_ux_list:
            i.scroll_into_view_if_needed(timeout=2000)
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()
            self.page.wait_for_load_state("load")


