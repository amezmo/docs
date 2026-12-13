# PHP Extensions

Amezmo instances ship with the common PHP extensions already installed, so most
apps run without extra setup. There is no per-app install step for extensions.

## Installed by Default

The table lists what ``php -m`` reports on a
[PHP 8.5](https://www.amezmo.com/php-versions) environment, using the names
PHP prints.

Area                  | Extensions
----------------------|-----------
Databases             | ``mysqli``, ``mysqlnd``, ``PDO``, ``pdo_mysql``, ``pdo_pgsql``, ``pdo_sqlite``, ``pgsql``, ``sqlite3``
Caching               | ``redis``, ``memcache``, ``apcu``, ``Zend OPcache``, ``igbinary``
Images                | ``gd``, ``imagick``, ``exif``
Text and locale       | ``mbstring``, ``intl``, ``iconv``, ``gettext``, ``ctype``, ``pcre``, ``tokenizer``
XML and JSON          | ``dom``, ``libxml``, ``SimpleXML``, ``xml``, ``xmlreader``, ``xmlwriter``, ``xsl``, ``json``
Network and mail      | ``curl``, ``openssl``, ``soap``, ``sockets``, ``ftp``, ``imap``
Math and cryptography | ``bcmath``, ``gmp``, ``sodium``, ``hash``, ``random``
Files and archives    | ``zip``, ``zlib``, ``fileinfo``, ``Phar``
Processes             | ``pcntl``, ``posix``, ``shmop``, ``sysvmsg``, ``sysvsem``, ``sysvshm``
Other                 | ``Core``, ``standard``, ``calendar``, ``date``, ``FFI``, ``filter``, ``readline``, ``Reflection``, ``session``, ``SPL``

A few details the names don't tell you:

- ``redis`` is the phpredis extension, so you don't need the Predis package to
  talk to Redis.
- ``memcache`` is installed. ``memcached``, the other Memcached client, is
  not.
- ``gd`` includes WebP and AVIF support.
- Xdebug and PCOV are not installed.

For how OPcache and APCu are configured, see
[OPcache](settings.md#opcache) and [APCu](settings.md#apcu) in PHP settings.

## Checking an Environment

The installed set can differ between PHP versions, so check the environment
itself with the
[inspection commands](command-line.md#inspecting-your-instance). Check again
when you [upgrade PHP](upgrading.md), before you switch production.

## Something Not in the List

If your app needs an extension that isn't installed, contact support. The
platform can provision extra extensions for your instance. For the errors a
missing extension causes, see
[PHP troubleshooting](troubleshooting.md#a-missing-extension).

## New Relic

New Relic Application Performance Monitoring (APM) isn't a PHP extension you
install. You turn it on with the ``newrelic_license_key`` parameter of the
[Update Environment](../api/environments/update-environment.md) API endpoint.
That page covers which instances support it and when the key takes effect.
