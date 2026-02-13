from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
import time
import os

# Set Android SDK path programmatically
os.environ['ANDROID_HOME'] = r'C:\Users\Saira-Infix\AppData\Local\Android\Sdk'
os.environ['ANDROID_SDK_ROOT'] = r'C:\Users\Saira-Infix\AppData\Local\Android\Sdk'

# YOUR PHONE'S CONFIGURATION
desired_caps = {
    'platformName': 'Android',
    'appium:platformVersion': '12.0',
    'appium:deviceName': 'R9YR60AR4QW',
    'appium:udid': 'R9YR60AR4QW',
    'appium:automationName': 'UiAutomator2',
    'appium:appPackage': 'com.android.settings',
    'appium:appActivity': '.Settings',
    'appium:noReset': True
}

def test_settings_on_phone():
    print("📱 Testing on YOUR PHYSICAL PHONE...")
    print("Phone ID: R9YR60AR4QW")
    print(f"ANDROID_HOME set to: {os.environ.get('ANDROID_HOME')}")
    
    # Connect to Appium
    driver = webdriver.Remote(
        'http://localhost:4723',
        desired_caps
    )
    
    try:
        print("✅ SUCCESS! Connected to your phone!")
        time.sleep(3)
        
        # Get all text elements
        all_texts = []
        elements = driver.find_elements(AppiumBy.CLASS_NAME, "android.widget.TextView")
        
        for element in elements[:15]:  # First 15 elements
            try:
                text = element.text
                if text and len(text) > 1:
                    all_texts.append(text)
            except:
                pass
        
        print(f"📝 Found {len(all_texts)} text items:")
        for i, text in enumerate(all_texts[:10]):
            print(f"  {i+1}. {text}")
        
        # Take screenshot
        driver.save_screenshot('my_phone_screen.png')
        print("📸 Screenshot saved: 'my_phone_screen.png'")
        
        # Simple test: Click on first option
        if len(elements) > 0:
            elements[0].click()
            print("✓ Clicked on first item")
            time.sleep(2)
            driver.back()
            print("✓ Went back")
        
        print("\n🎉 CONGRATULATIONS! Your first Appium test on REAL phone SUCCESSFUL!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        
    finally:
        driver.quit()
        print("📱 Disconnected from phone")
        print("\n🔧 NEXT: Check 'my_phone_screen.png' file for screenshot!")

if __name__ == "__main__":
    test_settings_on_phone()