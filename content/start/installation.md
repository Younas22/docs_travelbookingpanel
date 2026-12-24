---
title: Installation
icon: download
description: Put the platform on your own server and domain. If you prefer, our team installs it for you in 15 minutes.
---

## 1. Upload the files

Extract the zip file and upload everything inside it to the folder of your domain, usually `public_html`.

!!! warning "Keep the document root on the main folder"
    The domain must point to the folder that contains `index.php` and `artisan`, not to the `public` folder inside it. Styles and images will not load otherwise.

## 2. Create the database

1. Open **MySQL Databases** in cPanel.
2. Create a database and a user, and give the user all privileges.
3. Open **phpMyAdmin**, choose the new database and import the `.sql` file from the `db` folder.

## 3. Set up the .env file

Copy `.env.example` to `.env` and fill in your own values.

```
APP_ENV=production
APP_DEBUG=false
APP_URL=https://youragency.com

DB_CONNECTION=mysql
DB_HOST=127.0.0.1
DB_DATABASE=your_db_name
DB_USERNAME=your_db_user
DB_PASSWORD=your_db_password
```

## 4. Run the commands

Over SSH, inside the project folder:

```
composer install --no-dev --optimize-autoloader
php artisan key:generate
php artisan storage:link
```

Make the `storage` and `bootstrap/cache` folders writable (775).

## 5. Add the cron job

Some work runs in the background, such as picking up ticket numbers of paid flights. Add this line in **Cron Jobs** and change the path to yours:

```
* * * * * php /home/youruser/public_html/artisan schedule:run
```

## 6. Activate and sign in

Open your domain. The first visit asks for your [license key](/start/license/). After that, sign in at `youragency.com/login` with the admin login that came with your delivery.

!!! danger "Change the password now"
    Change the admin email and password right after the first login, under **My Profile**. Then turn on [Google Authenticator](/admin/settings-website/#security).
