class socialpage:
    def __init__(self,page):
        self.page=page
        self.facebook=page.locator('//img[@alt="Facebook"]')
        self.linkedin=page.locator('//img[@alt="LinkedIn"]')
        self.instagram=page.locator('//img[contains(@src,"Insta")]')
        self.pinterest=page.locator('//img[contains(@src,"pinterest")]')
        self.twitter=page.locator('//img[contains(@src,"twitter")]')
        self.youtube=page.locator('//img[contains(@src,"youtube")]')
        self.quora=page.locator('//img[contains(@src,"quora")]')
        self.social_media_list=[self.facebook,self.linkedin,self.instagram,self.pinterest,self.twitter,self.youtube,self.quora] 

    def social_media_clicking(self):
        for i in self.social_media_list:
            i.scroll_into_view_if_needed(timeout=2000)
            i.wait_for(state="visible")
            with self.page.expect_popup() as popup_info:
                i.click()
            new_page = popup_info.value
            new_page.wait_for_load_state("load")
            self.page.wait_for_timeout(2000)
            print("The title of the page is:", new_page.title())
            new_page.close()