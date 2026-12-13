# PHP Versions

You choose a PHP version when you launch an instance, and you can change it
later. Each environment has its own version, so staging and production can
run different versions. Within an environment, the version applies to both
FastCGI Process Manager (FPM) and the PHP command line, so your web requests
and your scripts run the same PHP.

## Available Versions

- 5.6
- 7.0
- 7.1
- 7.2
- 7.3
- 7.4
- 8.0
- 8.1
- 8.2
- 8.3
- 8.4
- 8.5

The default is 8.1.

Versions that have reached end of life stay available so existing applications
keep running, but the PHP project no longer ships security fixes for them. For
a new application, choose a version that is still supported. The
[PHP versions support timeline](https://www.amezmo.com/php-versions) has the
dates for each version.

## Changing the Version

[Changing PHP versions](../how-to-guides/changing-php-versions.md) has the
steps. Before you change a production environment, work through
[Upgrading PHP](upgrading.md).

> [!WARNING]
> Changing the PHP version restarts that environment, so expect a brief moment
> of downtime.

## See Also

- [PHP on the command line](command-line.md), for the commands that show the
  exact release an environment runs
- [Composer](composer.md)
- [PHP troubleshooting](troubleshooting.md)
