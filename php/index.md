# PHP

PHP on Amezmo comes with FastCGI Process Manager (FPM) and the PHP command
line. The common extensions you expect are installed by default, so you can
focus on your code, not configuration.

## In This Section

### PHP Versions

[PHP versions](versions.md) lists the versions you can run, the default, and
what a version applies to. It also says what changing the version does to a
running environment.

### Upgrading PHP

[Upgrading PHP](upgrading.md) is the procedure for moving to a newer version:
the Composer checks to run first, a trial on staging, the production switch,
and how to go back.

### PHP Settings

[PHP settings](settings.md) lists the values a web request runs under, such
as the memory limit, upload size, and execution time. It shows which ones
follow your instance type and how to change the ones you can.

### PHP-FPM Workers

[PHP-FPM workers](php-fpm.md) explains how many PHP requests your application
runs at once, what happens when every worker is busy, and how to get more
from the workers you have.

### PHP on the Command Line

[PHP on the command line](command-line.md) covers what runs outside a web
request, the commands that show what an environment runs, and how
command-line limits differ from web limits.

### Extensions

[Extensions](extensions.md) lists the extensions installed by default, and
explains how to check an environment and what to do when one is missing.

### Composer

[Composer](composer.md) covers the Composer release on your instance, how
deployments use it, and how to optimize the autoloader or run Composer
yourself.

### PHP Troubleshooting

[PHP troubleshooting](troubleshooting.md) shows the common PHP errors, from
memory and upload limits to Composer failures during a deployment, and what
to change for each.
