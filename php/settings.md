# PHP Settings

Amezmo manages the PHP configuration for you. This page covers the settings
that apply to web requests. The command line loads its own configuration. See
[PHP on the command line](command-line.md#command-line-and-web-requests-differ).

## Web Request Settings

Setting                     | Value
----------------------------|------
``memory_limit``            | Follows your instance type
``upload_max_filesize``     | Follows your instance type
``post_max_size``           | Same as ``upload_max_filesize``
``max_file_uploads``        | ``500``
``max_execution_time``      | ``300`` seconds
``max_input_time``          | ``60`` seconds
``max_input_vars``          | ``2000``
``date.timezone``           | ``UTC``
``display_errors``          | Off

## Values That Follow Your Instance Type

The Overview tab, under Application details, shows the current value of each:

- **PHP-FPM worker memory limit** is ``memory_limit``.
- **Max upload size** is ``upload_max_filesize``.

To change either one, change your instance type. See
[Scaling](../instances/scaling.md).

## Memory

``memory_limit`` applies to each request separately. It is the limit for one
[PHP-FPM worker](php-fpm.md), not for your application as a whole. For what a
request that goes over looks like, see
[PHP troubleshooting](troubleshooting.md#allowed-memory-size-exhausted).

## Execution Time

On Linux, the ``max_execution_time`` clock counts only the time PHP spends
running your code. Time spent waiting on a database query, an HTTP call, or
``sleep()`` doesn't count toward it.

Don't plan around the full limit. A browser, and the load balancer in front
of your instance, give up on a slow response sooner, and the visitor sees a
gateway error while PHP keeps working. Work that takes more than a few
seconds belongs in a [worker](../workers/index.md) or a
[cron entry](../cron/index.md). Those run under the
[command line's limits](command-line.md#command-line-and-web-requests-differ).

## Uploads and Form Input

Given the two upload values in the table, the upload limit is a limit on the
whole request body, not on each file. Several files sent in one form share
it, along with the form's other fields.

``max_file_uploads`` and ``max_input_vars`` cap the number of files and
fields in one request, which matters for large forms and bulk-edit screens.
For what going over any of these limits looks like, see
[PHP troubleshooting](troubleshooting.md#an-upload-fails).

## Errors

With the ``display_errors`` value above, PHP never prints an error into a
response. Read errors in the server logs and in your application logs on the
[Logs](../logs/index.md) tab.

## OPcache

OPcache is on for web requests, with 128 MB for compiled scripts.
``opcache.validate_timestamps`` is on, so OPcache checks files for changes,
and ``opcache.revalidate_freq`` sets the interval between checks to 2
seconds. You don't reset OPcache after a deployment: PHP picks up a new
[release](../deployments/releases.md) on its own.

## APCu

APCu is on for web requests and off on the command line. For everything
else that is installed, see [Extensions](extensions.md).

## Changing a Setting

You don't edit ``php.ini`` on Amezmo. How you change a value depends on the
setting:

- For a value that follows your instance type, see
  [Values that follow your instance type](#values-that-follow-your-instance-type).
- For a setting PHP allows a script to change, such as ``date.timezone``,
  call ``ini_set()`` in your application. Most PHP frameworks set the
  timezone from their own configuration. See the
  [PHP frameworks Amezmo supports](../configuration/index.md#supported-php-frameworks).
- For anything else, contact support. PHP reads settings such as
  ``max_input_vars`` before your code runs, so ``ini_set()`` can't change
  them.

## Checking the Values

Read a setting from inside a web request, not over SSH.
[PHP on the command line](command-line.md#command-line-and-web-requests-differ)
explains why the two differ.

{title="Print settings from a web request"}
```php
<?php
// public/php-settings-check.php
header('Content-Type: text/plain');
foreach (['memory_limit', 'upload_max_filesize', 'max_execution_time'] as $name) {
    echo $name, ' = ', ini_get($name), "\n";
}
```

Deploy the file to a staging environment, load it once, and remove it.
