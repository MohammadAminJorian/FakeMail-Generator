
# 📬 TempMail Manager

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Selenium-Automation-43B02A?style=for-the-badge&logo=selenium&logoColor=white" alt="Selenium">
  <img src="https://img.shields.io/badge/API-Mail.tm-6C63FF?style=for-the-badge" alt="Mail.tm">
</p>

<p align="center">
  <b>A lightweight temporary email manager built with Python.</b>
  <br>
  Create temporary mailboxes, monitor incoming messages, and automatically extract verification codes.
</p>

<p align="center">
  <a href="#-english">English</a>
  &nbsp; • &nbsp;
  <a href="#-فارسی">فارسی</a>
</p>

---

# 🌍 English

## 📌 Overview

**TempMail Manager** is a Python-based application designed to simplify temporary email management.

It integrates with the [Mail.tm API](https://mail.tm/) to create and access mailboxes, monitor incoming emails, and automatically extract OTP verification codes.

The application also supports optional browser integration through Selenium.

## ✨ Features

- 📬 Create new temporary email accounts.
- 🔐 Login to previously saved mailboxes.
- 📥 Automatically monitor incoming emails.
- 🔎 Extract OTP and verification codes.
- 🌐 Support for HTML and plain-text emails.
- 🖥️ Optional Chrome browser integration.
- 💾 Save mailbox information locally.
- ⚡ Lightweight and simple command-line interface.

## 🛠️ Technologies

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Requests | HTTP API communication |
| Selenium | Browser automation |
| Mail.tm API | Temporary email service |
| JSON | Local account storage |

## 📂 Project Structure

All project files are located directly in the repository root:

```text
FakeMail-Generator/
│
├── main.py
├── api_client.py
├── email_manager.py
├── otp_extractor.py
├── browser.py
├── config.py
├── requirements.txt
└── .gitignore
```

> `accounts.json` is generated locally when the application saves mailbox information. It is intentionally excluded from version control to protect account credentials and authentication tokens.

## ⚙️ Installation

**1. Clone the repository**

```bash
git clone https://github.com/MohammadAminJorian/FakeMail-Generator.git
cd FakeMail-Generator
```

**2. Create a virtual environment**

```bash
python -m venv env
```

**3. Activate the environment**

Windows:

```bash
env\Scripts\activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Configure ChromeDriver**

If you want to use browser integration, configure the ChromeDriver path in `config.py`.

**6. Run the application**

```bash
python main.py
```

## 🚀 Usage

After launching the application:

1. Choose whether to create a new mailbox or access a saved one.
2. Complete the mailbox authentication process.
3. Choose whether to open the browser.
4. The application will monitor incoming messages.
5. Extracted verification codes will be displayed automatically.

## 🔒 Security & Privacy

- Account credentials and authentication tokens are stored locally.
- Never commit `accounts.json` to a public repository.
- Keep your local account data private.
- Use the application responsibly and follow the email provider's terms of service.

## 📌 Notes

- Mailbox creation and availability depend on the Mail.tm service.
- ChromeDriver must be compatible with your installed Chrome version.
- This project is not affiliated with or endorsed by Mail.tm.

---

## 👨‍💻 Developer

<p align="center">

<strong>Mohammad Amin Jorian</strong>

<br><br>

<a href="https://github.com/MohammadAminJorian">
  <img src="https://img.shields.io/badge/GitHub-MohammadAminJorian-181717?style=for-the-badge&logo=github" alt="GitHub">
</a>

<a href="https://mohammadaminjorian.github.io/Portfolio/">
  <img src="https://img.shields.io/badge/Portfolio-Visit%20My%20Portfolio-0A66C2?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Portfolio">
</a>

</p>

---

<p align="center">
  <a href="#-فارسی">رفتن به نسخه فارسی</a>
  &nbsp; • &nbsp;
  <a href="#-english">Back to English</a>
</p>

---

# 🇮🇷 فارسی

## 📌 معرفی پروژه

**TempMail Manager** یک ابزار مدیریت ایمیل موقت مبتنی بر پایتون است که با هدف ساده‌سازی ساخت و مدیریت صندوق‌های ایمیل توسعه داده شده است.

این برنامه با استفاده از API سرویس [Mail.tm](https://mail.tm/) امکان ساخت صندوق ایمیل، ورود به صندوق‌های ذخیره‌شده، بررسی خودکار پیام‌های دریافتی و استخراج کدهای تأیید (OTP) را فراهم می‌کند.

همچنین امکان اتصال اختیاری به مرورگر Chrome با استفاده از Selenium وجود دارد.

## ✨ امکانات

- 📬 ساخت صندوق ایمیل موقت جدید
- 🔐 ورود به صندوق‌های ذخیره‌شده
- 📥 بررسی خودکار ایمیل‌های دریافتی
- 🔎 استخراج خودکار کدهای تأیید و OTP
- 🌐 پشتیبانی از ایمیل‌های HTML و متنی
- 🖥️ امکان اتصال به مرورگر Chrome
- 💾 ذخیره اطلاعات صندوق‌ها به‌صورت محلی
- ⚡ رابط کاربری ساده و سبک در محیط ترمینال

## 🛠️ فناوری‌های استفاده‌شده

| فناوری | کاربرد |
|---|---|
| Python | زبان اصلی برنامه‌نویسی |
| Requests | ارتباط با API |
| Selenium | کنترل مرورگر |
| Mail.tm API | سرویس ارائه‌دهنده ایمیل |
| JSON | ذخیره‌سازی محلی اطلاعات |

## 📂 ساختار پروژه

تمام فایل‌های پروژه مستقیماً در ریشه مخزن قرار دارند:

```text
FakeMail-Generator/
│
├── main.py
├── api_client.py
├── email_manager.py
├── otp_extractor.py
├── browser.py
├── config.py
├── requirements.txt
└── .gitignore
```

> فایل `accounts.json` هنگام اجرای برنامه به‌صورت محلی ایجاد می‌شود و به دلیل وجود اطلاعات ورود و توکن‌های احراز هویت، در مخزن عمومی GitHub قرار نمی‌گیرد.

## ⚙️ نصب و راه‌اندازی

**۱. دریافت پروژه**

```bash
git clone https://github.com/MohammadAminJorian/FakeMail-Generator.git
cd FakeMail-Generator
```

**۲. ایجاد محیط مجازی**

```bash
python -m venv env
```

**۳. فعال‌سازی محیط مجازی**

در ویندوز:

```bash
env\Scripts\activate
```

**۴. نصب کتابخانه‌ها**

```bash
pip install -r requirements.txt
```

**۵. تنظیم ChromeDriver**

برای استفاده از قابلیت اتصال به مرورگر، مسیر ChromeDriver را در فایل `config.py` تنظیم کنید.

**۶. اجرای برنامه**

```bash
python main.py
```

## 🚀 نحوه استفاده

پس از اجرای برنامه:

1. انتخاب ساخت صندوق جدید یا ورود به صندوق ذخیره‌شده
2. تکمیل فرایند احراز هویت صندوق
3. انتخاب باز شدن یا نشدن مرورگر
4. بررسی خودکار پیام‌های دریافتی
5. نمایش کدهای تأیید استخراج‌شده در ترمینال

## 🔒 امنیت و حریم خصوصی

- اطلاعات ورود و توکن‌های احراز هویت به‌صورت محلی ذخیره می‌شوند.
- فایل `accounts.json` را در مخزن عمومی منتشر نکنید.
- اطلاعات صندوق‌های ایمیل خود را محرمانه نگه دارید.
- از برنامه مطابق قوانین و شرایط سرویس ارائه‌دهنده استفاده کنید.

## 📌 نکات

- ساخت صندوق ایمیل به وضعیت و محدودیت‌های سرویس Mail.tm بستگی دارد.
- برای قابلیت مرورگر، نسخه ChromeDriver باید با نسخه Chrome نصب‌شده سازگار باشد.
- این پروژه وابسته به Mail.tm نیست و تأیید رسمی آن را ندارد.

---

## 👨‍💻 توسعه‌دهنده

<p align="center">

<strong>Mohammad Amin Jorian</strong>

<br><br>

<a href="https://github.com/MohammadAminJorian">
  <img src="https://img.shields.io/badge/GitHub-MohammadAminJorian-181717?style=for-the-badge&logo=github" alt="GitHub">
</a>

<a href="https://mohammadaminjorian.github.io/Portfolio/">
  <img src="https://img.shields.io/badge/Portfolio-مشاهده%20Portfolio-0A66C2?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Portfolio">
</a>

</p>

---

<p align="center">
  <b>TempMail Manager</b>
  <br>
  Built with Python
</p>

<p align="center">
  <i>Programmer • Developer </i>
</p>

---

<p align="center">
  <a href="#-english">رفتن به نسخه انگلیسی</a>
  &nbsp; • &nbsp;
  <a href="#-فارسی">بازگشت به ابتدای فارسی</a>
</p>
