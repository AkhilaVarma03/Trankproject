class aboutpage:
    def __init__(self, page):
        self.page = page
        self.about=page.locator('(//a[text()="About us"])[1]')
        self.blog=page.locator('(//a[text()="Blog"])[1]')
        self.portfolio=page.locator('//a[text()="Portfolio"]')
        
        self.about_list=[self.about,self.blog,self.portfolio]
        
        self.contact=page.locator('(//a[@href="https://www.tranktechnologies.com/contact-us"])[1]')
        self.name=page.locator('(//input[@placeholder="Your Name"])[2]')
        self.mail=page.locator('(//input[@placeholder="Your Mail"])[2]')
        self.company=page.locator('(//input[@placeholder="Your Company"])[2]')
        self.service=page.locator('(//select[@class="form-control"])[2]')
        self.phone=page.locator('(//input[@placeholder="Your Phone"])[2]')
        self.message=page.locator('(//textarea[@placeholder="Message"])[2]')
        
        
    
    def about_clicking(self):
        for i in self.about_list:
                i.click()
                self.page.wait_for_timeout(2000)
                self.page.go_back()
    
    def contact_form_filling(self):
             self.contact.click()
             self.name.wait_for(state="visible")
             self.name.fill("Akhila")
             self.mail.fill("demo123@gmail.com")
             self.company.fill("TCS")
             self.service.select_option('App Development')
             self.phone.fill("9999999999")
             self.message.fill("software eng")
             self.page.wait_for_timeout(2000)
             self.page.go_back()